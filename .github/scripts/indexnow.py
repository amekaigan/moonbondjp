#!/usr/bin/env python3
"""IndexNow：本番で変わったページを、Bing などの検索エンジンにすぐ知らせる（2026年12月27日追加。ほかのサイトと同じ仕組み）。

- 知らせるのは public/sitemap.xml に載っているURLだけ
- 鍵は public/<32桁の英数字>.txt（中身はファイル名と同じ）。IndexNow の決まりで公開が必要。消さない・名前を変えない
- 鍵のファイルを初めて足した保存と、手動で動かしたとき（引数 --all）は、サイトマップの全ページを知らせる
- 失敗しても本番の公開には影響しない

使い方：python3 .github/scripts/indexnow.py <前の保存> <今の保存>  ／  python3 .github/scripts/indexnow.py --all
"""
import json, os, re, subprocess, sys, urllib.error, urllib.request

HOST = "moonbondjp.win"
SITE = f"https://{HOST}"

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout

def locs(xml):
    return set(re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml or ""))

def main():
    keys = [f for f in os.listdir("public") if re.fullmatch(r"[0-9a-f]{32}\.txt", f) and open(f"public/{f}").read().strip() == f[:-4]]
    if not keys:
        sys.exit("鍵のファイルが見つかりません")
    key = keys[0][:-4]
    if sys.argv[1:2] == ["--all"]:
        urls = locs(open("public/sitemap.xml", encoding="utf-8").read())
    else:
        before, after = (sys.argv[1:3] + ["", ""])[:2]
        now = locs(git("show", f"{after}:public/sitemap.xml"))
        if not before or set(before) == {"0"} or not git("cat-file", "-t", before).strip():
            before = git("rev-parse", f"{after}~1").strip()
        changed = git("diff", "--name-only", before, after).split("\n")
        urls = now - locs(git("show", f"{before}:public/sitemap.xml"))
        for f in changed:
            if f.startswith("public/") and f.endswith("index.html"):
                u = f"{SITE}/{f[len('public/'):-len('index.html')]}"
                if u in now:
                    urls.add(u)
        if not git("ls-tree", before, f"public/{keys[0]}").strip():
            urls = now
    if not urls:
        print("知らせるページはありません"); return
    urls = sorted(urls)[:10000]
    print(f"対象 {len(urls)} 件"); [print(" -", u) for u in urls]
    if os.environ.get("INDEXNOW_DRY"):
        return
    body = json.dumps({"host": HOST, "key": key, "keyLocation": f"{SITE}/{key}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow に送りました（応答 {r.status}）")
    except urllib.error.HTTPError as e:
        sys.exit(f"IndexNow の応答 {e.code}：{e.read()[:300]!r}")

if __name__ == "__main__":
    main()

"""Pinterest用の縦長ピン画像（1000x1500）と、一括登録用CSVを作る。

  python3 tools/build_pins.py [開始日 YYYY-MM-DD]

出力:
  public/pins/*.jpg            … ピン画像（Pinterestが読みに来るので公開フォルダに置く）
  art-src/pins/pinterest.csv   … Pinterestの「ピンを一括作成」にそのまま上げるCSV
フォント（Shippori Mincho / Zen Kaku Gothic New）は ~/fonts か FONT_DIR に置く。無ければ取りに行く。
"""
import csv, os, re, sys, html, datetime, urllib.request
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from char_profiles import CHARS

SITE = "https://moonbondjp.win"
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "pins")
CSV_OUT = os.path.join(ROOT, "art-src", "pins", "pinterest.csv")
W, H = 1000, 1500

NIGHT = (18, 38, 79); FOOT = (12, 26, 58); PAPER = (246, 240, 225)
SHU = (212, 71, 42); KIN = (214, 176, 90); MIST = (188, 200, 226)

FONT_DIR = os.environ.get("FONT_DIR", os.path.expanduser("~/fonts"))
FONTS = {
    "minB": "shipporimincho/ShipporiMincho-Bold.ttf",
    "minX": "shipporimincho/ShipporiMincho-ExtraBold.ttf",
    "gotM": "zenkakugothicnew/ZenKakuGothicNew-Medium.ttf",
    "gotB": "zenkakugothicnew/ZenKakuGothicNew-Bold.ttf",
}
def font(key, size):
    path = os.path.join(FONT_DIR, os.path.basename(FONTS[key]))
    if not os.path.exists(path):
        os.makedirs(FONT_DIR, exist_ok=True)
        urllib.request.urlretrieve("https://raw.githubusercontent.com/google/fonts/main/ofl/" + FONTS[key], path)
    return ImageFont.truetype(path, size)

# MBTIの4グループ色（サイトと同じ：NT紫・NF緑・SJ青・SP黄）
def type_color(t):
    if t[1:3] == "NT": return (136, 97, 178)
    if t[1:3] == "NF": return (74, 154, 106)
    if t[1] == "S" and t[3] == "J": return (66, 128, 196)
    return (214, 170, 52)

def mansion_info(slug):
    t = open(os.path.join(PUB, "mansions", slug, "index.html"), encoding="utf-8").read()
    m = re.search(r"<title>(.+?) Mansion \((.)宿\)", t)
    return html.unescape(m.group(1)), m.group(2) + "宿"

# ---------- 描画の部品 ----------
def text_w(d, s, f): return d.textlength(s, font=f)

def center(d, y, s, f, fill):
    d.text(((W - text_w(d, s, f)) / 2, y), s, font=f, fill=fill)

def fit(d, s, key, size, maxw):
    while size > 20 and text_w(d, s, font(key, size)) > maxw: size -= 2
    return font(key, size)

def wrap(d, s, f, maxw):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if text_w(d, t, f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def pill(img, box, fill, r=None):
    """角丸を4倍で描いて縮める（ギザギザ防止）。"""
    x0, y0, x1, y1 = [int(v) for v in box]
    w, h = x1 - x0, y1 - y0; r = r if r is not None else h // 2
    big = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(big).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), r * 4, fill=255)
    mask = big.resize((w, h), Image.LANCZOS)
    img.paste(Image.new("RGB", (w, h), fill), (x0, y0), mask)

def stars(d, seed, area):
    import random
    rnd = random.Random(seed)
    x0, y0, x1, y1 = area
    for _ in range(16):  # 文字に重ならないよう左右の端だけ
        x = rnd.uniform(x0, x0 + 90) if rnd.random() < .5 else rnd.uniform(x1 - 90, x1)
        y, r = rnd.uniform(y0, y1), rnd.choice([1.2, 1.6, 2.2])
        c = KIN if rnd.random() < .35 else (220, 228, 245)
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)

def base():
    img = Image.new("RGB", (W, H), NIGHT)
    d = ImageDraw.Draw(img)
    for y in range(H):  # 上から下へ少しだけ暗く
        k = y / H
        d.line((0, y, W, y), fill=tuple(int(NIGHT[i] * (1 - k) + FOOT[i] * k) for i in range(3)))
    return img, d

def cta(img, d, y, label):
    f = font("gotB", 40)
    tw = text_w(d, label, f); bw = tw + 110
    pill(img, ((W - bw) / 2, y, (W + bw) / 2, y + 92), SHU)
    center(d, y + 20, label, f, (255, 255, 255))
    center(d, y + 116, "moonbondjp.win", font("gotM", 30), MIST)

# ---------- 27宿キャラのピン ----------
def char_pin(c):
    en, kanji = mansion_info(c["slug"])
    img, d = base(); stars(d, c["slug"], (30, 20, W - 30, 230))
    center(d, 52, "JAPANESE MOON ASTROLOGY  ·  SHUKUYO", font("gotB", 26), KIN)
    head = f"Born under the {en} Mansion?"
    center(d, 104, head, fit(d, head, "minX", 60, W - 90), (255, 255, 255))
    center(d, 186, "Meet your moon girl", font("minB", 34), MIST)

    art = Image.open(os.path.join(PUB, "art", "chars2", c["slug"] + ".webp")).convert("RGB")
    art = art.resize((W, int(art.height * W / art.width)), Image.LANCZOS).crop((0, 20, W, 780))  # 1000x760
    img.paste(art, (0, 250))
    y = 250 + art.height + 28

    name = f"{c['name'][0]}  ·  {kanji}"
    center(d, y, name, font("minX", 64), KIN)
    # 性格3語＋タイプ（文字と背景色で区別。片側だけの線は使わない）
    f = font("gotB", 30); chips = [t[0] for t in c["traits"]] + [c["mbti"]]
    ws = [text_w(d, s, f) + 44 for s in chips]; gap = 14
    while sum(ws) + gap * 3 > W - 60:
        f = font("gotB", f.size - 2); ws = [text_w(d, s, f) + 44 for s in chips]
    x = (W - sum(ws) - gap * 3) / 2; cy = y + 96
    for s, w in zip(chips, ws):
        is_type = s == c["mbti"]
        pill(img, (x, cy, x + w, cy + 54), type_color(s) if is_type else (38, 62, 112))
        d.text((x + 22, cy + 9), s, font=f, fill=(255, 255, 255) if is_type else PAPER)
        x += w + gap
    line = f"“{c['line'][0]}”"
    center(d, cy + 80, line, fit(d, line, "minB", 36, W - 100), PAPER)
    cta(img, d, cy + 150, "Find your moon girl — free")
    return img, en, kanji

# ---------- 相性（バレンタイン）のピン ----------
BONDS = [
    ("prosperity-kinship", "Prosperity & Kinship", "栄親", "Shukuyo's luckiest bond.", "One brings the luck. The other makes it feel like home."),
    ("karmic-thread", "Karmic Thread", "業胎", "A bond tied to a past life.", "One gives without keeping count. The other receives without knowing why."),
    ("mirror", "Mirror", "命", "Same mansion, same heart.", "You get each other without words — and that's where it gets hard."),
    ("risk-achievement", "Risk & Achievement", "危成", "You don't think alike.", "And that's the point. One gets sharper, the other keeps getting surprised."),
    ("friendship-waning", "Friendship & Waning", "友衰", "Easy company, uneven effort.", "One of you gives a little more, every time."),
    ("comfort-disruption", "Comfort & Disruption", "安壊", "One feels safe. One feels shaken.", "It's the same bond, felt from two sides."),
]

def heart(d, cx, cy, s, fill):
    d.ellipse((cx - s, cy - s * .6, cx, cy + s * .4), fill=fill)
    d.ellipse((cx, cy - s * .6, cx + s, cy + s * .4), fill=fill)
    d.polygon([(cx - s * .97, cy - .05 * s), (cx + s * .97, cy - .05 * s), (cx, cy + s * 1.05)], fill=fill)

def group_art():
    g = Image.open(os.path.join(PUB, "art", "group-v3.webp")).convert("RGB")
    return g.resize((W, W), Image.LANCZOS).crop((0, 110, W, 110 + 760))  # 1000x760

def bond_pin(i, b):
    slug, en, kanji, l1, l2 = b
    img, d = base(); stars(d, slug, (30, 20, W - 30, 250))
    center(d, 50, "VALENTINE'S  ·  JAPANESE MOON COMPATIBILITY", font("gotB", 24), KIN)
    head = "Are you two this bond?"
    center(d, 98, head, font("minX", 64), (255, 255, 255))
    t = f"{en}  ({kanji})"
    center(d, 186, t, fit(d, t, "minX", 52, W - 80), KIN)
    img.paste(group_art().crop((0, 40, W, 740)), (0, 270)); y = 270 + 700 + 30
    heart(d, W / 2, y + 12, 20, SHU)
    center(d, y + 50, l1, fit(d, l1, "minB", 46, W - 80), (255, 255, 255))
    f = font("gotM", 34)
    lines = wrap(d, l2, f, W - 140)
    for k, ln in enumerate(lines):
        center(d, y + 120 + k * 48, ln, f, PAPER)
    cta(img, d, max(H - 230, y + 120 + len(lines) * 48 + 30), "Check your pair — free")
    return img

SPECIAL = [
    dict(file="valentine-6-bonds", head="6 ways two hearts connect", sub="A 1,200-year-old Japanese moon reading",
         lines=["Enter two birthdays.", "See which of 6 bonds you share — free."], link="/", camp="valentine"),
    dict(file="valentine-27-girls", head="Which moon girl are you?", sub="27 lunar mansions · Japanese astrology",
         lines=["Your birthday picks one of 27 moon girls.", "Meet yours, then check your pair."], link="/", camp="valentine"),
]

def special_pin(s):
    img, d = base(); stars(d, s["file"], (30, 20, W - 30, 250))
    center(d, 56, "MOONBOND  ·  月の縁", font("gotB", 28), KIN)
    center(d, 104, s["head"], fit(d, s["head"], "minX", 66, W - 70), (255, 255, 255))
    center(d, 194, s["sub"], fit(d, s["sub"], "minB", 36, W - 80), MIST)
    img.paste(group_art(), (0, 270)); y = 270 + 760 + 40
    heart(d, W / 2, y + 10, 20, SHU)
    for k, ln in enumerate(s["lines"]):
        center(d, y + 50 + k * 56, ln, fit(d, ln, "minB", 42, W - 80), (255, 255, 255) if k == 0 else PAPER)
    cta(img, d, H - 230, "Try it free")
    return img

def utm(path, camp, content):
    return f"{SITE}{path}?utm_source=pinterest&utm_medium=social&utm_campaign={camp}&utm_content={content}"

def main():
    start = datetime.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.date.today() + datetime.timedelta(days=1)
    os.makedirs(OUT, exist_ok=True); os.makedirs(os.path.dirname(CSV_OUT), exist_ok=True)
    rows = []  # (sort_key, row)

    for c in CHARS:
        img, en, kanji = char_pin(c)
        fn = f"char-{c['slug']}.jpg"; img.save(os.path.join(OUT, fn), quality=86)
        traits = ", ".join(t[0].lower() for t in c["traits"])
        desc = (f"Born under the {en} Mansion ({kanji}) in Shukuyo, Japanese moon astrology? "
                f"Meet {c['name'][0]}: {traits}. Her companion is {c['spirit'][0]}, {c['spirit'][2]}. "
                f"Your birthday decides which of the 27 lunar mansions is yours. Find your moon girl free — no sign-up.")
        rows.append(dict(kind="char", Title=f"{en} Mansion ({kanji}) — Meet {c['name'][0]} | Shukuyo Japanese Moon Sign"[:100],
                         file=fn, board="27 Moon Girls · Japanese Astrology", Description=desc[:500],
                         Link=utm(f"/mansions/{c['slug']}/", "moon_girls", c["slug"]),
                         Keywords=f"japanese astrology, moon sign, 27 lunar mansions, shukuyo, {en.lower()} mansion, anime girl, kimono art, personality"))

    for i, b in enumerate(BONDS):
        img = bond_pin(i, b); fn = f"bond-{b[0]}.jpg"; img.save(os.path.join(OUT, fn), quality=86)
        desc = (f"{b[1]} ({b[2]}) is one of the 6 compatibility bonds in Shukuyo, Japanese moon astrology. "
                f"{b[3]} {b[4]} Enter two birthdays to see which bond you two share — free, no sign-up. A sweet Valentine's idea for couples.")
        rows.append(dict(kind="bond", Title=f"{b[1]} ({b[2]}) — Shukuyo Compatibility for Couples"[:100],
                         file=fn, board="Love Compatibility · Japanese Moon Signs", Description=desc[:500],
                         Link=utm(f"/bonds/{b[0]}/", "valentine", b[0]),
                         Keywords="love compatibility, japanese astrology, valentines day, couple quiz, moon sign compatibility, zodiac compatibility, shukuyo"))

    for s in SPECIAL:
        img = special_pin(s); fn = s["file"] + ".jpg"; img.save(os.path.join(OUT, fn), quality=86)
        desc = (f"{s['head']} — {s['sub']}. {' '.join(s['lines'])} "
                "Moonbond reads Shukuyo, the moon astrology Kūkai brought to Japan in 806. Free, no sign-up.")
        rows.append(dict(kind="special", Title=f"{s['head']} — Shukuyo, Japanese Moon Astrology"[:100],
                         file=fn, board="Love Compatibility · Japanese Moon Signs", Description=desc[:500],
                         Link=utm(s["link"], s["camp"], s["file"]),
                         Keywords="valentines day, couple quiz, love compatibility, japanese astrology, moon sign, birthday compatibility"))

    # 並び：最初の数日はバレンタイン系を混ぜ、毎日2本（日本時間 朝9時＝UTC 0時 と 夜21時＝UTC 12時。
    # 米国の夜と朝にあたる）。
    chars = [r for r in rows if r["kind"] == "char"]; love = [r for r in rows if r["kind"] != "char"]
    order = []
    while chars or love:
        if love: order.append(love.pop(0))
        if chars: order.append(chars.pop(0))
    head = ["Title", "Media URL", "Pinterest board", "Thumbnail", "Description", "Link", "Publish date", "Keywords"]
    out = []
    for k, r in enumerate(order):
        day = start + datetime.timedelta(days=k // 2)
        when = f"{day.isoformat()}T{'00' if k % 2 == 0 else '12'}:00:00"
        out.append([r["Title"], f"{SITE}/pins/{r['file']}", r["board"], "", r["Description"], r["Link"], when, r["Keywords"]])
    # 全部入りと、10本ずつに分けたもの（Pinterestの予約は同時に10本までのため）
    files = [(CSV_OUT, out)] + [(CSV_OUT.replace(".csv", f"-{i // 10 + 1}.csv"), out[i:i + 10]) for i in range(0, len(out), 10)]
    for path, part in files:
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow(head); w.writerows(part)
    print(len(order), "pins ->", OUT, CSV_OUT)

if __name__ == "__main__":
    main()

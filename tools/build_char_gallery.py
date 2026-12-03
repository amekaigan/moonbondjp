#!/usr/bin/env python3
"""キャラクター設定の確認ページ（Claudeの公開ページ用）を /home/claude/chargal に作る。
各キャラに、ChatGPTへ渡す「設定シート」の指示文をコピーボタン付きで載せる。"""
import sys, html, re, shutil, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from char_profiles import CHARS, SHEET
OUT = pathlib.Path('/home/claude/chargal'); (OUT / 'img').mkdir(parents=True, exist_ok=True)
s = (ROOT / 'public/full/index.html').read_text(encoding='utf-8')
i = s.find('var M = ['); j = s.find('\n];', i)
M = [re.match(r"\['(.)','([^']*)','([^']*)','([^']*)'", l).groups() for l in s[i:j].split('\n')[1:]]
from PIL import Image
def sheet_webp(src, name):
    import cv2, numpy as np
    from soften_texture import soften
    arr = soften(cv2.imread(str(src), cv2.IMREAD_COLOR))
    cv2.imwrite(str(OUT / f'img/{name}.png'), arr)
    im = Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGR2RGB)); im.thumbnail((1000, 1000))
    im.save(OUT / f'img/{name}.webp', 'WEBP', quality=72, method=6)
    return im.size
KW, KH = sheet_webp(ROOT / 'art-src/sheets/star-v3.png', 'kirara-sheet')
e = html.escape

STYLE = """【画風】2枚目の見本と同じにする
・色紙を切って貼った「貼り絵」。形のふちは、はさみで切ったようにくっきり
・紙を細かく砕かない（モザイクにしない）。大きめの紙をベタに貼る
・髪は、大きな紙を3〜5枚重ねるだけ。細かい紙片を敷きつめない。毛先はとがった切り口
・持ち物（扇子、荷物、ひもなど）は、そのポーズで使うものだけ描く。ほかのポーズに残さない
・着物・帯・肌は、1色の紙でベタに。にじみ・ぼかし・濃淡なし
・柄は、別の色の紙を細く切って上から貼ったように
・紙の重なりに、ごく薄い影。和紙の繊維がうっすら見える質感
・ほおの赤みは、ほぼなし
・顔は2枚目の見本と同じ描き方：鼻は描かない、口は小さな線、大きな丸い黒目に小さな白い光
・頭身は、2枚目の見本の子とまったく同じにする（頭の大きさ、首・胴・足の長さの比率を合わせる）。年上の子も背を高くせず、大人っぽさは落ち着いた表情と仕草で出す
・背景はクリーム色の無地。文字やロゴは入れない。横長16:9"""

def prompt(c):
    age, face, poses = SHEET[c['slug']]
    t = '、'.join(x[1] for x in c['traits'])
    return (f"1枚目の絵の女の子「{c['name'][1]}」の、キャラクター設定シートを描いてください。2枚目（別の子の設定シート）を、画風と並べ方の見本にします。2枚目の子の顔・服・ポーズ・相棒・持ち物は、絶対にまねしないでください。\n\n"
            f"{STYLE}\n\n"
            f"【見た目】1枚目の絵とまったく同じにする\n・{c['look']}\n・相棒「{c['spirit'][1]}」：{c['spirit'][3]}。帯と同じ布でできていて、リボンの尾がある\n\n"
            f"【性格】{age}。{t}。口ぐせは「{c['line'][1]}」\n"
            f"【表情】{face}\n\n"
            f"【4つのポーズ】横に4人並べる。4つは、表情だけでなく体の向きや動きで、はっきり描き分ける。4人とも{c['spirit'][1]}がそばにいる\n" +
            '\n'.join(f"{'①②③④'[n]} {p}" for n, p in enumerate(poses)))

FIX_STAR = "とても良いです。一番右（④）だけ直してください。口を開けずに、口を閉じたまま口角だけ上げた、自信のある笑みにしてください。ほかの3人、画風、ポーズはそのままで。"

cards = ''
for k, c in enumerate(CHARS):
    shutil.copy(ROOT / f"public/art/chars/{c['slug']}-s.webp", OUT / f"img/{c['slug']}.webp")
    m = M[k]
    if c['slug'] == 'star':
        pr = FIX_STAR
        extra = f'<p class="note">設定シートはほぼ完成。今のチャットで、これを送るだけです。</p><img class="sheet" src="img/kirara-sheet.webp" width="{KW}" height="{KH}" loading="lazy" decoding="async" alt="きららの設定シート"><a class="dl" href="img/kirara-sheet.png">元の大きさで開く</a>'
    else:
        pr = prompt(c); extra = ''
        sh = ROOT / f"art-src/sheets/{c['slug']}.png"
        if sh.exists():
            sw, shh = sheet_webp(sh, f"{c['slug']}-sheet")
            extra = f'<p class="note">設定シート完成</p><img class="sheet" src="img/{c["slug"]}-sheet.webp" width="{sw}" height="{shh}" loading="lazy" decoding="async" alt="{e(c["name"][1])}の設定シート"><a class="dl" href="img/{c["slug"]}-sheet.png">{'ChatGPTに添付する用（元の大きさ）を開く' if c['slug'] == 'beak' else '元の大きさで開く'}</a>'
    cards += f'''<article class="c" id="{c['slug']}"><img src="img/{c['slug']}.webp" width="640" height="512" alt="{e(c['name'][1])}" loading="lazy" decoding="async">
<div class="b"><p class="sh"><span class="kj">{m[0]}</span>{m[0]}宿 · {e(m[2])}</p>
<h2>{e(c['name'][1])}<small>{e(c['name'][0])}</small></h2>
<ul class="t">{''.join(f'<li>{e(t[1])}</li>' for t in c['traits'])}</ul>
<p class="q">「{e(c['line'][1])}」<small>{e(c['line'][0])}</small></p>
<dl><dt>帯の精</dt><dd><b>{e(c['spirit'][1])}</b>（{e(c['spirit'][3])}）</dd><dt>好きなもの</dt><dd>{e(c['likes'][1])}</dd></dl>
{extra}<details><summary>ChatGPTへの指示文</summary><pre>{e(pr)}</pre><button type="button" class="cp">コピーする</button></details></div></article>'''

page = f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Moonbond 27宿キャラクター設定（案）</title><style>
:root{{--night:#12264f;--paper:#f6f0e1;--ink:#1d1b27;--ink2:#5a566c;--kin:#d6b05a;--shu:#d4472a}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--night);color:var(--paper);font-family:"Hiragino Sans","Noto Sans JP",sans-serif;font-size:17px;line-height:1.7}}
header{{max-width:1100px;margin:0 auto;padding:24px 16px 8px}}h1{{font-family:"Hiragino Mincho ProN","Noto Serif JP",serif;font-size:26px;margin:0 0 6px}}
header p{{margin:0 0 8px;color:#bcc8e2;font-size:16px}}header ol{{margin:0;padding-left:1.4em;color:#e7ecf6;font-size:16px}}
.g{{max-width:1100px;margin:0 auto;padding:16px;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}}
.c{{background:var(--paper);color:var(--ink);border-radius:18px;overflow:hidden;display:flex;flex-direction:column}}
.c>img{{width:100%;aspect-ratio:5/4;object-fit:cover;display:block}}
.b{{padding:14px 16px 18px;display:flex;flex-direction:column;gap:8px}}
.sh{{margin:0;font-size:14.5px;color:var(--ink2);display:flex;align-items:center;gap:8px}}
.kj{{width:28px;height:28px;border-radius:50%;background:var(--night);color:var(--kin);display:inline-grid;place-items:center;font-weight:700;font-size:15px}}
h2{{margin:0;font-family:"Hiragino Mincho ProN","Noto Serif JP",serif;font-size:26px;display:flex;align-items:baseline;gap:10px}}
h2 small{{font-family:Georgia,serif;font-size:17px;color:var(--ink2);font-weight:400}}
.t{{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}}.t li{{background:var(--night);color:var(--paper);border-radius:999px;padding:2px 12px;font-size:15px;font-weight:700}}
.q{{margin:0;background:#fbf3d9;border-radius:14px;padding:10px 12px;font-weight:700}}.q small{{display:block;font-weight:400;color:var(--ink2);font-size:14.5px}}
dl{{margin:0;display:grid;grid-template-columns:auto 1fr;gap:4px 10px;font-size:15.5px}}dt{{color:var(--shu);font-weight:700}}dd{{margin:0}}
.note{{margin:0;font-weight:700;color:#17513a}}.dl{{font-size:15px;font-weight:700;color:var(--shu)}}
.lb{{position:fixed;inset:0;background:rgba(10,18,40,.92);display:none;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:16px;z-index:9}}
.lb.on{{display:flex}}.lb img{{max-width:100%;max-height:75vh;border-radius:10px;background:#efe6cf}}
.lb p{{margin:0;color:#e7ecf6;font-size:15px;text-align:center}}
.lb button{{border:0;border-radius:999px;background:var(--paper);color:var(--ink);font:inherit;font-weight:700;padding:10px 28px}}
.sheet{{width:100%;height:auto;border-radius:10px;background:#efe6cf}}
details{{background:#ebe2cc;border-radius:12px;padding:10px 12px}}summary{{font-weight:700;cursor:pointer}}
pre{{white-space:pre-wrap;font-family:inherit;font-size:14.5px;line-height:1.6;margin:8px 0}}
.cp{{width:100%;border:0;border-radius:10px;background:var(--shu);color:#fff6ea;font:inherit;font-weight:700;padding:10px}}
</style></head><body><header><h1>27宿のキャラクター設定（案）</h1>
<p>各カードの「ChatGPTへの指示文」で、表情4種の設定シートを描いてもらえます。</p>
<ol><li>ChatGPTで新しいチャットを開く</li><li>1枚目にそのキャラの絵（moonbondjp.win/art/chars/〇〇.webp）、2枚目に<b>ことはの設定シート</b>（ことはのカードの「ChatGPTに添付する用」から保存）を添付</li><li>指示文をコピーして送る</li></ol></header>
<main class="g">{cards}</main>
<div class="lb" id="lb"><img id="lbi" alt=""><p>画像を長押しして「写真に保存」</p><button type="button" id="lbc">閉じる</button></div>
<script>(function(){{var lb=document.getElementById('lb'),im=document.getElementById('lbi');document.querySelectorAll('.dl').forEach(function(a){{a.addEventListener('click',function(ev){{ev.preventDefault();im.src=a.getAttribute('href');lb.classList.add('on');}});}});function cl(){{lb.classList.remove('on');im.removeAttribute('src');}}document.getElementById('lbc').addEventListener('click',cl);lb.addEventListener('click',function(ev){{if(ev.target===lb)cl();}});}})();
document.querySelectorAll('.cp').forEach(function(b){{b.addEventListener('click',function(){{var t=b.previousElementSibling.textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){{b.textContent='コピーしました'}},function(){{var r=document.createRange();r.selectNodeContents(b.previousElementSibling);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='選択しました。長押しでコピー'}});setTimeout(function(){{b.textContent='コピーする'}},2500);}});}});</script>
</body></html>'''
(OUT / 'index.html').write_text(page, encoding='utf-8')
print('ok')

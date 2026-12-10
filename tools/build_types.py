# 「あなたのタイプはどの子？」ページ（public/types/index.html）を作る。何度実行しても同じ結果。
import json, re, html, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from char_profiles import CHARS
from type_content import GROUPS, GROUP_DESC, TYPES, LETTERS, WHY, group

PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
e = lambda t: html.escape(t, quote=True)
star = open(os.path.join(PUB, 'mansions/star/index.html'), encoding='utf-8').read()
style = star[star.index('<style>'):star.index('</style>') + 8]
footer = star[star.index('<footer>'):star.index('</footer>') + 9]
top = open(os.path.join(PUB, 'index.html'), encoding='utf-8').read()
VER = dict(re.findall(r"'([a-z-]+)':(\d+)", re.search(r"var CHARS = \{[^}]*\}", top).group(0)))
s = open(os.path.join(PUB, 'full/index.html'), encoding='utf-8').read()
i = s.find('var M = ['); j = s.find('\n];', i)
M = [re.match(r"\['(.)','([^']*)','([^']*)','([^']*)'", l).groups() for l in s[i:j].split('\n')[1:]]

ORDER = ['NT', 'NF', 'SJ', 'SP']
BY = {}
for k, c in enumerate(CHARS): BY.setdefault(c['mbti'], []).append((k, c))
types_in = {g: sorted(t for t in TYPES if group(t) == g) for g in ORDER}

URL = 'https://moonbondjp.win/types/'
TITLE = 'Your MBTI Type as a Japanese Moon Girl: 16 Types × 27 Shukuyō Mansions | Moonbond'
DESC = ('Pick your MBTI-style four letters and meet the girl of Japanese moon astrology (Shukuyō) who shares your type, '
        'from INTJ to ESFP. Then find your real moon mansion from your birthday, free.')

picker = ''.join(
    f'<div class="prow"><span class="pg">{GROUPS[g][0]}</span>' +
    ''.join(f'<a href="#{t.lower()}" style="background:{GROUPS[g][2]}">{t}</a>' for t in types_in[g]) + '</div>'
    for g in ORDER)

secs = ''
for g in ORDER:
    col = GROUPS[g][2]
    cards = ''
    for t in types_in[g]:
        girls = ''
        for k, c in BY[t]:
            m = M[k]; slug = c['slug']; short = m[2]
            girls += (f'<a class="girl" href="/mansions/{slug}/"><img src="/art/chars2/{slug}-s.webp?v={VER.get(slug, 1)}" alt="{e(c["name"][0])}, the {e(short)} Mansion girl" width="640" height="512" loading="lazy" decoding="async">'
                      f'<span class="gn"><b>{e(c["name"][0])}</b>{e(short)} Mansion <span lang="ja">{m[0]}宿</span></span>'
                      f'<span class="ga">{e(m[3])}</span><span class="gw">{e(WHY[slug][0])}</span></a>')
        letters = ' · '.join(f'{x} {LETTERS[x][0]}' for x in t)
        names = ' and '.join(c['name'][0] for _, c in BY[t])
        cards += (f'<article class="card ty" id="{t.lower()}"><div class="ptype"><b style="background:{col}">{t}</b>'
                  f'<div><h3>{t}: {e(names)}</h3><small style="color:{col}">{letters}</small></div></div>'
                  f'<p>{e(TYPES[t][0])}</p><div class="girls">{girls}</div></article>')
    secs += (f'<section class="grp-s"><h2><span class="pill" style="background:{col}">{g}</span>{GROUPS[g][0]}</h2>'
             f'<p class="gd">{e(GROUP_DESC[g][0])}</p>{cards}</section>')

FAQ = [
 ("Which Shukuyō mansion matches my MBTI type?",
  "Moonbond gives each of the 27 moon-mansion girls one of the 16 four-letter types, based on her personality. Pick your letters above to meet the girl who shares yours."),
 ("Is this an official MBTI result?",
  "No. The four letters are a playful second lens in the style of MBTI 16-type personality tests. They are not an official assessment, and they are not part of traditional Shukuyō."),
 ("How do I find my real moon mansion?",
  "Your mansion comes from where the Moon stood on your birthday in the old Japanese lunar calendar. Enter your birthday in Moonbond's free reading to see it. Your type and your mansion may differ, and the gap is part of the fun."),
]
faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Moonbond", "item": "https://moonbondjp.win/"},
        {"@type": "ListItem", "position": 2, "name": "16 types", "item": URL}]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

EXTRA_CSS = """.ptype{display:flex;align-items:center;gap:12px}
.ptype>b{flex:none;color:#fff;border-radius:12px;padding:8px 10px;font-family:var(--display);font-weight:800;font-size:21px;letter-spacing:.04em;line-height:1}
.ptype h3{font-size:20px}.ptype small{display:block;font-size:13.5px;font-weight:700}
.picker{display:flex;flex-direction:column;gap:8px;grid-column:1/-1}
.prow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;max-width:420px}.pg{grid-column:1/-1;font-size:13.5px;font-weight:700;margin-top:2px;color:var(--mist)}
.prow a{color:#fff;text-decoration:none;font-family:var(--display);font-weight:800;font-size:16px;border-radius:10px;padding:10px 0;text-align:center}
.prow a:hover{filter:brightness(1.12)}
.grp-s{display:flex;flex-direction:column;gap:12px;scroll-margin-top:12px}
.grp-s h2{display:flex;align-items:center;gap:10px;font-size:24px;margin-top:10px}.gd{color:var(--mist);margin-top:-6px}
.pill{color:#fff;border-radius:999px;padding:2px 12px;font-size:15px;font-family:var(--body)}
.ty{scroll-margin-top:12px}.girls{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.girl:only-child{grid-column:1/-1;display:grid;grid-template-columns:44% 1fr;align-content:start;gap:4px 0;padding:0}
.girl:only-child img{grid-row:1/5;height:100%;margin:0}.girl:only-child span:nth-child(2){padding-top:12px}.girl:only-child span:last-child{padding-bottom:12px}
.girl{display:flex;flex-direction:column;gap:4px;background:var(--paper-2);border-radius:14px;overflow:hidden;text-decoration:none;padding-bottom:12px}
.girl img{display:block;width:100%;height:auto;aspect-ratio:5/4;object-fit:cover;margin-bottom:6px}
.girl span{padding:0 12px}.gn{font-size:14px;line-height:1.35}.gn b{font-family:var(--display);font-size:19px;display:block}
.ga{font-size:13.5px;color:var(--shu);font-weight:700;line-height:1.35}.gw{font-size:13.5px;color:var(--ink-2);line-height:1.5}
.gn span{padding:0}
.girl:hover .gn b{text-decoration:underline}
.faq details{border-top:1px solid rgba(29,27,39,.14);padding:12px 0}.faq details:first-of-type{border-top:0}
.faq summary{cursor:pointer;font-weight:700}.faq details p{margin:8px 0 0}
"""
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Moonbond">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="{e(TITLE)}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:image" content="https://moonbondjp.win/art/og-v2.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap" rel="stylesheet">
{style.replace('</style>', EXTRA_CSS + '</style>')}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="/analytics.js" defer></script>
</head>
<body>
<header class="top wrap"><a class="brand" href="/"><span class="brand-moon" aria-hidden="true"></span><span class="brand-name">Moonbond</span><span class="brand-jp" lang="ja">月の縁</span></a></header>
<div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="/">Moonbond</a><span aria-hidden="true">›</span><span>16 types</span></nav>
<main>
<section class="hero" style="grid-template-columns:1fr"><div><p class="ey">16 types × 27 moon mansions</p><h1>Which moon girl shares your type?</h1>
<p class="sub">Every girl of Shukuyō, Japan's moon astrology, has one of the 16 MBTI-style four-letter types. Tap your letters to meet yours.</p></div>
<div class="picker">{picker}</div></section>
{secs}
<section class="cta"><h2>Your type is how you act. Your mansion is who you were born as.</h2><p>Enter your birthday to find your real moon mansion. It may not be the girl above, and the gap says a lot about you.</p><a class="btn" href="/#start">Find your mansion free</a></section>
<section class="card faq"><h2>Questions</h2>{faq}</section>
</main>
</div>
{footer}
</body>
</html>
'''
os.makedirs(os.path.join(PUB, 'types'), exist_ok=True)
open(os.path.join(PUB, 'types/index.html'), 'w', encoding='utf-8').write(page)

sm = os.path.join(PUB, 'sitemap.xml'); x = open(sm, encoding='utf-8').read()
if URL not in x:
    x = x.replace('</urlset>', f'<url><loc>{URL}</loc></url>\n</urlset>'); open(sm, 'w', encoding='utf-8').write(x)
print('ok', len(page) // 1024, 'KB')

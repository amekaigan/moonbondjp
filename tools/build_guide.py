# 「Shukuyo astrology とは」の入門ページ（public/shukuyo-astrology/index.html）を作る。何度実行しても同じ結果。
# 月ごとの最初の宿（FIRST）と縁の並び（REL9）は、トップの計算（public/index.html の script#core）から読む。
import json, re, html, os

PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
e = lambda t: html.escape(t, quote=True)
rd = lambda p: open(os.path.join(PUB, p), encoding='utf-8').read()
star, top, full, idx = rd('mansions/star/index.html'), rd('index.html'), rd('full/index.html'), rd('mansions/index.html')
style = star[star.index('<style>'):star.index('</style>') + 8]
footer = star[star.index('<footer>'):star.index('</footer>') + 9]
i = full.find('var M = ['); j = full.find('\n];', i)
M = [re.match(r"\['(.)','([^']*)','([^']*)','([^']*)'", l).groups() for l in full[i:j].split('\n')[1:]]
SLUG = {n: u for u, n in re.findall(r'<a class="gcard" href="(/mansions/[a-z-]+/)">.*?<strong>([^<]+)</strong>', idx)}
FIRST = json.loads(re.search(r'var FIRST = (\[[^\]]*\]);', top).group(1))
assert len(M) == 27 and all(m[2] in SLUG for m in M) and len(FIRST) == 13
link = lambda k: f'<a href="{SLUG[M[k][2]]}"><span lang="ja">{M[k][0]}</span> {e(M[k][2])}</a>'

BONDS = [('mirror', 'Mirror', '命', 'Mei', '1', 'You were born under the same mansion.'),
 ('prosperity-kinship', 'Prosperity & Kinship', '栄親', 'Eishin', '2, 9, 11, 18, 20, 27', "The luckiest bond. Growth on one side, warmth on the other."),
 ('friendship-waning', 'Friendship & Waning', '友衰', 'Yusui', '3, 8, 12, 17, 21, 26', 'Easy company, with one of you giving a little more.'),
 ('comfort-disruption', 'Comfort & Disruption', '安壊', 'Ankai', '4, 7, 13, 16, 22, 25', 'Strong pull. One feels safe, the other feels shaken.'),
 ('risk-achievement', 'Risk & Achievement', '危成', 'Kisei', '5, 6, 14, 15, 23, 24', 'Different minds that sharpen each other.'),
 ('karmic-thread', 'Karmic Thread', '業胎', 'Gyotai', '10, 19', 'A bond tradition ties to past and future lives.')]
# 縁の番号を、トップと同じ計算で確かめる
R9 = ['ei', 'sui', 'an', 'ki', 'sei', 'kai', 'yu', 'shin']; KEY = {'mirror': ['mei'], 'prosperity-kinship': ['ei', 'shin'], 'friendship-waning': ['yu', 'sui'],
 'comfort-disruption': ['an', 'kai'], 'risk-achievement': ['ki', 'sei'], 'karmic-thread': ['go', 'tai']}
for b in BONDS:
    got = [p for p in range(1, 28) if (['mei', 'go', 'tai'][(p - 1) // 9] if (p - 1) % 9 == 0 else R9[(p - 1) % 9 - 1]) in KEY[b[0]]]
    assert ', '.join(map(str, got)) == b[4], b

URL = 'https://moonbondjp.win/shukuyo-astrology/'
TITLE = 'What Is Shukuyo Astrology? Japanese Moon Signs & 27 Mansions Explained | Moonbond'
DESC = ("Shukuyo (宿曜) is Japanese moon sign astrology built on 27 lunar mansions. See how to find your sign by date of birth, "
        "how compatibility works, and how it differs from the Japanese zodiac.")
FAQ = [
 ("Is Shukuyo the same as the Japanese zodiac?",
  "No. The Japanese zodiac (eto) gives you one of 12 animals from your birth year. Shukuyo gives you one of 27 lunar mansions from your birth date, so two people born in the same year usually have different signs."),
 ("Is Shukuyo the same as a Western moon sign?",
  "No. A Western moon sign is one of 12 zodiac signs, set by where the Moon was at your exact birth time. Shukuyo counts the days of the old Japanese lunar calendar, so you only need your date of birth."),
 ("Is it Shukuyo, Sukuyo or Sukuyodo?",
  "All three point to the same tradition. 宿曜 is read Shukuyō or Sukuyō, and people often drop the long mark in English. Sukuyōdō (宿曜道) means the way, or practice, of Sukuyō."),
 ("How is it related to the Indian nakshatras?",
  "They share a root. The 27 mansions came from Indian astrology to China with Buddhist texts, and from there to Japan. The Japanese method then follows the lunisolar calendar, so your nakshatra and your Shukuyo mansion may not match."),
 ("Which Shukuyo signs are the best match?",
  "The bond counted as luckiest is Prosperity & Kinship (Eishin). Every mansion shares it with six others. Each mansion page lists its six best matches."),
]
faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Moonbond", "item": "https://moonbondjp.win/"},
        {"@type": "ListItem", "position": 2, "name": "What is Shukuyo astrology?", "item": URL}]},
    {"@type": "Article", "headline": "What is Shukuyo astrology?", "description": DESC, "mainEntityOfPage": URL, "inLanguage": "en",
     "image": "https://moonbondjp.win/art/og-v2.jpg", "publisher": {"@type": "Organization", "name": "Moonbond", "url": "https://moonbondjp.win/"}},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
months = ''.join(f'<tr><td>Month {m}</td><td>{link(FIRST[m])}</td></tr>' for m in range(1, 13))
bonds = ''.join(f'<tr><td><a href="/bonds/{s}/">{e(n)}</a><br><span class="small"><span lang="ja">{k}</span> {r}</span></td><td>{e(t)}<br><span class="small">Count: {c}</span></td></tr>' for s, n, k, r, c, t in BONDS)
allm = ''.join(f'<tr><td>{link(k)}</td><td>{e(m[3])}</td></tr>' for k, m in enumerate(M))
CSS = """.tbl td:first-child{white-space:normal}
.steps{padding-left:1.3em}.steps li{margin:6px 0}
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
{style.replace('</style>', CSS + '</style>')}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="/analytics.js" defer></script>
</head>
<body>
<header class="top wrap"><a class="brand" href="/"><span class="brand-moon" aria-hidden="true"></span><span class="brand-name">Moonbond</span><span class="brand-jp" lang="ja">月の縁</span></a></header>
<div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="/">Moonbond</a><span aria-hidden="true">›</span><span>What is Shukuyo astrology?</span></nav>
<main>
<section class="hero" style="grid-template-columns:1fr"><div><p class="ey"><span lang="ja">宿曜占星術</span> · Japanese moon signs</p><h1>What is Shukuyo astrology?</h1>
<p class="sub">Shukuyo is a Japanese astrology of the Moon. Your date of birth gives you one of 27 lunar mansions, and two mansions together show the bond between two people.</p></div></section>
<section class="card"><h2>Shukuyo in short</h2><p>Shukuyō (<span lang="ja">宿曜</span>, also written Shukuyo or Sukuyo) divides the Moon's path into 27 parts called mansions, or <i>shuku</i>. The one that belongs to your birthday is your Japanese moon sign.</p>
<p>Its source text, the Sukuyō-kyō, reached Japan from Tang China in the 9th century. Tradition credits the monk Kūkai with bringing it in 806. In Japan today it is best known for reading relationships.</p></section>
<section class="cta"><h2>Find your Japanese moon sign</h2><p>Enter your birthday to see your mansion. Add a second birthday to see the bond you share. Free, and no birth time needed.</p><a class="btn" href="/#start">Open the free calculator</a></section>
<section class="card"><h2>How your sign is worked out from your date of birth</h2><ol class="steps"><li>Convert your birthday to the old Japanese lunisolar calendar.</li><li>Find the mansion that opens that lunar month in the table below.</li><li>Count forward one mansion for each day, with day 1 as the opening mansion. After Granary, go back to Pleiades.</li></ol>
<p><b>Example:</b> November 14, 1995 was day 22 of lunar month 9. Month 9 opens with Root. Counting 22 mansions from Root, with Root as 1, lands on <a href="/mansions/star/">Star</a>.</p>
<table class="tbl"><tbody>{months}</tbody></table><p class="small">A leap month uses the opening mansion of the month it repeats.</p></section>
<section class="card"><h2>How Shukuyo compatibility works</h2><p class="lead">Count from your mansion to the other person's, with your own as 1. The number tells you which of six bonds you share.</p><table class="tbl"><tbody>{bonds}</tbody></table><p class="small">Most bonds feel different from each side, so a full reading looks at the pair in both directions. <a href="/bonds/">Read about the 6 bonds</a>.</p></section>
<section class="card"><h2>The 27 Japanese moon signs</h2><p class="lead">In counting order. Tap a mansion for its personality, love style and best matches. The short names on the right are Moonbond's own.</p><table class="tbl"><tbody>{allm}</tbody></table></section>
<section class="card faq"><h2>Questions about Shukuyo</h2>{faq}</section>
</main>
</div>
{footer}
</body>
</html>
'''
os.makedirs(os.path.join(PUB, 'shukuyo-astrology'), exist_ok=True)
open(os.path.join(PUB, 'shukuyo-astrology/index.html'), 'w', encoding='utf-8').write(page)
sm = os.path.join(PUB, 'sitemap.xml'); x = open(sm, encoding='utf-8').read()
if URL not in x:
    x = x.replace('</urlset>', f'<url><loc>{URL}</loc></url>\n</urlset>'); open(sm, 'w', encoding='utf-8').write(x)
print('ok', len(page) // 1024, 'KB')

# 16タイプ（MBTI風の4文字）をサイトに入れる
#  ・宿ページ（public/mansions/<slug>/index.html）… 「この子のタイプ」カードを足す
#  ・トップ（public/index.html）… 無料鑑定の結果カードに、タイプの4文字と一言を添える
# 何度実行しても同じ結果になる（目印のあいだを差し替える）
import json, re, html, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from char_profiles import CHARS
from type_content import GROUPS, TYPES, LETTERS, WHY, group

ROOT = os.path.join(os.path.dirname(__file__), '..', 'public')
CSS = (".ptype{display:flex;align-items:center;gap:12px}.ptype[hidden]{display:none}\n"
       ".ptype>b{flex:none;color:#fff;border-radius:12px;padding:8px 10px;font-family:var(--display);font-weight:800;font-size:21px;letter-spacing:.04em;line-height:1}\n"
       ".ptype small{display:block;font-size:13px;font-weight:700}\n"
       ".ptype p,.ptype span{font-size:15.5px;line-height:1.5}\n")

def esc(t): return html.escape(t, quote=False)

def put(s, start, end, block, before):
    if start in s:
        i = s.index(start); j = s.index(end, i) + len(end)
        return s[:i] + block + s[j:]
    k = s.index(before)
    return s[:k] + block + '\n\n' + s[k:]

def add_css(s):
    if '.ptype{' in s: return s
    return s.replace('</style>', CSS + '</style>', 1)

# ---- 宿ページ ----
for c in CHARS:
    slug, t = c['slug'], c['mbti']
    g = GROUPS[group(t)]
    p = os.path.join(ROOT, 'mansions', slug, 'index.html')
    s = open(p, encoding='utf-8').read()
    short = re.search(r'<h1>([^<]+?) Mansion <span', s).group(1)
    letters = ''.join(f'<span class="chip">{x} · {LETTERS[x][0]}</span>' for x in t)
    block = (
        "<!--type-start-->\n"
        f'<section class="card"><h2>The {esc(short)} girl\'s personality type</h2>'
        f'<div class="ptype"><b style="background:{g[2]}">{t}</b><div><small style="color:{g[2]}">{g[0]} · 16-type personality</small><p>{esc(TYPES[t][0])}</p></div></div>'
        f'<div class="chips">{letters}</div>'
        f'<p><b>Why {t}?</b> {esc(WHY[slug][0])}</p>'
        f'<p class="small">The four letters are a playful second lens, in the style of MBTI 16-type personality tests. They are not part of traditional Shukuyō. <a href="/types/#{t.lower()}">See the moon girl for every type</a>.</p></section>\n'
        "<!--type-end-->")
    s = put(s, '<!--type-start-->', '<!--type-end-->', block, '<!--extra-start-->')
    open(p, 'w', encoding='utf-8').write(add_css(s))

# ---- トップの鑑定カード ----
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
PT = {c['slug']: c['mbti'] for c in CHARS}
TD = {k: [v[0], v[1]] for k, v in TYPES.items()}
GC = {k: [v[0], v[1], v[2]] for k, v in GROUPS.items()}
js = ("/*type-start*/\n"
      "/* 16タイプ（MBTI風）… tools/add_type.py が書き込む。ここは手で直さない */\n"
      f"var PTYPE = {json.dumps(PT)};\n"
      f"var PTD = {json.dumps(TD, ensure_ascii=False)};\n"
      f"var PGRP = {json.dumps(GC, ensure_ascii=False)};\n"
      "function ptGroup(t){ return t.slice(1,3) === 'NT' ? 'NT' : t.slice(1,3) === 'NF' ? 'NF' : (t[3] === 'J' ? 'SJ' : 'SP'); }\n"
      "function renderType(idx){\n"
      "  var el = $('rType'), t = PTYPE[charSlug(idx)];\n"
      "  if (!el) return; if (!t){ el.hidden = true; return; }\n"
      "  var g = PGRP[ptGroup(t)];\n"
      "  el.innerHTML = '<b style=\"background:' + g[2] + '\">' + t + '</b><span><small style=\"color:' + g[2] + '\">' + L(g[0] + ' · 16-type personality (MBTI-style)', g[1] + ' · 16タイプ（MBTI）で見ると') + '</small>' + L(PTD[t][0], PTD[t][1]) + '</span>';\n"
      "  el.hidden = false;\n"
      "}\n"
      "/*type-end*/")
s = put(s, '/*type-start*/', '/*type-end*/', js, '/* ---------- reading card ---------- */')
if 'id="rType"' not in s:
    s = s.replace('<ul class="chips" id="rKw"></ul>', '<ul class="chips" id="rKw"></ul>\n          <div class="ptype" id="rType" hidden></div>', 1)
call = "\n  renderType(idx);"
anchor = "  $('rKw').innerHTML = L(m[5], j[2]).map(function(k){ return '<li class=\"chip\">' + k + '</li>'; }).join('');"
if anchor + call not in s:
    assert anchor in s
    s = s.replace(anchor, anchor + call, 1)
open(p, 'w', encoding='utf-8').write(add_css(s))
print('ok')

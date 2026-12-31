# Step 5b: tabs header like the sample: heading left, pill tabs right (tab design 4 + CSS)
import json, re, sys
ROOT = sys.argv[1]
P = ROOT + '/templates/index.json'
raw = open(P, encoding='utf-8').read()
m = re.match(r'^(/\*.*?\*/\s*)', raw, re.S)
head = m.group(1) if m else ''
d = json.loads(raw[len(head):])
st = d['sections']['collection_tab_hm']['settings']
st['tab_style'] = 'tab_desgin_4'
st['text_alignment'] = 'text-left'
open(P, 'w', encoding='utf-8').write(head + json.dumps(d, ensure_ascii=False, indent=2) + '\n')

C = ROOT + '/assets/custom-inner-demo.css'
css = open(C, encoding='utf-8').read()
MARK = '/* === Homingmbh homepage: product tabs (collection-tab) — 2026-12-31 === */'
i = css.index(MARK)
j = css.find('\n\n', i)
css = css[:i].rstrip() + ('\n\n' + css[j:].lstrip() if j != -1 else '')
S = '.template-index [id$="__collection_tab_hm"]'
T = f'{S} .tab-desgin-4 .bls__collection-tab-item'
rules = [MARK,
 f'{S} .tab-design-with-heading{{justify-content:space-between;align-items:center;gap:16px 24px;flex-wrap:wrap;margin-bottom:28px}}',
 f'{S} .tab-design-with-heading>.bls__section-header:not(.tab-header){{margin:0!important}}',
 f'{S} .tab-design-with-heading .bls__section-heading:not(.bls__collection-tab-item){{font-size:clamp(26px,3vw,38px);line-height:1.1;margin:0}}',
 f'{S} .tab-header.tab-desgin-4{{display:flex;gap:6px;margin:0!important;padding:6px;border-radius:999px;background:#fff;border:1px solid #e3e8f2;box-shadow:0 10px 30px -18px rgba(11,16,32,.35);max-width:100%;overflow-x:auto;scrollbar-width:none}}',
 f'{S} .tab-header.tab-desgin-4::-webkit-scrollbar{{display:none}}',
 f'{T}{{margin:0!important;padding:10px 20px!important;border-radius:999px;text-transform:none;font-size:14px;font-weight:600;letter-spacing:0;color:#4a5570;transition:background .25s,color .25s,box-shadow .25s}}',
 f'{T}::before{{display:none}}',
 f'{T}:hover{{background:#f1f4fa;color:#0b1020}}',
 f'{T}.active{{background:#0b1020;color:#fff;box-shadow:0 0 0 3px rgba(255,181,71,.45)}}',
 f'{S} .bls__product-item{{border-radius:20px;transition:transform .3s,box-shadow .3s}}',
 f'{S} .bls__product-item:hover{{transform:translateY(-4px);box-shadow:0 24px 60px -24px rgba(255,160,60,.55),0 0 0 1px rgba(255,181,71,.35)}}',
 f'@media (max-width:767px){{{S} .tab-design-with-heading{{margin-bottom:18px}}{S} .tab-header.tab-desgin-4{{width:100%}}{T}{{padding:9px 14px!important;font-size:13px;white-space:nowrap}}}}',
 f'@media (prefers-reduced-motion:reduce){{{S} .bls__product-item,{T}{{transition:none}}{S} .bls__product-item:hover{{transform:none}}}}']
css = css.rstrip() + '\n\n' + '\n'.join(rules) + '\n'
open(C, 'w', encoding='utf-8').write(css)
print('ok')

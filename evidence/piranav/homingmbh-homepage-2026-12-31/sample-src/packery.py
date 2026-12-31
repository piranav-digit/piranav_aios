# Step 6: style grid "Entdecken Sie Ihren Stil" (collection-packery) under the product tabs
import json, re, sys
ROOT = sys.argv[1]
P = ROOT + '/templates/index.json'
raw = open(P, encoding='utf-8').read()
m = re.match(r'^(/\*.*?\*/\s*)', raw, re.S)
head = m.group(1) if m else ''
d = json.loads(raw[len(head):])
SID = 'collection_packery_WBVazc'
items = [('spinnen', 'Spinnenlampen', 'spinnenlampen', 'skulpturale-pendelleuchte-dezentrale-vintage-haengelampe-loft-o-29cm-e27.jpg'),
         ('hanf', 'Hanfseil', 'hanfseil-pendelleuchten', 'hanfseil-kaefig-pendelleuchte-o30cm-dezentrale-industrie-esstischlampe-e27.jpg'),
         ('zug', 'Flaschenzug', 'flaschenzug-pendelleuchten', 'hoehenverstellbare-pendelleuchte-vintage-seilzug-haengelampe-o32cm-e27-rot.jpg'),
         ('steam', 'Steampunk', 'rohr-und-steampunk-leuchten', 'vintage-wasserrohr-wandlampe-steampunk-industrial-3.jpg'),
         ('schirm', 'Lampenschirme', 'lampenschirme', 'lampenschirm-e27-ersatz-deckenlampe-13cm-metall-pendelleuchte-esszimmer-kueche-2.jpg')]
s = d['sections'][SID]
s['blocks'] = {f'style_{k}': {'type': 'collection_item', 'settings': {'title_collection': t, 'collection': h, 'image': f'shopify://shop_images/{f}'}}
               for k, t, h, f in items}
s['block_order'] = [f'style_{k}' for k, *_ in items]
s['disabled'] = False
s['settings'].update({'heading': 'Entdecken Sie Ihren Stil', 'text_alignment': 'text-left', 'container': 'container',
                      'color_scheme': d['sections']['collection_tab_hm']['settings']['color_scheme'],
                      'hover_effect': 'zoom', 'show_count_product': True, 'image_ratio': 'original',
                      'column_gap': 20, 'padding_top': 40, 'padding_bottom': 20, 'reset_spacing': False})
order = d['order']
order.remove(SID)
order.insert(order.index('collection_tab_hm') + 1, SID)
open(P, 'w', encoding='utf-8').write(head + json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print('order:', [d['sections'][k]['type'] + ('(off)' if d['sections'][k].get('disabled') else '') for k in order])

C = ROOT + '/assets/custom-inner-demo.css'
css = open(C, encoding='utf-8').read()
MARK = '/* === Homingmbh homepage: style grid (collection-packery) — 2026-12-31 === */'
if MARK in css:
    i = css.index(MARK); j = css.find('\n\n', i)
    css = css[:i].rstrip() + ('\n\n' + css[j:].lstrip() if j != -1 else '')
S = f'.template-index [id$="__{SID}"]'
G = f'{S} .bls__collection-packery-content .row.d-grid'
rules = [MARK,
 f'{S} .bls__section-heading{{font-size:clamp(26px,3vw,38px);line-height:1.1}}',
 f'{G}{{display:grid!important;grid-template-columns:2fr 1fr 1fr!important;grid-template-rows:260px 260px;gap:20px;margin:0}}',
 f'{G}>.bls__collection-column{{grid-area:auto!important;width:auto;max-width:none;padding:0;margin:0}}',
 f'{G}>.bls__collection-column:first-child{{grid-row:span 2!important}}',
 f'{S} .collection-item,{S} .bls__collection-image,{S} .collection-item-link{{height:100%!important;margin:0!important}}',
 f'{S} .collection-item{{position:relative;border-radius:24px;overflow:hidden;background:#111;transition:box-shadow .3s}}',
 f'{S} .collection-item:hover{{box-shadow:0 24px 60px -24px rgba(255,160,60,.55),0 0 0 1px rgba(255,181,71,.35)}}',
 f'{S} .bls__responsive-image{{position:relative;height:100%!important;padding-top:0!important;border-radius:0}}',
 f'{S} .bls__responsive-image img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .7s}}',
 f'{S} .collection-item:hover .bls__responsive-image img{{transform:scale(1.06)}}',
 f'{S} .collection-item-link::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,rgba(5,8,18,.85));pointer-events:none;z-index:1}}',
 f'{S} .bls__collection-infor{{left:22px!important;right:22px!important;bottom:20px!important;display:flex!important;flex-direction:column-reverse;align-items:flex-start!important;justify-content:flex-end;gap:2px;z-index:2}}',
 f'{S} .bls__collection-infor .bls__collection-title,{S} .bls__collection-infor.show-count{{margin:0!important;padding:0!important;width:auto!important;max-width:none!important;background:none!important;border:0!important;box-shadow:none!important;text-align:left!important}}',
 f'{S} .bls__collection-title a{{color:#fff!important;text-transform:none!important;font-size:24px;font-weight:700;line-height:1.15}}',
 f'{G}>.bls__collection-column:first-child .bls__collection-title a{{font-size:34px}}',
 f'{S} .bls__collection-count{{color:#ffb547!important;font-size:13px;font-weight:600}}',
 f'{S} .bls__collection-count span{{display:inline!important}}',
 f'@media (max-width:767px){{{G}{{grid-template-columns:1fr 1fr!important;grid-template-rows:240px 170px 170px;gap:12px}}{G}>.bls__collection-column:first-child{{grid-column:span 2!important;grid-row:auto!important}}{S} .bls__collection-infor{{left:14px!important;right:14px!important;bottom:14px!important}}{S} .bls__collection-title a{{font-size:18px}}{G}>.bls__collection-column:first-child .bls__collection-title a{{font-size:26px}}{S} .collection-item{{border-radius:18px}}}}',
 f'@media (prefers-reduced-motion:reduce){{{S} .bls__responsive-image img{{transition:none}}{S} .collection-item:hover .bls__responsive-image img{{transform:none}}}}']
css = css.rstrip() + '\n\n' + '\n'.join(rules) + '\n'
open(C, 'w', encoding='utf-8').write(css)
print('css ok')

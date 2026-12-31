# Step 5: collection-tab "Finden Sie Ihr Licht" under the tiles; switch off the Wandleuchten carousel
import json, re, sys
ROOT = sys.argv[1]
P = ROOT + '/templates/index.json'
raw = open(P, encoding='utf-8').read()
m = re.match(r'^(/\*.*?\*/\s*)', raw, re.S)
head = m.group(1) if m else ''
d = json.loads(raw[len(head):])
SID = 'collection_tab_hm'
tabs = [('pendel', 'Pendelleuchten', 'einzel-pendelleuchten'), ('decke', 'Deckenleuchten', 'deckenleuchten'),
        ('wand', 'Wandleuchten', 'wandleuchten-verstellbar'), ('krone', 'Kronleuchter', 'kronleuchter')]
d['sections'][SID] = {
    'type': 'collection-tab',
    'blocks': {f'tab_{k}': {'type': 'collection', 'settings': {'title': t, 'collection': h}} for k, t, h in tabs},
    'block_order': [f'tab_{k}' for k, _, _ in tabs],
    'settings': {'heading': 'Finden Sie Ihr Licht', 'description': '<p></p>', 'text_alignment': 'text-center',
                 'container': 'container', 'color_scheme': '', 'tab_design': 'horizontal', 'tab_style': 'tab_desgin_3',
                 'tab_type': 'grid', 'limit_products': 8, 'item_desktop': 4, 'column_gap': 20,
                 'carousel_autoplay': False, 'carousel_loop': False, 'carousel_arrows': False, 'carousel_bullets': False,
                 'show_bullet_mobile': False, 'number_of_rows': 2, 'load_more_button_enable': True,
                 'button_action': 'redirect', 'button_label': 'Alle ansehen', 'button_type': 'secondary',
                 'padding_top': 40, 'padding_bottom': 20, 'reset_spacing': False}}
order = d['order']
if SID in order: order.remove(SID)
order.insert(order.index('collection_list_D8AnCE') + 1, SID)
WAND = '57df02ca-a514-4383-8303-8f4c626d889c'
assert d['sections'][WAND]['settings'].get('collection') == 'wandleuchten'
d['sections'][WAND]['disabled'] = True
open(P, 'w', encoding='utf-8').write(head + json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print('order:', [d['sections'][k]['type'] + ('(off)' if d['sections'][k].get('disabled') else '') for k in order])

C = ROOT + '/assets/custom-inner-demo.css'
css = open(C, encoding='utf-8').read()
MARK = '/* === Homingmbh homepage: product tabs (collection-tab) — 2026-12-31 === */'
if MARK not in css:
    S = f'.template-index [id$="__{SID}"]'
    rules = [MARK,
     f'{S} .tab-header.tab-desgin-3{{display:flex;justify-content:center;gap:6px;width:max-content;max-width:100%;margin:0 auto 28px;padding:6px;border-radius:999px;background:#fff;border:1px solid #e3e8f2;box-shadow:0 10px 30px -18px rgba(11,16,32,.35);overflow-x:auto}}',
     f'{S} .tab-desgin-3 .bls__collection-tab-item{{margin:0!important;padding:10px 20px!important;border-radius:999px;background:transparent;color:#4a5570;font-size:14px;font-weight:600;transition:background .25s,color .25s,box-shadow .25s}}',
     f'{S} .tab-desgin-3 .bls__collection-tab-item:hover{{background:#f1f4fa;color:#0b1020}}',
     f'{S} .tab-desgin-3 .bls__collection-tab-item.active{{background:#0b1020;color:#fff;box-shadow:0 0 0 3px rgba(255,181,71,.4)}}',
     f'{S} .bls__product-item{{border-radius:20px;transition:transform .3s,box-shadow .3s}}',
     f'{S} .bls__product-item:hover{{transform:translateY(-4px);box-shadow:0 24px 60px -24px rgba(255,160,60,.55),0 0 0 1px rgba(255,181,71,.35)}}',
     f'@media (max-width:767px){{{S} .tab-header.tab-desgin-3{{justify-content:flex-start;width:100%;margin-bottom:18px}}{S} .tab-desgin-3 .bls__collection-tab-item{{padding:9px 14px!important;font-size:13px;white-space:nowrap}}}}',
     f'@media (prefers-reduced-motion:reduce){{{S} .bls__product-item{{transition:none}}{S} .bls__product-item:hover{{transform:none}}}}']
    css = css.rstrip() + '\n\n' + '\n'.join(rules) + '\n'
    open(C, 'w', encoding='utf-8').write(css)
    print('css appended')

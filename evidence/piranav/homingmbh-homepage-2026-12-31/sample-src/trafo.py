# Step 7: Transformatoren banner (banner-with-text, text beside image) under the style grid
import json, re, sys
ROOT = sys.argv[1]
P = ROOT + '/templates/index.json'
raw = open(P, encoding='utf-8').read()
m = re.match(r'^(/\*.*?\*/\s*)', raw, re.S)
head = m.group(1) if m else ''
d = json.loads(raw[len(head):])
SID = 'banner_trafo_hm'
d['sections'][SID] = {
    'type': 'banner-with-text',
    'blocks': {
        'trafo_sub': {'type': 'subheading', 'settings': {'sub_title': 'LED-Transformatoren', 'subheading_fs': 13, 'subheading_fw': '600', 'subheading_tf': 'uppercase', 'subheading_mt': 0, 'subheading_mb': 12}},
        'trafo_head': {'type': 'heading', 'settings': {'title': 'Die Kraft hinter jedem Licht.', 'heading_fs': 44, 'heading_fw': '700', 'heading_tf': 'unset', 'heading_mt': 0, 'heading_mb': 14}},
        'trafo_text': {'type': 'text', 'settings': {'txt_content': '<p>LED-Netzteile und Trafos für Streifen, Spots und Module – von kompakt und slim bis wasserdicht nach IP67.</p>', 'txt_fs': 16, 'txt_fw': 'default', 'txt_tf': 'unset', 'txt_mt': 0, 'txt_mb': 20}},
        'trafo_chips': {'type': 'html', 'settings': {'content_html': '<nav class="hm-volts" aria-label="Transformatoren nach Typ"><a href="/collections/transformatoren-5v" title="5V Transformatoren">5V</a><a href="/collections/transformatoren-12v" title="12V Transformatoren">12V</a><a href="/collections/transformatoren-24v" title="24V Transformatoren">24V</a><a href="/collections/ip67-wasserdichte-transformatoren" title="IP67-wasserdichte Transformatoren">IP67</a><a href="/collections/transformatoren-slim" title="Slim-Transformatoren">Slim</a><a href="/collections/transformatoren" title="Alle Transformatoren (Konstantspannung)">Konstantspannung</a></nav>', 'html_mt': 0, 'html_mb': 26}},
        'trafo_btn': {'type': 'buttons', 'settings': {'btn_content': 'Transformatoren ansehen →', 'button_type': 'primary', 'button_link': 'shopify://collections/transformatoren', 'button_target': False, 'b_mt': 0, 'b_mb': 0}}},
    'block_order': ['trafo_sub', 'trafo_head', 'trafo_text', 'trafo_chips', 'trafo_btn'],
    'settings': {'container': 'container', 'color_scheme': d['sections']['collection_tab_hm']['settings']['color_scheme'],
                 'image_behavior': 'none', 'banner_type': 'image',
                 'image': 'shopify://shop_images/dc-5v-6a-led-transformator-ip20-fuer-led-lichtbaender.jpg',
                 'link': 'shopify://collections/transformatoren', 'open_link': '_self',
                 'bn_design': 'text_column', 'text_align': 'text-left', 'text_horizontal_position': 'left', 'text_position': 'center',
                 'content_width': 100, 'img_position': 'right', 'banner_width': 'col-md-4', 'column_gap': 40, 'hover_effect': 'none',
                 'padding_top': 20, 'padding_bottom': 40, 'reset_spacing': True}}
order = d['order']
if SID in order: order.remove(SID)
order.insert(order.index('collection_packery_WBVazc') + 1, SID)
open(P, 'w', encoding='utf-8').write(head + json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print('order:', [d['sections'][k]['type'] + ('(off)' if d['sections'][k].get('disabled') else '') for k in order])

C = ROOT + '/assets/custom-inner-demo.css'
css = open(C, encoding='utf-8').read()
MARK = '/* === Homingmbh homepage: Transformatoren banner (banner-with-text) — 2026-12-31 === */'
if MARK in css:
    i = css.index(MARK); j = css.find('\n\n', i)
    css = css[:i].rstrip() + ('\n\n' + css[j:].lstrip() if j != -1 else '')
S = f'.template-index [id$="__{SID}"]'
G = f'{S} .bls__banner-text--grid'
rules = [MARK,
 f'{G}{{position:relative;overflow:hidden;margin:0;border-radius:28px;padding:48px 56px;background:linear-gradient(120deg,#08122e,#0b57d0 120%);color:#fff;--bs-gutter-x:40px}}',
 f'{G}::before{{content:"";position:absolute;inset:-40%;background:conic-gradient(from 180deg,transparent,rgba(255,181,71,.22),transparent 30%);animation:hmSpin 18s linear infinite;pointer-events:none}}',
 '@keyframes hmSpin{to{transform:rotate(360deg)}}',
 f'{G}>*{{position:relative;top:auto!important;z-index:1;margin-bottom:0!important}}',
 f'{G}{{flex-wrap:nowrap}}',
 f'{G} .bls__banner-text--media .bls__responsive-image::before{{display:none!important}}',
 f'{G} .bls-loading-image{{background:none!important}}',
 f'{G} .bls-loading-image::after{{display:none!important}}',
 f'{G} .bls-loading-image img{{content:normal!important}}',
 f'{G} .bls__banner-text--media{{display:flex;justify-content:center}}',
 f'{G} .bls__banner-text--media a{{display:block;width:300px;max-width:100%;aspect-ratio:1;border-radius:24px;background:#fff;padding:18px;overflow:hidden;box-shadow:0 0 0 8px rgba(255,255,255,.06),0 30px 60px -20px rgba(0,0,0,.6)}}',
 f'{G} .bls__banner-text--media .desktop,{G} .bls__banner-text--media .bls__responsive-image{{height:100%;padding-top:0!important}}',
 f'{G} .bls__banner-text--media img{{position:static!important;width:100%;height:100%;object-fit:contain}}',
 f'{G} [class*="bg-text"],{G} .bls__banner-text--content-inner{{background:transparent!important;padding:0!important}}',
 f'{G} .bls__banner-text--subheading{{color:#ffb547!important;letter-spacing:.14em;display:inline-flex;align-items:center;gap:8px}}',
 f'{G} .bls__banner-text--subheading::before{{content:"";width:22px;height:2px;background:linear-gradient(90deg,#ffb547,#3b82f6)}}',
 f'{G} .bls__banner-text--heading{{color:#fff!important;line-height:1.08;letter-spacing:-.02em}}',
 f'{G} .bls__banner-text--des,{G} .bls__banner-text--des p{{color:#c9d6f5!important;max-width:520px}}',
 f'{G} .hm-volts{{display:flex;flex-wrap:wrap;gap:10px}}',
 f'{G} .hm-volts a{{display:inline-block;padding:9px 15px;border-radius:12px;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.06);color:#fff!important;font-weight:600;font-size:15px;text-decoration:none;transition:background .25s,border-color .25s,color .25s,transform .25s}}',
 f'{G} .hm-volts a:hover,{G} .hm-volts a:focus-visible{{background:rgba(255,181,71,.16);border-color:#ffb547;color:#ffd59a!important;transform:translateY(-2px)}}',
 f'{G} .bls__banner-text--button{{background:linear-gradient(135deg,#ffb547,#ff8a3d)!important;color:#1a1203!important;border:0!important;border-radius:999px!important;padding:14px 24px!important;font-weight:600;box-shadow:0 10px 30px -10px rgba(255,150,50,.8);transition:transform .25s,box-shadow .25s}}',
 f'{G} .bls__banner-text--button:hover{{transform:translateY(-2px);box-shadow:0 16px 40px -10px rgba(255,150,50,.9)}}',
 f'@media (max-width:767px){{{G}{{padding:32px 22px;flex-direction:column-reverse}}{G}>*{{width:100%;max-width:100%;flex:0 0 100%}}{G} .bls__banner-text--media{{margin-top:24px}}{G} .bls__banner-text--media a{{width:200px}}{G} .bls__banner-text--heading{{font-size:30px!important}}}}',
 f'@media (prefers-reduced-motion:reduce){{{G}::before{{animation:none}}{G} .bls__banner-text--button{{transition:none}}}}']
css = css.rstrip() + '\n\n' + '\n'.join(rules) + '\n'
open(C, 'w', encoding='utf-8').write(css)
print('css ok')

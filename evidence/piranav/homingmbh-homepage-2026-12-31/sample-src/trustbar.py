# Step 3: enable icon-box as trust bar under hero (templates/index.json) + CSS block (custom-inner-demo.css)
import json, re, sys
ROOT = sys.argv[1]
P = ROOT + '/templates/index.json'
raw = open(P, encoding='utf-8').read()
m = re.match(r'^(/\*.*?\*/\s*)', raw, re.S)
head = m.group(1) if m else ''
d = json.loads(raw[len(head):])
SID = 'a33b07e7-4bfe-49be-b75c-f5ca36b7975d'
s = d['sections'][SID]
b = s['blocks']; bo = s['block_order']
ship, pay, ret, contact = bo
b[ship]['settings'] = {'heading': 'Versand in 1 Werktag', 'description': '<p>direkt aus Trossingen</p>'}
b[contact]['settings'] = {'heading': 'Gratis-Versand ab 30 €', 'description': '<p>innerhalb Deutschlands</p>'}
b[pay]['settings'] = {'heading': 'Sichere Zahlung', 'description': '<p>PayPal, Klarna, Kreditkarte</p>'}
b[ret]['settings'] = {'heading': '30 Tage Rückgabe', 'description': '<p>plus 14 Tage Widerrufsrecht</p>'}
s['block_order'] = [ship, contact, pay, ret]
s['disabled'] = False
s['settings'].update({'container': 'container', 'custom_column': 4, 'column_gap': 15,
                      'icon_width': 42, 'icon_spacing': 14, 'ib_h_font_size': 15, 'ib_h_font_weight': '600',
                      'ib_spacing': 2, 'ib_desc_font_size': 13, 'img_position': 'position-left',
                      'content_text_alignment': 'text-left', 'padding_top': 24, 'padding_bottom': 8})
order = d['order']
order.remove(SID)
slide = next(k for k in order if d['sections'][k]['type'] == 'slideshow')
order.insert(order.index(slide) + 1, SID)
open(P, 'w', encoding='utf-8').write(head + json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print('order:', [d['sections'][k]['type'] + ('(off)' if d['sections'][k].get('disabled') else '') for k in order])

C = ROOT + '/assets/custom-inner-demo.css'
css = open(C, encoding='utf-8').read()
MARK = '/* === Homingmbh homepage: trust bar (icon-box) — 2026-12-31 === */'
if MARK not in css:
    ic = {
        1: "<path d='M3 7h11v9H3zM14 10h4l3 3v3h-7z'/><circle cx='7' cy='17.5' r='1.8'/><circle cx='17' cy='17.5' r='1.8'/>",
        2: "<path d='M4 11h16v9H4zM3 7h18v4H3zM12 7v13M12 7S10.5 3 8 3a2 2 0 0 0 0 4h4zm0 0s1.5-4 4-4a2 2 0 0 1 0 4h-4z'/>",
        3: "<rect x='5' y='10' width='14' height='10' rx='2'/><path d='M8 10V7a4 4 0 0 1 8 0v3'/>",
        4: "<path d='M4 9h11a5 5 0 0 1 0 10H8'/><path d='M8 5 4 9l4 4'/>"}
    def uri(p):
        svg = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'>{p}</svg>"
        return 'url("data:image/svg+xml;utf8,' + svg.replace('<', '%3C').replace('>', '%3E').replace('#', '%23') + '")'
    S = f'.template-index [id$="__{SID}"]'
    rules = [MARK,
     f'{S} .bls__section_shipping-inner{{align-items:center;height:100%;padding:16px 18px;border-radius:18px;background:rgba(255,255,255,.85);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border:1px solid #e3e8f2;box-shadow:0 10px 30px -18px rgba(11,16,32,.35);transition:transform .3s,box-shadow .3s}}',
     f'{S} .bls__section_shipping-inner:hover{{transform:translateY(-3px);box-shadow:0 20px 50px -22px rgba(255,160,60,.55),0 0 0 1px rgba(255,181,71,.35)}}',
     f'{S} .row>div{{margin-bottom:16px}}',
     f'{S} .bls__section_shipping-image{{position:relative;flex:0 0 42px;width:42px;height:42px;border-radius:12px;background:linear-gradient(135deg,#e8f0ff,#fff4e0);overflow:hidden}}',
     f'{S} .bls__section_shipping-image>*{{display:none!important}}',
     f'{S} .bls__section_shipping-image::after{{content:"";position:absolute;inset:9px;background:#0b57d0;-webkit-mask:var(--hm-ic) center/contain no-repeat;mask:var(--hm-ic) center/contain no-repeat}}',
     f'{S} .bls__section_shipping-content h3{{margin:0;line-height:1.3}}',
     f'{S} .ib-description p{{margin:0;color:#4a5570}}']
    for i, p in ic.items():
        rules.append(f'{S} .row>div:nth-child({i}) .bls__section_shipping-image{{--hm-ic:{uri(p)}}}')
    rules.append(f'@media (max-width:767px){{{S} .row>div{{flex:0 0 50%;max-width:50%;margin-bottom:10px}}{S} .row{{--bs-gutter-x:10px!important}}{S} .bls__section_shipping-inner{{flex-direction:column;align-items:flex-start;padding:14px;gap:10px}}{S} .bls__section_shipping-image{{margin:0!important}}}}')
    css = css.rstrip() + '\n\n' + '\n'.join(rules) + '\n'
    open(C, 'w', encoding='utf-8').write(css)
    print('css appended')

# Step 9: SEO text (custom-text) at the end of the homepage, after the Lampenschirme carousel
import json, re, sys
ROOT = sys.argv[1]
P = ROOT + '/templates/index.json'
raw = open(P, encoding='utf-8').read()
m = re.match(r'^(/\*.*?\*/\s*)', raw, re.S)
head = m.group(1) if m else ''
d = json.loads(raw[len(head):])
SID = 'seo_text_hm'
L = lambda h, t: f'<a href="/collections/{h}" title="{t}">{t}</a>'
desc = ('<p>Homin GmbH aus Trossingen ist Ihr Online-Shop für Lampen und Leuchten im Vintage-, Industrie- und modernen Stil. '
        f'Bei uns finden Sie {L("pendelleuchten", "Pendelleuchten")}, {L("deckenleuchten", "Deckenleuchten")}, {L("wandleuchten", "Wandleuchten")}, '
        f'{L("spinnenlampen", "Spinnenlampen")} und {L("kronleuchter", "Kronleuchter")} – viele mit klassischer E27-Fassung für Edison- und LED-Leuchtmittel.</p>'
        f'<p>Passend dazu bieten wir {L("lampenschirme", "Lampenschirme")} aus Metall, Stoff und Drahtgeflecht, {L("lampenzubehoer", "Lampenzubehör")} wie Fassungen und '
        f'{L("textilkabel-und-kabelzubehoer", "Textilkabel")}, {L("leuchtmittel", "Leuchtmittel")} sowie {L("transformatoren", "LED-Transformatoren")} in 5V, 12V und 24V – auch wasserdicht nach IP67.</p>'
        '<p>Artikel auf Lager versenden wir in der Regel innerhalb von 1 Werktag aus Trossingen. Innerhalb Deutschlands ist der Standardversand ab 30 € kostenlos, '
        'und Sie haben 30 Tage Rückgabe zusätzlich zum 14-tägigen Widerrufsrecht.</p>')
d['sections'][SID] = {
    'type': 'custom-text',
    'blocks': {
        'seo_heading': {'type': 'heading', 'settings': {'heading': 'Lampen & Leuchten von Homin GmbH – Vintage, Industrie & Design', 'heading_fs': 30, 'heading_fw': '700', 'heading_tf': 'unset', 'heading_mt': 0, 'heading_mb': 0}},
        'seo_desc': {'type': 'desc', 'settings': {'desc': desc, 'desc_fs': 15, 'desc_fw': 'default', 'content_width': 100, 'desc_tf': 'unset', 'desc_mt': 0, 'desc_mb': 0}}},
    'block_order': ['seo_heading', 'seo_desc'],
    'settings': {'container': 'container', 'text_align': 'text-left',
                 'color_scheme': d['sections']['collection_tab_hm']['settings']['color_scheme'],
                 'custom_class': 'hm-seo', 'padding_top': 20, 'padding_bottom': 50, 'reset_spacing': True}}
order = d['order']
if SID in order: order.remove(SID)
order.insert(order.index('c1fdb0ad-db54-433c-b92b-3c7ffe1b276b') + 1, SID)
open(P, 'w', encoding='utf-8').write(head + json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print('order:', [d['sections'][k]['type'] + ('(off)' if d['sections'][k].get('disabled') else '') for k in order])

C = ROOT + '/assets/custom-inner-demo.css'
css = open(C, encoding='utf-8').read()
MARK = '/* === Homingmbh homepage: SEO text (custom-text) — 2026-12-31 === */'
if MARK in css:
    i = css.index(MARK); j = css.find('\n\n', i)
    css = css[:i].rstrip() + ('\n\n' + css[j:].lstrip() if j != -1 else '')
S = f'.template-index [id$="__{SID}"] .hm-seo'
rules = [MARK,
 f'{S}{{display:grid;grid-template-columns:1fr 1.4fr;gap:40px;align-items:start;margin:0;padding:40px;border-radius:28px;background:#fff;border:1px solid #e3e8f2;text-align:left}}',
 f'{S} .bls__section-heading{{margin:0!important;line-height:1.2;letter-spacing:-.02em}}',
 f'{S} .bls__section-des{{max-width:none!important;margin:0!important}}',
 f'{S} .bls__section-des p{{color:#4a5570;line-height:1.65;margin:0 0 12px}}',
 f'{S} .bls__section-des p:last-child{{margin-bottom:0}}',
 f'{S} .bls__section-des a{{color:#0b57d0;font-weight:600;text-decoration:none;border-bottom:1px solid rgba(11,87,208,.25);transition:border-color .2s,color .2s}}',
 f'{S} .bls__section-des a:hover,{S} .bls__section-des a:focus-visible{{color:#083f99;border-bottom-color:#ffb547}}',
 f'@media (max-width:767px){{{S}{{grid-template-columns:1fr;gap:14px;padding:24px;border-radius:22px}}{S} .bls__section-heading{{font-size:24px!important}}}}']
css = css.rstrip() + '\n\n' + '\n'.join(rules) + '\n'
open(C, 'w', encoding='utf-8').write(css)
print('css ok')

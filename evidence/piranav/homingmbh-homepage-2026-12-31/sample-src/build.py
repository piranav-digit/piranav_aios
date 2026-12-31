# Builds docs/homingmbh/homepage-futuristic-sample-2026-12-31.html from real storefront data (data.json)
# usage: python -I build.py <data.json> <out.html>
import json, sys, html
d = json.load(open(sys.argv[1], encoding='utf-8')); OUT = sys.argv[2]
C = d['counts']
e = lambda s: html.escape(s or '', quote=True)
def eur(x): return f"{x:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.') + ' €'
def img(u, w): return (u + ('&' if '?' in u else '?') + f'width={w}') if u else ''
COLL = 'https://cdn.shopify.com/s/files/1/1084/0896/3409/collections/'
TILES = [('Wandleuchten', 'wandleuchten', COLL + 'industrielle-e27-wandleuchte-vintage-wandlampe-innen.jpg'),
         ('Pendelleuchten', 'pendelleuchten', COLL + 'industrielle-pendelleuchte-retro-kronleuchter-deckenleuchte.jpg'),
         ('Deckenleuchten', 'deckenleuchten', COLL + 'deckenleuchte-bauhausstil-bar-lampe-decke.jpg'),
         ('Spinnenlampen', 'spinnenlampen', COLL + 'gruene-affenschaukel-pendelleuchte-dezentrale-haengelampe-o-22cm-e27.webp'),
         ('Kronleuchter', 'kronleuchter', COLL + 'moderner-kronleuchter-6-flammig-e14-mit-kristalltropfen.webp')]
d['decke'] = [p for p in d['decke'] if 'panel' not in p['t'].lower()][:8]


def card(p):
    price = ('ab ' if p['multi'] else '') + eur(p['price'])
    cmp = f'<s>{eur(p["cmp"])}</s>' if p.get('cmp') else ''
    alt = f'<img class="alt" src="{img(p["img2"], 600)}" alt="" loading="lazy">' if p['img2'] else ''
    return (f'<a class="pcard" href="https://homingmbh.de/products/{e(p["h"])}" target="_blank" rel="noopener">'
            f'<div class="pimg"><img src="{img(p["img"], 600)}" alt="{e(p["t"])}" loading="lazy">{alt}<span class="stock">Auf Lager</span></div>'
            f'<div class="pbody"><span class="brand">HOMIN</span><h3>{e(p["t"])}</h3><div class="price"><b>{price}</b>{cmp}</div></div>'
            f'<span class="padd" aria-hidden="true">+</span></a>')


def label(name, note=''):
    return f'<span class="ulabel">Umino: {name}{(" · " + note) if note else ""}</span>'


tabs = [('pendel', 'Pendelleuchten'), ('decke', 'Deckenleuchten'), ('wand', 'Wandleuchten'), ('krone', 'Kronleuchter')]
tab_btns = ''.join(f'<button role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="tp-{k}" id="tb-{k}" data-tab="{k}">{n}</button>' for i, (k, n) in enumerate(tabs))
tab_panels = ''.join(f'<div class="tpanel grid4" role="tabpanel" id="tp-{k}" aria-labelledby="tb-{k}" {"" if i == 0 else "hidden"}>{"".join(card(p) for p in d[k][:max(4, len(d[k][:8]) // 4 * 4)])}</div>' for i, (k, n) in enumerate(tabs))
tiles = ''.join(f'<a class="tile" href="https://homingmbh.de/collections/{h}" target="_blank" rel="noopener">'
                f'<div class="timg"><img src="{img(u, 700)}" alt="{t}" loading="lazy"></div>'
                f'<div class="tmeta"><h3>{t}</h3><span>{C[h]} Produkte</span></div><span class="tarrow" aria-hidden="true">→</span></a>'
                for (t, h, u) in TILES)


BENTO_IMG = {"hanf": "https://cdn.shopify.com/s/files/1/1084/0896/3409/files/hanfseil-kaefig-pendelleuchte-o30cm-dezentrale-industrie-esstischlampe-e27.jpg?v=1798648725", "zug": "https://cdn.shopify.com/s/files/1/1084/0896/3409/files/hoehenverstellbare-pendelleuchte-vintage-seilzug-haengelampe-o32cm-e27-rot.jpg?v=1798633283", "steam": "https://cdn.shopify.com/s/files/1/1084/0896/3409/files/vintage-wasserrohr-wandlampe-steampunk-industrial-3.jpg?v=1791268607", "schirm": "https://cdn.shopify.com/s/files/1/1084/0896/3409/files/lampenschirm-e27-ersatz-deckenlampe-13cm-metall-pendelleuchte-esszimmer-kueche-2.jpg?v=1793788658"}
def bimg(k, i=0):
    if k in BENTO_IMG: return img(BENTO_IMG[k], 900)
    L = d.get(k) or []
    return img(L[min(i, len(L) - 1)]['img'], 900) if L else ''


def bento(cls, handle, key, idx, title, count, sub=''):
    p = f'<p>{sub}</p>' if sub else ''
    return (f'<a class="bento {cls}" href="https://homingmbh.de/collections/{handle}" target="_blank" rel="noopener">'
            f'<img src="{bimg(key, idx)}" alt="{title}" loading="lazy"><div class="bcap"><small>{count} Produkte</small><h3>{title}</h3>{p}</div></a>')


bentos = (bento('b-lg', 'spinnenlampen', 'spinne', 1, 'Spinnenlampen', C['spinnenlampen'], 'Mehrarmig, dezentral, einzigartig.')
          + bento('', 'hanfseil-pendelleuchten', 'hanf', 0, 'Hanfseil', C['hanfseil-pendelleuchten'])
          + bento('', 'flaschenzug-pendelleuchten', 'zug', 1, 'Flaschenzug', C['flaschenzug-pendelleuchten'])
          + bento('', 'rohr-und-steampunk-leuchten', 'steam', 0, 'Steampunk', C['rohr-und-steampunk-leuchten'])
          + bento('', 'lampenschirme', 'schirm', 2, 'Lampenschirme', C['lampenschirme']))
carousel = ''.join(card(p) for p in d['schirm'][:10])
hero_img = img(d['krone'][0]['img'], 1000)
trafo_img = img(d['trafo'][0]['img'], 700)
ICON = {
    'truck': '<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7z"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    'gift': '<path d="M4 11h16v9H4zM3 7h18v4H3zM12 7v13M12 7s-1.5-4-4-4a2 2 0 0 0 0 4h4zm0 0s1.5-4 4-4a2 2 0 0 1 0 4h-4z"/>',
    'lock': '<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    'return': '<path d="M4 9h11a5 5 0 0 1 0 10H8"/><path d="M8 5 4 9l4 4"/>'}
def ic(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg>'


marquee = ''.join(f'<span>{w}</span>' for w in ['Vintage', 'Industrial', 'Edison E27', 'Hanfseil', 'Kristall', 'Drahtkäfig', 'Flaschenzug', 'Schwanenhals', 'IP67'] * 2)
leuchten_n = C['pendelleuchten'] + C['deckenleuchten'] + C['wandleuchten']

CSS = open(__file__.replace('build.py', 'style.css'), encoding='utf-8').read()
PLAN = open(__file__.replace('build.py', 'plan.html'), encoding='utf-8').read()

page = f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Homin GmbH · Homepage-Entwurf „Futuristic Light“ (Muster)</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body>
<div class="toolbar"><button type="button" id="lbl">Abschnitts-Labels aus</button><a href="#plan" class="tbtn">Umsetzungsplan</a></div>

<div class="ann">🚚 Kostenloser Versand in DE ab 30 € · Versand aus Trossingen in 1 Werktag · Fragen? Schreiben Sie uns im Chat!</div>
<header class="top"><div class="wrap">
 <div class="hrow"><a class="logo" href="#">Homin <b>✦</b> GmbH</a>
  <form class="search" role="search" onsubmit="return false"><input aria-label="Suche" placeholder="Ich suche nach …"><button>Suchen</button></form>
  <div class="hicons"><span>Konto</span><span>Wunschliste</span><span>Warenkorb · 0,00 €</span></div></div>
 <nav class="mainnav" aria-label="Hauptmenü"><a href="#">Leuchten</a><a href="#">Transformatoren</a><a href="#">Lampenschirme</a><a href="#">Lampenzubehör</a><a href="#">Leuchtmittel</a><a href="#">Steampunk</a></nav>
</div></header>

<section class="hero" aria-label="Willkommen">{label('slideshow', '1 Slide, Text-Overlay, Custom CSS')}
 <div class="hcopy"><span class="eyebrow">Homin GmbH · Trossingen</span>
  <h1>Licht, das Räume <em>verwandelt.</em></h1>
  <p>Vintage-, Industrie- und Designleuchten mit E27-Fassung – sorgfältig ausgewählt und direkt aus Deutschland versendet.</p>
  <div class="cta"><a class="btn pri" href="https://homingmbh.de/collections/leuchten" target="_blank" rel="noopener">Leuchten entdecken →</a><a class="btn ghost" href="https://homingmbh.de/collections/transformatoren" target="_blank" rel="noopener">Transformatoren</a></div>
  <div class="chips"><span class="chip"><b>{leuchten_n}+</b>Leuchten</span><span class="chip"><b>1</b>Werktag Versand</span><span class="chip"><b>30 €</b>Gratis-Versand ab</span></div>
 </div>
 <div class="hvis"><div class="orb"></div><div class="ring"></div><img src="{hero_img}" alt="Moderner Kristall-Kronleuchter"><div class="float"><b>Neu: Kronleuchter</b>Kristall &amp; Chrom</div></div>
</section>

<div class="marquee" aria-hidden="true">{label('scrolling-text')}<div class="mtrack">{marquee}</div></div>

<section class="sec" aria-label="Vorteile"><div class="wrap rel">{label('icon-box', '4 Spalten, bereits vorhanden')}
 <div class="trust">
  <div class="titem">{ic('truck')}<div><b>Versand in 1 Werktag</b><span>direkt aus Trossingen</span></div></div>
  <div class="titem">{ic('gift')}<div><b>Gratis ab 30 €</b><span>innerhalb Deutschlands</span></div></div>
  <div class="titem">{ic('lock')}<div><b>Sichere Zahlung</b><span>PayPal, Klarna, Karte</span></div></div>
  <div class="titem">{ic('return')}<div><b>Einfache Rückgabe <span class="todo">Frist klären</span></b><span>30 Tage oder 14 Tage?</span></div></div>
 </div></div></section>

<section class="sec tight" aria-labelledby="h-kat"><div class="wrap rel">{label('collection-list', '5 Kacheln, Mobil: Wischreihe')}
 <div class="shead"><div><span class="eyebrow">Kategorien</span><h2 id="h-kat">Welches Licht suchen Sie?</h2></div><a class="more" href="https://homingmbh.de/collections/leuchten" target="_blank" rel="noopener">Alle Leuchten →</a></div>
 <div class="tiles">{tiles}</div></div></section>

<section class="sec" aria-labelledby="h-tabs"><div class="wrap rel">{label('collection-tab', '4 Tabs, nur Artikel auf Lager')}
 <div class="shead"><div><span class="eyebrow">Bestseller</span><h2 id="h-tabs">Finden Sie Ihr Licht</h2></div><div class="tabs" role="tablist" aria-label="Kategorie wählen">{tab_btns}</div></div>
 {tab_panels}</div></section>

<section class="sec" aria-labelledby="h-stil"><div class="wrap rel">{label('collection-packery', 'Bento-Raster')}
 <div class="shead"><div><span class="eyebrow">Nach Stil</span><h2 id="h-stil">Entdecken Sie Ihren Stil</h2></div></div>
 <div class="bentos">{bentos}</div></div></section>

<section class="sec" aria-labelledby="h-power"><div class="wrap rel">{label('banner-with-text', 'Custom CSS')}
 <div class="power"><div><span class="eyebrow amber">Transformatoren · {C['transformatoren']} Produkte</span><h2 id="h-power">Die Kraft hinter jedem Licht.</h2>
  <p>LED-Netzteile und Treiber für Streifen, Spots und Module – von kompakt bis wasserdicht.</p>
  <div class="volts"><span>5V</span><span>12V</span><span>24V</span><span>IP67</span><span>Slim</span><span>Konstantstrom</span></div>
  <a class="btn pri" href="https://homingmbh.de/collections/transformatoren" target="_blank" rel="noopener">Transformatoren ansehen →</a></div>
  <div class="pv"><img src="{trafo_img}" alt="LED Transformator" loading="lazy"></div></div></div></section>

<section class="sec" aria-labelledby="h-schirme"><div class="wrap rel">{label('products-carousel', 'Quelle: lampenschirme-metall (auf Lager)')}
 <div class="shead"><div><span class="eyebrow">Lampenschirme</span><h2 id="h-schirme">Beliebte Lampenschirme</h2></div><div class="arrows"><button type="button" aria-label="Zurück" data-car="-1">←</button><button type="button" aria-label="Weiter" data-car="1">→</button></div></div>
 <div class="car" id="car">{carousel}</div></div></section>

<section class="sec" aria-labelledby="h-seo"><div class="wrap rel">{label('custom-text', 'SEO-Text')}
 <div class="seo"><h2 id="h-seo">Leuchten von Homin GmbH – Vintage, Industrie &amp; Design</h2><div>
  <p>Homin GmbH aus Trossingen bietet Pendelleuchten, Deckenleuchten, Wandleuchten, Spinnenlampen und Kronleuchter im Vintage- und Industrie-Stil – passend dazu Lampenschirme, Fassungen, Textilkabel und LED-Transformatoren.</p>
  <p>Alle Artikel auf Lager versenden wir innerhalb eines Werktags; innerhalb Deutschlands ab 30 € kostenlos.</p></div></div></div></section>

<section class="sec notop"><div class="wrap rel">{label('newsletter', 'Footer, bestehend')}
 <div class="news"><div><h2>Neuheiten zuerst erfahren</h2><p>Neue Leuchten und Angebote per E-Mail. Abmeldung jederzeit möglich.</p></div>
 <form onsubmit="return false"><input type="email" aria-label="E-Mail-Adresse" placeholder="Ihre E-Mail-Adresse"><button class="btn pri" type="submit">Abonnieren</button></form></div></div></section>
{PLAN}
<footer><div class="wrap">© 2026 Homin GmbH · Kronenstraße 2 · 78647 Trossingen · Entwurf „Futuristic Light“</div></footer>
<script>
document.querySelectorAll('[role=tab]').forEach(b=>b.addEventListener('click',()=>{{document.querySelectorAll('[role=tab]').forEach(x=>x.setAttribute('aria-selected',x===b));document.querySelectorAll('.tpanel').forEach(p=>p.hidden=p.id!=='tp-'+b.dataset.tab)}}));
document.querySelectorAll('[data-car]').forEach(b=>b.addEventListener('click',()=>{{const c=document.getElementById('car');c.scrollBy({{left:c.clientWidth*0.8*b.dataset.car,behavior:'smooth'}})}}));
const L=document.getElementById('lbl');L.addEventListener('click',()=>{{document.body.classList.toggle('nolabels');L.textContent=document.body.classList.contains('nolabels')?'Abschnitts-Labels an':'Abschnitts-Labels aus'}});
</script></body></html>'''
open(OUT, 'w', encoding='utf-8').write(page)
print('written', len(page))

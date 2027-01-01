# LED Sone FR — homepage category sections + alternating section backgrounds — 2027-01-01

Piranav: "ok and all section bg color please consider some of white and some of lite grey check also".

## Before (measured live 1366)
Backgrounds top→bottom: Catégories populaires W · Tendances W · category grid W · Produits les mieux notés #f1f3f7 · bento #f5f5f5 · testimonials W · banner-with-text W · icon-box W · blog W. This put two different greys next to each other, then white for the rest.
Category grid: edge to edge at 1366 / 390 (theme rule `main#MainContent .page-width{padding:0!important}`), 804px tall, 8px radius, labels typed like handles ("Lampes-suspendues", "Eclairage-de-table", "Transformateur-led").
Catégories populaires: plain circles, thin names.
Screenshots: `evidence/piranav/ledsone-fr-categories-2027-01-01/before-*.png`.

## Change (`assets/custom-inner-demo.css`, new block "section backgrounds alternate white / light grey + category sections UI/UX")
- One grey `#f4f6f9`, set on the section wrappers: Tendances G · category grid W · top-rated G · bento W · testimonials G · banner W · icon-box G · blog W (Catégories populaires W). Inner backgrounds cleared. Bands get 44px top/bottom padding (30px on phones); the blog gets 44px top padding.
- Catégories populaires: white 5px ring + hairline + soft shadow on circles; on hover the circle lifts 4px and the photo zooms 1.06; names 600 weight.
- Category grid: same width as the other sections (30px gutters; 248–1658 at 1920), rows 250px (height 804 → 512), 12px gap, 16px radius, bottom gradient, white frosted pill label with →. On hover the pill turns black and the photo zooms. Phones: 15px gutters, 220/160px tiles, labels on one line.
Commit 04b6e60, pushed `--only` (success). Fresh pull first, no live changes.

## Verified live
| Check | 1366 | 390 | 1920 |
|---|---|---|---|
| Backgrounds W,G,W,G,W,G,W,G,W | PASS | PASS | PASS |
| Category grid edges | 30–1321 | 15–375 | 248–1658 |
| Grid height | 512 | 560 | 512 |
| Horizontal scroll | none | none | none |
| Collection page unaffected (body white, cards 14px) | PASS | | |
Screenshots: `test-*.png`, `live-top-1366.png`, `live-390.png`.

## Suggested (not done — content, needs yes)
Category grid labels are typed with hyphens: "Applique-murale", "Lampes-suspendues", "Eclairage-de-table", "Transformateur-led" → "Applique murale", "Lampes suspendues", "Éclairage de table", "Transformateurs LED" (4 block titles in `templates/index.json`).

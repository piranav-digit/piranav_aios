# LED Sone FR homepage — one content width for all sections (2027-01-01)

Piranav asked to check the collection list vs product deal width.

## Finding
Collection list and deal carousel matched each other (1260) but were narrower than the hero banner, category grid and "Produits les mieux notés" (1410 at 1920 / 1291 at 1366). Umino `container` = 1320 max (1260 content); `container-fluid` = 1410 content (`container-fluil-max-width`). Edges jumped 75px per side at 1920, 16px at 1366. Phones already equal (15–375). Bento already aligned (cards at 248; first measure used images inside card padding).
Before: `ledsone-fr-width-2027-01-01/before-1920.png`, `before-1366.png`, `stack-before-1920.png`; preview `stack-after-1920.png`.

## Fix — f36aaa2
`assets/custom-inner-demo.css`: `.template-index main#MainContent>.shopify-section .container.section-full{max-width:1470px!important}`

## Live check (no injected CSS)
| Width | All 10 sections left–right |
|---|---|
| 1920 | 248–1658 (banner, collections, deal, category grid, top-rated, bento, testimonials, banner+text, icons, blog) |
| 1366 | 30–1321 |
| 390 | 15–375 (unchanged) |
Deal photos load in view (`live-deal-inview-1920.png`); grey tiles in tall screenshots = lazy-load artifact, also present before.

# LED Sone FR — predictive search dropdown fixes + design (2027-01-01)

Store `jedsz8-km.myshopify.com` · live theme #129671528523 (Umino 2.4.0)

## Glass product cards sample — declined
Samples A (glass on grey) and B (glass + warm glow) shot in test browser only: `evidence/piranav/ledsone-fr-glass-cards-sample-2027-01-01/`. Piranav: "keep it current". No change.

## Audit (before) — `ledsone-fr-search-2027-01-01/desk-*.png`, `mob-*.png`
- "suspension" / "lampe" / "applique" / "ampoule" → 2 products; "transformateur" → 3. Shopify `/search/suggest.json` returns 10+ for each.
- Cause 1: `assets/theme.min.js` requests `resources[type]=query,product,collection&resources[limit]=6`; Shopify default `limit_scope=all` = 6 total across types → 2 queries + 2 collections + 2 products. With `limit_scope=each` → 6 products (tested via curl -g).
- Cause 2: `sections/search-predictive-grid.liquid` shows "Plus de résultats" only when `results_count > 8`; in predictive mode results_count = products.size ≤ 6 → button never shown.
- Design: full-width square white panel, yellow `<mark>` highlight, big centred heading, plain cards, phone box max 483px.

## Preview (nothing published) — `preview/`
Test browser patched `window.fetch` (added limit_scope, capped queries to 3, appended button) + injected CSS.

## Fix — 167d93c
- `assets/theme.min.js`: `resources[limit]=6&resources[limit_scope]=each&section_id`
- `sections/search-predictive-grid.liquid`: queries loop `limit: 3`; viewAll `results_count > 0`
- `assets/custom-inner-demo.css`: block "predictive search dropdown" (glass card, pills, no yellow, 6-col desktop / 3 tablet / 2 phone site cards, phone max-height calc(100dvh - 130px)).

## Live check (no patch, no injected CSS) — `live/`
| Query | Products | Suggestions | Plus de résultats |
|---|---|---|---|
| suspension 1366 | 6 | 3 | yes |
| applique 1366 | 6 | 3 | yes |
| ampoule 1366 | 6 | 3 | yes |
| transformateur 1366 | 6 | 0 | yes |
| suspension 390 | 6 | 3 | yes |
- Button target `/search?type=product…&q=suspension` → HTTP 200, products listed.
- Buy flow plafonnier 390: 2x Rouge / Oui = 43.38 EUR, cart cleared.

## Not changed (content, Piranav's decision)
Empty-state "Produits populaires" shows conduit fittings — could point to best-selling lamps (theme setting).

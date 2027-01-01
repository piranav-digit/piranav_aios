# LED Sone FR — product page design (Step 1, design only) — 2027-01-01

Piranav: "ok now let's move to product page" → asked "it will impact customer buy process..?" → answered no (style only, product pages only, express-pay area kept, buy flow tested) → "ok".
Test product: /products/plafonnier-semi-encastre-style-ancien (~1653).

## Before (screenshots `ledsone-fr-pdp-2027-01-01/before-*.png`)
Navy variant buttons vs bright-blue cart button; navy bar "Plus de moyens de paiement"; "Meilleures Offres" box with cyan square border running under chat bubble; heavy green discount box; description 1,300px lines; spec table half width (theme `display:block`); FAQ plain ▶ boxes; oversized compare heading.

## Change — `assets/custom-inner-demo.css`, block "LEDSone FR product page: design only …", all rules scoped `.template-product`
- Gallery main photo: 14px white card; thumbnails rounded, active = dark border.
- Title 28px (22px phones); price padding tightened.
- Variant pills white, selected black (replaces navy).
- Discount banner `.pl-banner-slide` (app snippet `pk-discount-banner`): light green card, 12px radius. Restyled only.
- Offers widget `.promo-trigger/.promo-panel`: white 12px card, black COPY pills. Restyled only.
- `.shopify-payment-button__more-options`: plain grey underlined link. Express checkout area (`shopify-accelerated-checkout`, 74px) NOT touched.
- Delivery/returns: light info card.
- Tabs: grey pills, active black.
- Description max-width 980px centred, 15px / 1.75.
- Spec table: `display:table`, full width, rounded card, grey label column.
- FAQ: white card accordions with +/− circle.
- Compare heading 28px (22px phones).
Commit 60dae30 (includes prompt step 9), pushed `--only assets/custom-inner-demo.css` after fresh pull.

## Buy-flow test on live (real mouse clicks, no injected CSS) — 1366 and 390
| Step | Result |
|---|---|
| Colour Rouge | selected, URL variant 41287671906379 |
| Bulb Oui | price €18,19 → €21,69 |
| Quantity + | 2 |
| Express payment area | present (74px, block); PayPal button visible on phone |
| Ajouter au panier | cart 0 → 2: "2x Rouge / Oui = 43.38 EUR"; cart drawer opened (`buytest-390.png`) |
| Test cart emptied | 0 |
| Sticky add-to-cart (390) | `.bls__sticky-addcart` display block |
| Horizontal scroll 390 | none (scrollWidth 390) |

## Not in this step (needs Piranav yes)
Tab names "Descriptionre / Shipping & Returnsre / Avis Des Clients Re"; English strings (viewing counter, FAQ/spec headings, compare texts, "People Also Bought").

## Follow-up — blurry product photos (Piranav: "why product images are bluring..?" → fix OK)
Causes found:
1. Theme code `snippets/product-thumbnail.liquid` lines 98 + 151: gallery `<img sizes>` said quarter-page (~282px) while the photo shows ~551px desktop / full width phones → browser loaded 493–600px files for slides 2+ (upgraded only after the slide became active → blur while swiping).
2. Source photos small: product ~1653 has 12 photos — 10 × 800×800, 1 × 466×466, 1 × 2000, 1 × 1500 (Admin `productByIdentifier`). Retina/phones need ~1,100px. `_AC_SL1254__conv.webp` names suggest the WebP converter shrank 1,254px originals to 800px.
Fix (1): gallery images only (`gallery: true`) now `sizes="(min-width: 1500px) 700px, (min-width: 990px) 50vw, 100vw"`; thumbnails keep old value. Commit 307c2c8, pushed `--only snippets/product-thumbnail.liquid` after fresh pull.
Verified live, all 5 first slides: 1366@1x → 713px files (was 493); 1366@2x, 390@2x, 390@3x → full original (was 600). Buy test 390: Rouge/Oui €21,69, qty 2, cart "2x Rouge / Oui = 43.38 EUR", test cart emptied.
Open (content team): re-upload photos at 1,200–1,600px; converter must not downsize to 800px.

## Follow-up 2 — photo still blurry, clear on hover (Piranav: "no still this show blur and when cuser move above it show clear image")
Real cause: my own rule from commit 60dae30. Thumbnail fade `.bls__product-images [class*="thumb"] .swiper-slide{opacity:.75}` also matched the MAIN gallery (wrapper class `col_thumb` / `bls__product-thumbnails-left`) → big photo at 75% opacity (washed out / soft), my `:hover{opacity:1}` made it clear on hover.
Fix: selectors now `.swiper-thumbs .swiper-slide` (only the real thumbnail strips, desktop + mobile). Commit 307f75d, pushed `--only assets/custom-inner-demo.css` after fresh pull.
Verified live 1366 + 390: main slide opacity 1; thumbnails 1 (active) / 0.75 (others). Screenshots `photofix-1366.png`, `photofix-390.png`.
Lesson: never use `[class*="thumb"]` in Umino — `col_thumb` wraps the main gallery.

## Follow-up 3 — tab names "Descriptionre / Shipping & Returnsre / Avis Des Clients Re" (Piranav OK after seeing where + exact change)
- Where: `sections/product-information-tabs.liquid` = tabs section under the buy box on every product page (`tabs-where-1366.png`, `tabs-where-390.png`). Bug only on desktop tab buttons; phone rows were already correct.
- Change: line 77 `{%- endif -%}re` → `{%- endif -%}` (only the 2 letters; diff 1 line). Commit 781295c, pushed `--only` after fresh pull.
- Verified live desktop (2 products: ~1653 and malleable-cast-thread-iron-pipe-conduit…): "Description", "Shipping & Returns", "Avis des clients"; clicking tab 2 switches content. Phone unchanged and correct. Screenshot `tabs-fixed-1366.png`.

## Follow-up 4 — product page sections list + "Comparer les produits" / "People Also Bought" / "Recently Viewed" design (Piranav: "next the product page have some section right ..?" → list → "ok")
Sections live (top → bottom): breadcrumb · main · product-sidebar (empty) · information-tabs · FAQ (custom_liquid_YED8Vh) · compare_products_dDdX9K · apps (empty) · products-recently-viewed (only with browsing history) · product-recommendations ("People Also Bought") · loox reviews (empty).
Change (commit cc2a768, `assets/custom-inner-demo.css`):
- Shared product card block: selectors extended (33 rules × 2) to `.template-product [id*="__product-recommendations"]` and the Recently Viewed section `[id$="__b85c568e-3b8d-48c8-ac89-c45b5bb72dc6"]` — no copied card CSS.
- New block "product page: Comparer les produits + People Also Bought + Recently Viewed": compare uses site font, subtle 14px card (no big shadow), grey current column (no blue), row labels `display:table-cell` (were `display:flex` → sat in small boxes off the rows), pill buttons, phone swipe cards subtle; compare padding 48/56 (32/40 phones); recommendations swiper room, equal heights, heading 28/22px, arrows hidden on phones.
Verified live:
- Compare label cell height = row height on all rows (56/56, 49/49, 49/49, 73/73).
- People Also Bought: 5 cards, all 391px, radius 14px.
- Buy test 390: Rouge/Oui €21,69, qty 2, express area 74px, cart "2x Rouge / Oui = 43.38 EUR", cleared.
- Compare "Ajouter au panier" (2nd product): adds "1x LEDSone Plafonnier Semi-Encastré Vintage en M… = 21.5 EUR", goes to /cart (existing behaviour of that form); test cart cleared.
- Note: after ~40 automated runs Shopify bot protection returned 429 "Verifying your connection…" to the headless test browser only (curl got 200). Tests re-run after a 7-min pause. Not a customer issue.
Screenshots: `test2-*`, `test3-*`, `live2-1366.png`, `live2-390.png`, `bottom-*` (before).
Still English (Step 2 list): "In Stock", "Ceiling lights", "Compare this product…", "CURRENT/Brand/Category/Add to Cart" (phone), "People Also Bought" + subtitle, "Recently Viewed". Brand spelled "LED Sone FR" vs "LEDSone FR" = product vendor data.

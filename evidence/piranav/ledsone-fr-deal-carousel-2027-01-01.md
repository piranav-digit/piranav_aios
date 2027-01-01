# LED Sone FR — homepage product deal carousel UI/UX — 2027-01-01

Piranav: "at home page the product deal have custom css i need the proper ui/ux for it with mobile also".

## Before
- Section `product_super_deal_hE3Jzk` (type `product-super-deal`, heading "Tendances pour 2026", collection `nouveautes-derniers-produits-arrives`, 5 per row, autoplay, bullets). Section code = stock theme.
- The custom look came from the section's **editor custom CSS** in `templates/index.json` → `custom_css`: `.bls__product-label{…background #012f6d}` and `.bls__product-item{background white; border-radius 12px; box-shadow 0 4px 15px rgba(0,0,0,.08)}`.
- Problems: photo inset in a grey frame (20px inner padding), header row "Nouveautés" / "Découvrez nos derniers produits :" plain text at both ends, sale price not bold, titles uneven, on phones 3 large quick-action buttons stacked over the photo.
Screenshots: `evidence/piranav/ledsone-fr-deal-2027-01-01/before-1366.png`, `before-390.png`.

## Change
`shopify_projects/ledsone-fr-theme/assets/custom-inner-demo.css` — block "LEDSone FR homepage: product deal carousel ("Tendances") — card UI/UX, desktop + mobile", scoped to `.template-index [id*="__product_super_deal_"]` (editor custom CSS left in place; label colour still comes from it):
- Header: "Nouveautés" as a blue pill with dot; right link bold with underline-on-hover.
- Cards: white, 1px #e8ecf3 border, radius 18 (16 mobile), soft shadow; photo full-bleed in rounded 14px box (padding 0); vendor small uppercase grey; title 600, 2-line clamp, equal height; price bold 17px (sale + regular), compare price small.
- Hover (desktop only, `@media (hover:hover)`): lift 4px + glow in button colour, photo zoom 1.04.
- Quick actions: frosted round buttons, blue on hover; phones: 32px, quick view hidden (heart + cart stay).
- Bullets: active = blue pill.
Commit bbf89f6, pushed `--only assets/custom-inner-demo.css --allow-live --nodelete` (success). Fresh pull before edit: no live changes.

## Verified live
| Check | Result |
|---|---|
| 1366 | card radius 18px, border #e8ecf3, image padding 0, quick view shown |
| 390 | radius 16px, quick view hidden, no horizontal scroll (390) |
| Hover (real mouse, first visible card) | transform translateY(-4px), blue glow shadow |
| Collection page `/collections/plafonniers` | cards unchanged (scoped CSS) |
Screenshots: `test-1366.png`, `test-390.png`, `live-1366.png`, `live-390.png`.

## Open suggestions (not done, need Piranav)
- Heading still says "Tendances pour 2026" → suggest "Tendances 2027".
- Right link text "Découvrez nos derniers produits :" ends with a colon → suggest "Voir toutes les nouveautés →".

## Follow-up — visible shadow + same card on collection pages (Piranav: "no, I need shadow, and collection product card also I need this")
- Text suggestions declined ("no") → heading and link text unchanged.
- Shadow: `0 12px 30px -24px rgba(11,16,32,.45)` (barely visible) → `0 8px 24px -6px rgba(11,16,32,.14), 0 2px 6px rgba(11,16,32,.06)`.
- Same card design extended to the collection page grid: every card rule duplicated for `.template-collection [id*="__product-grid"]` (header/bullets/swiper rules stay deal-only). Block renamed "LEDSone FR: product card UI/UX — homepage deal carousel + collection page grid". The previous deal-only block was replaced in place (no duplicate rules).
- Collection grid extra: `.bls__grid__item` flex column, card `flex:1` → equal heights per row (the card with review stars had made rows uneven); row gap 40px → 24px (16px phones).
- Commit 1cc06a4, pushed `--only assets/custom-inner-demo.css` (success). Fresh pull before edit: no live changes.

| Live check | Result |
|---|---|
| /collections/plafonniers 1366 | radius 18px, new shadow, 5 cards per row all 373px |
| /collections/plafonniers 390 | radius 16px, equal heights per row (333/333, 283/283) |
| /collections/lampes-suspendues 1366 | same design, row 375px all |
| Homepage deal 1366 / 390 | new shadow, 18 / 16px |
| Homepage other carousel (products-carousel 5727c44b) | not targeted — unchanged (radius 15px) |
Screenshots: `evidence/piranav/ledsone-fr-deal-2027-01-01/coll-test-1366.png`, `coll-test-390.png`, `coll-live-1366.png`, `coll-live-390.png`, `live-1366.png`, `live-390.png`.

## Follow-up 2 — Homingmbh collection card shadow, no blue, smaller gaps (Piranav screenshot with red marks on gaps)
Measured live homingmbh.de/collections/all (`#bls__product-grid.homin-card-fx`): shadow `0 1px 2px rgba(17,24,39,.04)`, border `1px solid rgba(17,24,39,.06)`, radius 14px, hover `translateY(-4px)` + `0 2px 4px rgba(17,24,39,.04), 0 16px 32px -12px rgba(17,24,39,.18)`, border `.1`; gaps 12px.
Applied to the shared FR card block (homepage deal + collection grid): same shadow, border, radius 14 (phones too), grey hover (blue glow removed). Collection grid: column padding 15→6px with row margin −6px (edges still line up with the toolbar), row gap 12px; phones 10px.
Commit b60c138, pushed `--only assets/custom-inner-demo.css` (fresh pull first, no live changes).

| Live check | Result |
|---|---|
| /collections/lampes-suspendues 1366 | shadow .04, radius 14, gaps 12/12 |
| /collections/plafonniers 390 | gaps 10/10, radius 14 |
| Homepage deal 1366 | radius 14, shadow .04 |
| Real hover homepage card | lift −4px, grey shadow, grey border (no blue) |
Note: first hover test showed blue — caused by the test script still injecting the old test CSS; live stylesheet checked (only the grey rule present), retest without injection = grey.
Screenshots: `coll2-test-1366.png`, `coll2-test-390.png`, `coll2-live-1366.png`, `coll2-live-390.png`, `live2-1366.png`, `hover-live-1366.png`.

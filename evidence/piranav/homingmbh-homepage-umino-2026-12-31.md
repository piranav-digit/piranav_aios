# Evidence: Homingmbh homepage rework, Umino 2.4.0 (2026-12-31)

**Requirement:** HOMING-HOME-2026-12-31-001 · **Prompt:** `prompts/shopify/homingmbh-homepage-umino-redesign.md`
**Store:** homingmbh.de · **Live theme:** mega-store-fixed-umino-2-4-0 (#214393061713) · **Template:** `templates/index.json`

## Step 0: baseline
- Pulled the live `templates/index.json`. It differed from git by +203 / −88 lines (theme-editor edits since the last pull).
- Committed the live snapshot as the baseline: `af8cb21`. Nothing was deployed.
- Live sections before:
  1. slideshow (1 slide)
  2. collection-list, 4 tiles: Außenleuchten, Lampenfassungen, Wandleuchten, Steampunk
  3. products-carousel "Beliebte Lampenschirme" (collection `lampenschirme`, which includes sold-out items; the first card is "Ausverkauft")
  4. products-carousel "Wandleuchten"
  5. 8 disabled sections, including theme-demo leftovers (phone-mobile, camera-photo, "Cyber Monday $599") and the disabled icon-box trust bar
- Screenshot: `homingmbh-homepage-2026-12-31/before-1366.jpg`.
- Found: the announcement bar says "Rückgabe innerhalb von 30 Tagen" but the icon box says "14 Tage Widerrufsrecht". The question was raised with Piranav and is still open.

## Step 1: category tiles (Piranav: wall light, pendant light, ceiling light, spider light, chandelier)
- Tile image order (snippet `list-collection-item.liquid`): block image (Files only) → `collection.featured_image`. The collection image falls back to the first product's image.
- None of the 5 collections had an image. First-product fallbacks for Deckenleuchten (an LED panel) and Spinnenlampen (a text-heavy pulley diagram) were unsuitable, so 10 in-stock candidates for each were reviewed.
- `collectionUpdate image {src, altText}`, all with `userErrors: []`. Previously null, so nothing was overwritten:

| Collection | ID | Image source (product photo) |
|---|---|---|
| Wandleuchten | 692770275665 | industrielle-e27-wandleuchte-vintage-wandlampe-innen.jpg |
| Pendelleuchten | 692770079057 | industrielle-pendelleuchte-retro-kronleuchter-deckenleuchte.jpg |
| Deckenleuchten | 692770177361 | deckenleuchte-bauhausstil-bar-lampe-decke.jpg (lifestyle) |
| Spinnenlampen | 704619184465 | gruene-affenschaukel-pendelleuchte-dezentrale-haengelampe-o-22cm-e27.webp (lifestyle) |
| Kronleuchter | 704620101969 | moderner-kronleuchter-6-flammig-e14-mit-kristalltropfen.webp |

- `index.json` → section `collection_list_D8AnCE`:
  - the 4 blocks were replaced by 5 `collection_item` blocks (wandleuchten, pendelleuchten, deckenleuchten, spinnenlampen, kronleuchter);
  - `custom_column` changed from 4 to 5.
  - The live file was pulled again just before the edit; the diff shows only this section.
- Committed `727f203` before the push (Rule 2), then ran `shopify theme push --only templates/index.json --allow-live --nodelete`. Success.

**Live check:**
- Desktop 1366 px: 5 tiles in one row with the new images.
- Mobile 390 px: a 2-column grid, so Kronleuchter sits alone on row 3.
- Screenshots: `after-tiles-1366.jpg`, `after-tiles-390-mobile.jpg`.

**Rollback:**
- Revert `727f203` and push `templates/index.json`.
- Optionally remove the collection images with `collectionUpdate image: null`.

## Open
- Trust bar, product rows (in stock only), Transformatoren row, text block, demo cleanup: proposed, awaiting approval.
- Returns wording: 30 days or 14 days?
- New Year banner on or off?


## Step 2: futuristic homepage HTML sample (2026-12-31)
- File: `docs/homingmbh/homepage-futuristic-sample-2026-12-31.html` (standalone; opens in any browser; images from the Shopify CDN).
- Data: real in-stock products, prices and collection counts from the homingmbh.de storefront feed (`sample-src/data.json`). Generator: `sample-src/build.py` + `style.css` + `plan.html`.
- Blocks and Umino section: hero → `slideshow`; marquee → `scrolling-text`; trust bar → `icon-box`; 5 tiles → `collection-list`; tabs (Pendel/Decke/Wand/Kronleuchter) → `collection-tab`; bento "Nach Stil" → `collection-packery`; Transformatoren banner → `banner-with-text`; Lampenschirme carousel → `products-carousel`; SEO text → `custom-text`; newsletter → existing footer.
- A label on each block names its Umino section (can be switched off with a button). An implementation plan table is at the bottom of the page.
- Fixes during review: bento photos swapped for lifestyle shots; tab panels trimmed to full rows of 4; hidden tab panels forced to `display:none`; mobile bento titles and labels shortened to fit.
- Screenshots: `homingmbh-homepage-2026-12-31/sample-futuristic-1366.jpg`, `sample-futuristic-390.jpg`.
- Nothing changed in the live theme in this step.


## Step 3: trust bar live (2026-12-31)
- Piranav chose the order (hero skipped for now; trust bar next).
- Facts checked first: Refund Policy and product-page shipping text say 14 days Widerruf and free shipping from 30 € (DE Standard 4,99 € below). Piranav confirmed the return promise is 30 days, which is separate from the 14-day legal Widerruf. The announcement bar is unchanged.
- Drift snapshot before the work: 02f86ff (editor changes: tile images for Wand and Pendel, tiles carousel + mobile bullets).
- Change: existing icon-box section `a33b07e7-…` switched on and moved directly under the slideshow. Blocks: Versand in 1 Werktag / Gratis-Versand ab 30 € (was "Kontakt") / Sichere Zahlung / 30 Tage Rückgabe, plus 14 Tage Widerrufsrecht. Icon on the left, text left, 4 columns.
- CSS: homepage-only block in `assets/custom-inner-demo.css`: glass cards, amber hover glow, 4 line icons as CSS masks (theme placeholder image hidden), 2×2 on mobile.
- Commits: c5a0d6f (change), e863e49 (fix: `column_gap` 16 → 15; the schema allows only steps of 5, and the first push was rejected with "must be a step in the range").
- Live check: homepage HTML contains all 4 headings; screenshots `trustbar-live-1366.jpg`, `trustbar-live-390.jpg`. Script: `sample-src/trustbar.py`.


## Step 5: product tabs live (2026-12-31)
- Pre-check: first 8 products per tab collection. einzel-pendelleuchten, wandleuchten-verstellbar and kronleuchter were all in stock. Deckenleuchten (sort BEST_SELLING) had 2 sold out in the first 8 (6 of 72 in total).
- Piranav chose option A. `collectionUpdate` on Deckenleuchten (`gid://shopify/Collection/692770177361`, source 47930114385): inclusion condition added `variantInventory GREATER_THAN 0`. The existing product-type rule and tag exclusions are unchanged; matchType stays ALL. `userErrors: []`. Live collection: 72 → **66**, 0 sold out. Sold-out lamps return automatically when restocked.
- Theme: new section `collection_tab_hm` (collection-tab) directly under the category tiles. Heading "Finden Sie Ihr Licht"; tabs Pendelleuchten (`einzel-pendelleuchten`), Deckenleuchten, Wandleuchten (`wandleuchten-verstellbar`), Kronleuchter. Grid of 4 per row × 2 rows, 8 products, button "Alle ansehen" (redirect), tab design 3, same colour scheme as the product rows.
- Products carousel "Wandleuchten" (`57df02ca-…`) switched off (not deleted), because the tabs now cover Wandleuchten.
- CSS (homepage only, `custom-inner-demo.css`): pill tab bar, dark active tab with amber ring, card hover lift and glow, reduced-motion rule.
- Commits: d666550 (section + CSS), 91de7dc (colour scheme). Both pushes had no errors.
- Live check: a real click on each tab in headless Chrome showed visible products Pendel 8, Decke 8, Wand 8, Kronleuchter 6 (script `measure-async-cdp.mjs`). Screenshots `tabs-live-1366.jpg`, `tabs-live-390.jpg`.
- Note: the first Deckenleuchten card is the LED Deckenpanel (best seller), which is not vintage style. It could be excluded later if wanted.

- Follow-up (Piranav: "why does it not come like the sample?"): the header was centred, with the heading on its own line and small uppercase tabs. Changed to tab design 4 (heading and tabs in one row), text left, plus CSS: heading left, white pill tab bar right, normal case, dark active pill with amber ring, underline removed. Commit cdbad08, pushed without errors. Re-test of real clicks: 8 / 8 / 8 / 6. Screenshots `tabs-header-live-1366.jpg`, `tabs-header-live-390.jpg`.


## Step 6: style grid live (2026-12-31)
- The existing switched-off section `collection_packery_WBVazc` (was "Unsere Kategorien": Leuchten, Lampenschirme, Textilkabel, Leuchtmittel, Steampunk) was reused: switched on and placed directly under the product tabs.
- New heading "Entdecken Sie Ihren Stil", text left. 5 blocks: Spinnenlampen (`spinnenlampen`), Hanfseil (`hanfseil-pendelleuchten`), Flaschenzug (`flaschenzug-pendelleuchten`), Steampunk (`rohr-und-steampunk-leuchten`), Lampenschirme (`lampenschirme`). The block images are the lifestyle photos from the sample. They were already in Shopify Files as product media (confirmed via `files` query), so nothing was uploaded and no product or collection image changed.
- CSS (homepage only): theme layout 30/20/20/30 replaced by the sample's bento: 2fr 1fr 1fr, first tile spans 2 rows (desktop rows 260 px; mobile 1 big tile plus 2×2). Dark gradient, caption bottom left (amber count above white title), zoom and glow on hover, theme brackets around the count removed.
- Tabs and style grid: `reset_spacing` on, padding bottom 40, so no white strip between the grey sections.
- Commits: b806f69 (section + CSS), 5f8fdaa (brackets + gap). Both pushes successful.
- Live check: measured tiles at 1366 px are 610×540 plus 4×(305×260), each with the intended photo; captions read Spinnenlampen 45, Hanfseil 49, Flaschenzug 10, Steampunk 16, Lampenschirme 161. All 5 links point to the right collection (HTTP 200). Screenshots `stylegrid-live-1366.jpg`, `stylegrid-live-390.jpg`.
- Note: the counts use the theme's `all_products_count` (includes sold-out products).


## Step 7: Transformatoren banner live (2026-12-31)
- Fact check before writing the copy (storefront feed, `transformatoren`): 67 products, all in stock. 5V 12, 12V 35, 24V 22, IP67 16, Slim 6 — all true. **Konstantstrom: 0**; the products are constant voltage, so the sample's chip "Konstantstrom" was replaced with **"Konstantspannung"**.
- New section `banner_trafo_hm` (banner-with-text, text beside image, image right, col-md-4) directly under the style grid. Blocks: subheading "LED-Transformatoren", heading "Die Kraft hinter jedem Licht.", text, HTML chips (5V, 12V, 24V, IP67, Slim, Konstantspannung), button "Transformatoren ansehen →" → `/collections/transformatoren`. Image: existing Files product photo `dc-5v-6a-led-transformator-ip20-fuer-led-lichtbaender.jpg` (no upload).
- CSS (homepage only): dark blue gradient box with slow amber conic light (off with reduced motion), white image card, amber eyebrow, glass chips, amber pill button.
- Problems found and fixed during the live check:
  1. Both columns were pushed down 155 px and the button was cut off. Cause: the theme makes the columns `position: sticky; top: var(--height-header)`; my `position: relative` turned that top into an offset. Fix: `top:auto`, no wrap, no bottom margin (1b28ac0).
  2. The image card was empty. Cause: the theme's ratio spacer (`.bls__responsive-image::before`) pushed the image 282 px below the card, where it was clipped. Fix: hide the spacer in this banner (bb1db77). Also removed the loading placeholder override.
- Commits: fb8de2a (section + CSS; included Shopify's harmless `disabled:false` normalisation on the style grid, checked by a JSON comparison), 1b28ac0, bb1db77. All pushes successful.
- Live check: box 1260×456 at 1366 px, columns and button inside the box, image 264×264 inside its 300 px card; mobile 345×738, text on top, image below. Screenshots taken after scrolling to the banner: `trafo-banner-live-1366.png`, `trafo-banner-live-390.png` (script `shot-el-cdp.mjs`).
- Follow-up (Piranav: link the chips): chips are now links (nav, amber hover/focus). 5V → `transformatoren-5v` (12), 12V → `transformatoren-12v` (30), 24V → `transformatoren-24v` (12), IP67 → `ip67-wasserdichte-transformatoren` (16), Slim → `transformatoren-slim` (5), Konstantspannung → `transformatoren` (67; there is no separate collection because all transformers are constant voltage). All 6 pages HTTP 200 with those live product counts. Commit 26a8ecb, push successful.


## Step 9: SEO text live (2026-12-31)
- SEO checks first: the homepage `<title>` ("Lampen & Leuchten online kaufen – Moderne Beleuchtung | Homin GmbH …") and meta description are set. The only H1 is the header logo image (alt "Homingmbh"), a theme pattern, so there is no text H1 with keywords. Noted as an optional later improvement (header change, outside this step).
- New section `seo_text_hm` (custom-text) after the "Beliebte Lampenschirme" row. H2 "Lampen & Leuchten von Homin GmbH – Vintage, Industrie & Design" plus 3 paragraphs: range (5 lamp types, E27), accessories (Lampenschirme, Lampenzubehör, Textilkabel, Leuchtmittel, LED-Transformatoren 5V/12V/24V/IP67), service (1 Werktag "in der Regel", free DE standard shipping from 30 €, 30 Tage Rückgabe plus 14-tägiges Widerrufsrecht). Every claim was checked earlier this session (shipping settings, refund policy, Piranav's 30-day confirmation, collection data).
- 10 internal links: pendelleuchten, deckenleuchten, wandleuchten, spinnenlampen, kronleuchter, lampenschirme, lampenzubehoer (250+ products), textilkabel-und-kabelzubehoer (60), leuchtmittel (13), transformatoren. All HTTP 200 before use.
- CSS (homepage only): white card, heading left and text right (1 : 1.4), blue links with amber underline on hover; 1 column on mobile.
- Commit e904676, push successful. Screenshots after scrolling: `seo-text-live-1366.png`, `seo-text-live-390.png`.


## Product cards: photo edge to edge (2026-12-31)
- Piranav marked the white frame around the product photos in the tabs grid. Cause: the theme's `.bls__product-img` has `padding: 20px 20px 0`, so room photos looked boxed in (the sample has the photo flush with the card).
- Fix (homepage only, tabs `collection_tab_hm` and the "Beliebte Lampenschirme" row `c1fdb0ad-…`, so all homepage product cards match): image box padding 0 and inner radius 0. The card keeps its rounded corners (15 px, overflow hidden) and the text padding is unchanged. Tested with injected CSS on the live page first.
- Commit 38b23d7, push successful. Screenshots: `cards-edge-tabs-1366.png`, `cards-edge-lampenschirme-1366.png`, `cards-edge-390.png`.


## Trust bar background (2026-12-31)
- Piranav: why the white band behind the trust bar? Cause: the icon-box section had no colour scheme (`color_scheme: ""`), so it fell back to white, while the hero and tiles sit on the grey scheme. Also visible: thin vertical lines between the cards from an older custom rule (`.bls__section.bls__shipping .row>div:not(:last-child)::before`).
- Fix: colour scheme set to `scheme-013ccfbf-…` (same as tabs, style grid and product rows; computed background rgb(241,243,247)); divider pseudo-elements hidden for this section only. Commit fb60b34, push successful. Screenshots `trustbar-grey-1366.png`, `trustbar-grey-390.png`.


## Hover glow follows the theme button colour (2026-12-31)
- Piranav: the hover shadow should follow the selected button colour. Before: a fixed amber glow.
- First attempt (3d93c42): `var(--btn-primary-bg)` directly. A real-hover test showed #111111 (near-black), because every new homepage section uses the grey scheme `scheme-013ccfbf-…`, whose primary button colour is #111111. Changing that scheme was rejected because `templates/product.layout-2.json` also uses it (4×).
- Final (c4be1c4): `:root{--hm-glow:var(--btn-primary-bg)}`. The theme writes the first scheme (Default, primary button #0d53bb) on `:root`, and a custom property referencing a var is resolved where it is declared, so every section inherits the Default scheme's button colour. All 8 glow uses switched to `var(--hm-glow,#0d53bb)`. The Lampenschirme cards got the same hover (lift + glow).
- Real mouse-hover test (CDP `Input.dispatchMouseEvent`, script `hover-card-cdp.mjs`): tabs card, style grid tile, trust card and Lampenschirme card all show a box-shadow in rgb(13,83,187) = #0d53bb, `--hm-glow` = #0d53bb. Screenshots `hover-*-blue-1366.png`.
- How to change: Theme settings → Colours → Default scheme → Primary button background. The glow follows automatically.


## Frosted-glass sticky header (all pages) (2026-12-31)
- Piranav showed the sample's sticky header (translucent with page content blurred behind it) and approved: "ok do it". Scope: header shared on all pages; only while stuck (`header.header_scroll_down #sticky-header`); the top of the page stays solid white.
- Risk found before the change: `#sticky-header` contains fixed elements (mini-cart drawer on desktop and mobile, mobile menu and its submenus). A `backdrop-filter` on the header would make it the containing block and trap them inside the 140–155 px header. Solution: the blur and 78% white are on `#sticky-header::before` (absolute, z-index -1); the header and menu row (`.middle-bottom`) are transparent; fallback 97% white without backdrop-filter support.
- Tested with injected CSS first, then committed 154723d and pushed (successful).
- Live checks: homepage scrolled (1366 and 390) and `/collections/pendelleuchten` scrolled show content blurred behind the header; at the top of the page the header is static and white with no ::before; with the effect active the mobile menu opens at 390×900 and the mini-cart at full height (desktop 450×900, mobile 360×900); dropdown submenus keep their own white background.
- Screenshots: `glass-header-home-1366.png`, `glass-header-home-390.png`, `glass-header-collection-1366.png`, `glass-header-mobile-menu-390.png`.


## Less space between product tabs and style grid (2026-12-31)
- Piranav: "too much space" between "Alle ansehen" and "Entdecken Sie Ihren Stil". Cause: tabs padding-bottom 40 + style grid padding-top 40 (plus the button's own margin).
- Before the change, the live index.json had editor changes not yet in git (Lampenschirme row switched off; column_gap 20 → 10 on tabs, style grid and Lampenschirme; banner defaults written). Snapshot committed first: 0fafdbf.
- Change (d39df8b): `collection_tab_hm` padding_bottom 40 → 16, `collection_packery_WBVazc` padding_top 40 → 24. The style grid CSS gap was a fixed 20px/12px; it now follows the theme column-gap setting (`var(--bs-gutter-x)`), so the editor's column gap 10 also applies to the bento grid. Push successful.
- Live measure (button bottom → heading top): about 97 px → 58 px at 1366 and 390. Screenshots `gap-tabs-stylegrid-1366.png`, `gap-tabs-stylegrid-390.png` (sticky header hidden for the screenshot only).


## Glass effect on Transformatoren banner and footer (2026-12-31)
- Piranav: "the glass effect i need for Banner with text (Transformatoren banner) and the footer too".
- Banner (homepage only): the dark box gets two soft light spots (blue = `--hm-glow`, so it follows the button colour; amber) under the rotating light. The text column is now a frosted-glass panel: 8% white, blur 18px, thin white border, 22px radius. Chips blur too. Image card unchanged.
- Footer (all pages, shared section): background #eef1f6 with blue (`--hm-glow`) and amber light spots; the footer columns sit on a frosted white glass card (55% white, blur 18px, radius 28px, soft shadow); bottom bar transparent; 90% white fallback without backdrop-filter support. No fixed elements inside the card, so no drawer is trapped.
- Found in the injected-CSS test: the theme sets the footer container to width 100%, so the margins pushed the card 30px off screen (button cut off). Fixed with `width:auto!important`. Card edges now 30–1321 at 1366 and 12–363 at 390. The page's 1440px scroll width comes from the announcement bar and also exists without this CSS.
- Commit 51550ae, push successful. Live: banner panel and footer card computed backdrop-filter present; screenshots `glass-trafo-banner-*.png` (homepage) and `glass-footer-collection-*.png` (`/collections/transformatoren-slim`).


## Footer on large screens (2026-12-31)
- Piranav (screenshot at ~1920 px): the glass footer card sat on the left, and there was a white band above the footer.
- Causes: the theme caps the footer container at 1470px, and my fixed 30px margins kept the card left (30–1500). The white band was the footer's 60px margin-top over the white body background, plus the two 1px end divider sections on the homepage (the thin line).
- Fix (41715ce, f7381a3): card `max-width:min(1410px,calc(100% - 60px)); margin:0 auto` (mobile: 100% - 24px), so it lines up with the bottom row. Footer margin-top 0 with padding-top 60 (mobile 32), so the space has the footer background. Homepage end dividers `30c7af88-…` and `14df2a8c-…` set to disabled (can be switched back in the editor). The blue light spot moved down (10% 55%) so it is not cut at the footer's top edge.
- Live: card 248–1658 = bottom row 248–1658 at 1920; 30–1321 at 1366; 12–363 at 390; gap between SEO section and footer 0px. Screenshots `glass-footer-1920.png`, `-1366.png`, `-390.png`.


## Glass header also at the top of the page (2026-12-31)
- Piranav: "then why header also ignore, make it that also glass". Before, the glass was only on the stuck header while scrolling; at the top of the page the header was solid white.
- Change (c26e88c, all pages): `.header-container` gets the footer's light spots (blue = `--hm-glow`, amber) on #eef1f6. At the top state, `#sticky-header` is transparent with `position:relative; isolation:isolate`, and the glass layer (55% white, blur 14px, white inner bottom line) sits on `::before`, the same method as the stuck state, so the mini-cart and mobile menu are not trapped. The stuck state is unchanged (78% white).
- Live: top = relative + 55% glass; scrolled = fixed + 78% glass; back to top = 55% glass again. Mobile menu at the top opens 390×900. Screenshots `glass-header-top-1920.png`, `-1366.png`, `-390.png`.


## Style grid mobile photos cut (2026-12-31)
- Piranav (editor mobile preview): "collection packery mobile view image broken". Cause: the photos are square (345×345 source at that size), but the big mobile tile was 345×240 (row height 240px) with object-fit cover, so about 30% was cut and the lamp shades were cut off (Spinnenlampen, Flaschenzug).
- Fix (ab4f844): at max-width 767px, grid rows auto and every tile `aspect-ratio:1/1`. Live: 390 → 345×345 + 4×168×168; 360 → 315×315 + 4×153×153; desktop unchanged (620×530 + 310×260). Screenshot `stylegrid-mobile-square-390.png`.

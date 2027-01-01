---
name: homingmbh-homepage-umino-redesign
description: Reusable prompt for reworking the Homingmbh homepage (Umino 2.4.0 live theme 214393061713) section by section — category tiles, trust bar, product rows, cleanup — via templates/index.json, preview-and-approve.
metadata:
  type: prompt
---

# Prompt: Homingmbh homepage rework (Umino 2.4.0)

Related prompt: `homingmbh-ui-sections-redesign.md` covers the older Dawn theme 212301218129 and does not apply to Umino.

## Context
- Store: homingmbh.de (`1vwdeh-v6.myshopify.com`).
- Live theme: `mega-store-fixed-umino-2-4-0` (#214393061713). Homepage = `templates/index.json`.
- Header menus and the collection organisation are done (see `homingmbh-product-collection-organisation-audit.md`).

## Prompt
> Rework the Homingmbh homepage one section at a time.
> 1. Pull the live `templates/index.json` first (`shopify theme pull --only templates/index.json`). It can drift through theme-editor edits, so commit the live snapshot as a baseline before changing anything.
> 2. List the current sections, take a full-page screenshot (headless Chrome over CDP), and propose changes. Reuse existing Umino sections (collection-list, icon-box, products-carousel, collection-tab, custom-text); do not add new code unless asked.
> 3. **Category tiles** (`collection-list`):
>    - One `collection_item` block per collection; set `custom_column` = number of tiles.
>    - A tile image comes from the block image picker (Files only), then `collection.image`, then the first product's image.
>    - For stable tiles, set each collection's own image with `collectionUpdate image {src, altText}`, using a representative in-stock product photo, preferably a lifestyle shot. Show the candidates to the owner.
> 4. Product rows: use in-stock sub-collections (rule: stock > 0) so the first card is never "Ausverkauft".
> 5. Commit before `shopify theme push --only templates/index.json --allow-live --nodelete` (Rule 2). Verify live with screenshots at desktop and mobile widths.
> 6. Record evidence, validation and closure.

## Uses
- 2026-12-31: category tiles changed to Wandleuchten, Pendelleuchten, Deckenleuchten, Spinnenlampen, Kronleuchter (Piranav request).

## Sub-prompt: futuristic homepage HTML sample (before theme work)
> Build a standalone HTML/CSS sample of a "futuristic" Homingmbh homepage before any theme change.
> - Use real store data: the 5 category collections, in-stock products from the sub-collections (title, price, image from the storefront `products.json`), and real counts.
> - Every block must map 1:1 to an existing Umino section (slideshow, scrolling-text, icon-box, collection-list, collection-tab, collection-packery, banner-with-text, products-carousel, custom-text). Label each block with its section name, so implementation is only settings plus custom CSS.
> - German copy, brand blue (#0b57d0) plus a warm "light" accent, dark hero, glass cards, glow hovers. Responsive (desktop, mobile), and accessible (contrast, focus, reduced motion).
> - Save the sample under `docs/homingmbh/`, screenshot it at desktop and mobile widths, and get Piranav's approval before implementing.

## Reuse on another Umino/mega-store store (added 2026-12-31 — first reuse: LED Sone FR glass header + footer)
1. Pull fresh `assets/custom-inner-demo.css` from the live theme (`--only`), confirm it is loaded in `snippets/head-assets.liquid`.
2. Check the live DOM with headless Chrome before porting: `header.page-header`, `#sticky-header`, `.header-container`, `.middle-bottom`, scroll class `header_scroll_down`, footer inner box (`.bls__footer-middle > .container` on LED Sone FR vs `.container-fluid` on Homingmbh), `--btn-primary-bg`.
3. Inject the CSS into the live page (no write) and screenshot: header top + scrolled (1366, 390), footer (1366, 390); compare header menu items with and without the CSS.
4. Append a marked block `/* === <Store>: ... — <date> (ported from Homingmbh) === */`, commit, `shopify theme push --only assets/custom-inner-demo.css --allow-live --nodelete`, verify computed styles on the live site.
5. **Boxed layout like Homingmbh** (added 2027-01-01, LED Sone FR): header width comes from the global theme setting `container` (Theme settings → General → Layout, used in `snippets/header.liquid`) — `container-fluid` = boxed like Homingmbh, `full-width` = edge to edge. Pull fresh `config/settings_data.json`, change only that top-level value, push `--only config/settings_data.json` immediately. A custom full-width hero (e.g. `responsive-banner`) needs CSS to be boxed: `.template-index [id*="__responsive_banner_"]` padding + inner `[class^="banner-"]` max-width `var(--bls-container-fluid-width)` + radius. Check the full-width mega menu dropdown after the change.
6. **Product carousel card UI/UX** (added 2027-01-01, LED Sone FR `product-super-deal`): first find where the current look comes from — section-level editor custom CSS is stored in `templates/index.json` as the section's `custom_css` array (not in settings). Scope new CSS to `.template-index [id*="__<section_type>_"]`; check: image box inner padding (Umino adds 20px), sale vs regular price markup, quick-action buttons on phones, carousel loop clones (pick the first *visible* card for hover tests), `:hover` under `@media (hover:hover)`.
7. **Section backgrounds** (added 2027-01-01, LED Sone FR — Piranav chose ONE light grey for the whole homepage, not alternating white/grey; ask before alternating): measure every active homepage section's background first; pick ONE grey (FR: `#f4f6f9`); set the background on the `.shopify-section[id*="__<type>_"]` wrapper, clear inner backgrounds (`.bls__section`, custom section wrappers, `.color-default-color-scheme`), give every band equal top/bottom padding (44px desktop / 30px phone). Custom sections with `.page-width` lose side padding to the theme rule `main#MainContent .page-width{padding:0!important}` — selectors need `main#MainContent` to win; match the width of the other sections (container-fluid 1410px content → max-width 1410px + 60px padding).
8. **Section spacing** (added 2027-01-01, LED Sone FR): measure the gap between the *visible content* of consecutive sections (not wrapper boxes) at 1366/390/1920. Use ONE rule on `main#MainContent>.shopify-section` (28px/20px top+bottom), zero the theme's inner `.bls__section` padding/margins, hide empty `divider` sections, give carousels `padding-bottom:10px;margin-bottom:-10px`. Umino sections are `overflow:hidden auto` — content taller than the box gets scrolled and cuts headings: set `overflow-x:clip;overflow-y:visible`. Remove older per-section padding rules so only one spacing rule exists.
9. **Product page design, no buy logic** (added 2027-01-01, LED Sone FR): screenshot a live product at 1366 + 390, list issues, get OK. Scope every rule to `.template-product`. Thumbnails = `.swiper-thumbs` only — never `[class*="thumb"]` (Umino `col_thumb` wraps the MAIN gallery; a fade there washed out the main photo). Style only: gallery `.product__media-list` as a 14px white card; variant `.bls__option-swatch` white pills, `.active` black (theme uses navy `--btn-primary-bg-hover`); app boxes restyled, never hidden (`.pl-banner-slide` discount banner from `snippets/pk-discount-banner.liquid`, `.promo-trigger`/`.promo-panel` offers widget); `.shopify-payment-button__more-options` as a plain link — do NOT hide the ~83px `shopify-accelerated-checkout` area (express buttons show for real buyers); description max-width ~980px; spec tables are `display:block` in the theme → set `display:table`; FAQ `details` as cards with +/−. Test after push: variant change, qty, real add-to-cart via the button then `/cart.js` count, then empty the test cart, sticky ATC on phones. Text fixes (tab names, English strings) are a separate step with a yes first.
10. **Main menu dropdowns + phone menu, glass style** (added 2027-01-01, LED Sone FR): hover each `header li.level0` with real CDP `Input.dispatchMouseEvent` mouseMoved (the dropdown is `li > .submenu`; ignore `.open-children-toggle`), screenshot at 1366, then tap the `.nav-toggle` at 390 for the drawer and one submenu. Show BEFORE screenshots + issue list, then an AFTER preview by injecting the CSS into the test browser only (nothing published) — Piranav reviews screenshots first, a hidden preview theme only if asked. Desktop: `li.multicolumn_dropdown>.submenu{width:fit-content;left:0;right:0;margin:auto}` removes empty space; columns `flex:0 0 auto`. Glass = `background:rgba(255,255,255,.62)` + `backdrop-filter:blur(22px) saturate(170%)` + white 1px edge + soft shadow; warn that glass turns grey over dark banners. Phone drawer class is `bls__canvas-mb-menu` (DevTools class strings get truncated — check the full name); the orange bar is `.menu-mobile-title`; the close ✕ lives in `.close-menu-mobile` and goes white-on-white once the bar is white — colour it dark. Links, names, order = Shopify admin navigation, a separate content step needing approval.
11. **Sold-out variant options** (added 2027-01-01, LED Sone FR): first confirm stock per variant with Admin GraphQL (`variants{title availableForSale inventoryQuantity}`), then click each option on the live page and read the swatch state. Umino's `single-product.js` `setAvailability()` sets `data-disabled` on `.bls__option-swatch` for unavailable combos (it re-runs after every choice) and the ATC turns "Épuisé" + disabled — but the theme CSS has NO style for `[data-disabled]`, so options look in stock. Fix = CSS only: `[data-disabled]` pills grey, dashed border, diagonal line (linear-gradient), text line-through; `.active[data-disabled]` dark grey; colour circles opacity .45 + ::after diagonal. Keep them clickable. After any selector-cloning script, check parentheses balance across the whole file (an unclosed `:is(` drops every later rule).

# Evidence: Homingmbh product → collection organisation audit (Phase 1, read-only)

**Requirement ID:** HOMING-ORG-AUDIT-2026-12-31-001
**Date:** 2026-12-31
**Store check:** `shop { name myshopifyDomain }` returned "Homingmbh" / `1vwdeh-v6.myshopify.com`
**Report:** `reports/homingmbh/homingmbh-product-collection-organisation-audit-2026-12-31.md`
**Prompt:** `prompts/shopify/homingmbh-product-collection-organisation-audit.md`
**Writes:** NONE. Only `graphql_query` was used; `graphql_mutation` was not called.

## Queries run (claude.ai Shopify connector, Admin GraphQL)

| # | Query | Result |
|---|---|---|
| 1 | `productsCount`, `collectionsCount`, `collections(first:100){ sources … CollectionConditionsSource }` | 1,092 products; 44 collections in 1 page (hasNextPage false); rules read for all 44 |
| 2 | `productTypes(first:100)` + `productsCount` by status | 17 types; 1,004 ACTIVE / 88 DRAFT / 0 ARCHIVED |
| 3 | `productsCount` per type × status (34 aliases) + active out-of-stock | Sum = 1,092 ✓; 96 active out of stock |
| 4 | `products` for Netzteile & LED-Treiber + Transformatoren & Netzteile + SMPS | 93 products, full titles and tags (1 page) |
| 5 | `products` Wandleuchten and Lampenschirme, page 1 each (100) | Title samples used to choose keywords |
| 6 | `productsCount` with `title:*keyword*` per sub-group (Wand / Schirme / Pendel / Decke) | Sub-group estimates |
| 7 | `productsCount` for tags `wand-*`, `shade-*`, `trafo-*`, `cat-transformatoren` | **0**. Confirms the 22 tag collections are empty because no product carries the tags. |
| 8 | `themes(first:20)`, `menus(first:30){ items 3 levels }` | MAIN = `mega-store-fixed-umino-2-4-0` (214393061713); 10 menus read |

## Local theme config read
`shopify_projects/mega-store/config/settings_data.json` (git `7a912b5`, 2026-12-22):
- The horizontal-menu and vertical-menu dropdowns use `menu-leuchten`, `menu-lampenzubehoer` and `menu-kabel`.
- The footer uses `footer-rechtliches` and `footer-informationen`.
- `hauptnavigation` is not referenced.
- **Caveat:** the live theme was updated 2026-12-31 03:38 UTC, after this local copy. Pull fresh before Phase 2.

## Key facts
- Pendelleuchten (304) and Deckenleuchten & Spinnenlampen (127) are not linked in any live-theme menu.
- 22 of 26 tag-based collections have 0 products. Only the 4 Kabel collections (10/4/18/7) have products.
- 4 ACTIVE "Transformatoren & Netzteile" products are in no collection (combined stock 7,864).

---

## Phase 2 — Step 1 (L1): Pendelleuchten + Deckenleuchten added to `menu-leuchten` (approved by Piranav 2026-12-31)

**Mutation:** `menuUpdate` on `gid://shopify/Menu/357353849169` (`menu-leuchten`, title "Leuchten (Top-Menü)"). The full item list was sent, with the existing item IDs kept. `userErrors: []`.

| Order | Before | After |
|---|---|---|
| 1 | Wandleuchten (953933300049) | **Pendelleuchten** (new 959504908625) → /collections/pendelleuchten |
| 2 | Außenleuchten (953933332817) | **Deckenleuchten & Spinnenlampen** (new 959504941393) → /collections/deckenleuchten-und-spinnenlampen |
| 3 | Tisch- & Stehleuchten (953933365585) | Wandleuchten (953933300049, unchanged) |
| 4 | — | Außenleuchten (953933332817, unchanged) |
| 5 | — | Tisch- & Stehleuchten (953933365585, unchanged) |

**Verify:**
- The menu was re-read by ID and shows 5 items in the order above.
- Live storefront check with `curl` (cache-busted), on `/collections/leuchten`:
  - The theme is `mega-store-fixed-umino-2-4-0` (role main).
  - The links `/collections/pendelleuchten` and `/collections/deckenleuchten-und-spinnenlampen` each appear **2×** (top menu + side menu), the same as `tisch-und-stehleuchten` (2×).
  - The homepage still showed the cached old menu (0×) at check time. That's Shopify page cache.

**Rollback:** run `menuUpdate` with the 3 original items (IDs above).
**No theme files changed. No products changed.**

---

## Phase 2 — Step 2: Deckenleuchten separated from Spinnenlampen (approved by Piranav 2026-12-31)

Piranav: "Deckenleuchten & Spinnenlampen — I need Deckenleuchten separate, not merged."

| # | Mutation | Target | Result |
|---|---|---|---|
| 1 | `tagsAdd` ×31 (aliased, 1 call), tag `pendel-spinne` | 27 ceiling + 4 pendant spider/octopus products (IDs in `reports/homingmbh/homingmbh-pendant-subcategory-product-list-2026-12-31.md`, Spinnenlampen list) | 31 × `userErrors: []`. `productsCount(tag:pendel-spinne)` = 23 right after (search index lag), then **31** ✓ |
| 2 | `collectionCreate` **Spinnenlampen** (`spinnenlampen`) | Rule: tag `pendel-spinne` AND variantInventory > 0 (matchType ALL) | Created `gid://shopify/Collection/704619184465` |
| 3 | `publishablePublish` | Online Store publication 362678681937 | `userErrors: []` |
| 4 | `collectionUpdate` on 692770177361 | title "Deckenleuchten & Spinnenlampen" → **"Deckenleuchten"**; handle → `deckenleuchten` with `redirectNewHandle: true`; exclusion added: tag `pendel-spinne` | `userErrors: []`; product type and inclusion rule unchanged |
| 5 | `menuUpdate` `menu-leuchten` | Item 959504941393 renamed to "Deckenleuchten"; new item "Spinnenlampen" (959509102929) added third | `userErrors: []` |

**Verification:**
- **Admin counts:** Deckenleuchten = **100** (127 − 27 ceiling-typed spiders). Spinnenlampen = **29** (31 tagged − 2 out of stock). The Leuchten group still has 600, because product types were not changed.
- **URL redirect:** `/collections/deckenleuchten-und-spinnenlampen` → `/collections/deckenleuchten` was created by Shopify. A live check returned **301** to the new URL.
- **Live storefront:**
  - `/collections/deckenleuchten` returns 200 with 100 products in the feed.
  - `/collections/spinnenlampen` returns 200 with 29 products.
  - The menu links pendelleuchten, deckenleuchten and spinnenlampen are all present. The old handle appears 0 times on the page and 0 times on the homepage.
- **Local theme copy:** no file in `shopify_projects/mega-store` references the old handle.

**Menu `menu-leuchten` now:** Pendelleuchten · Deckenleuchten · Spinnenlampen · Wandleuchten · Außenleuchten · Tisch- & Stehleuchten.

**Rollback:**
- Remove the exclusion condition and set the title and handle back (the redirect stays harmless).
- Remove the Spinnenlampen menu item.
- Unpublish or delete collection 704619184465. Unpublishing is done in Shopify admin.
- Remove the tag with `tagsRemove`.

---

## Phase 2 — Step 3 (D1): 4 orphan power supplies re-typed (approved by Piranav 2026-12-31)

**Mutation:** `productUpdate` ×4 (aliased), field `productType` only. All `userErrors: []`.

| Product ID | Title | Stock | Before | After |
|---|---|---|---|---|
| 11293233185105 | LED Netzteil IP20 Schaltnetzteil Trafo 5V / 12V / 24V ~1005 | 3,932 | Transformatoren & Netzteile | Netzteile & LED-Treiber |
| 11293315432785 | LED Netzteil 5V IP20 Schaltnetzteil Trafo ~1006 | 973 | Transformatoren & Netzteile | Netzteile & LED-Treiber |
| 11293596713297 | LED Netzteil 12V IP20 Schaltnetzteil Trafo ~1007 | 2,069 | Transformatoren & Netzteile | Netzteile & LED-Treiber |
| 11293674176849 | LED Netzteil 24V IP20 Schaltnetzteil Trafo ~1008 | 890 | Transformatoren & Netzteile | Netzteile & LED-Treiber |

**Before:** all 4 were in 0 collections. Tags were unchanged (`IP20`, `Trafo`, voltage).

**After:**
- `productsCount(product_type:'Netzteile & LED-Treiber')` = **92** (was 88).
- `productsCount(product_type:'Transformatoren & Netzteile')` = 0, and that type has disappeared from `productTypes`.
- Smart-collection membership was recalculated by Shopify in the background, about 1 minute later.
- Live storefront feed: **Netzteile & LED-Treiber = 92** (was 88) and **Elektro = 113** (was 109). All 4 products (~1005 to ~1008) are present.

**Rollback:** run `productUpdate` with `productType: "Transformatoren & Netzteile"` on the same 4 IDs.

## Phase 2: Step 4, Transformatoren tagging (SKU-based) + Konstantstrom collection (2026-12-31, Piranav approved "ok")

**Plan:** `reports/homingmbh/homingmbh-transformatoren-product-list-2026-12-31.md` (v2, SKU-based, commit 59564bb).

**Writes:**
- 91 × `tagsAdd`, in 2 aliased batches (46 + 45), all with `userErrors: []`. Existing tags were kept, because `tagsAdd` only adds.
- CODCCR (product 15637473427793) was left untagged on purpose.
- `collectionCreate` "Konstantstrom LED-Treiber": handle `konstantstrom-led-treiber`, `gid://shopify/Collection/704619446609`, rule = tag `treiber-konstantstrom` AND stock > 0.
- `publishablePublish` to the Online Store (Publication/362678681937), with `userErrors: []`.

**Tag counts (Admin `productsCount`):** cat-transformatoren 74 · trafo-normal 55 · trafo-ip67 20 · trafo-slim 8 · trafo-case-blue-orange 5 · trafo-case-black-white 7 · treiber-konstantstrom 17. All equal the plan.

**Live storefront feed (in-stock products shown), after Shopify recalculated membership:**

| Collection | Handle | Expected | Live |
|---|---|---|---|
| Transformatoren | transformatoren | 67 | 67 |
| Normale Transformatoren | normale-transformatoren | 52 | 52 |
| 5V / 12V / 24V | transformatoren-5v / -12v / -24v | 12 / 30 / 12 | 12 / 30 / 12 |
| IP67-wasserdichte | ip67-wasserdichte-transformatoren | 16 | 16 |
| IP67 12V / 24V | transformatoren-ip67-12v / -24v | 6 / 10 | 6 / 10 |
| Slim | transformatoren-slim | 5 | 5 |
| Mini | transformatoren-mini | 1 | 1 |
| Blau-Orange | transformatoren-blue-orange | 5 | 5 |
| Blau-Weiß | transformatoren-blue-white | 0 | 0 |
| Schwarz-Weiß | transformatoren-black-white | 7 | 7 |
| Konstantstrom LED-Treiber (new) | konstantstrom-led-treiber | 16 | 16 |

**Rollback:**
- Run `tagsRemove` with the same tag lists on the same 91 IDs. The plan is in the report, and the mutation text is in scratchpad `trafo_mut1/2.txt`.
- Run `collectionDelete` on Collection/704619446609.

## Phase 2: Step 5, Transformatoren menu next to Leuchten + Blau-Weiß hidden (2026-12-31, Piranav: "ok hide, all transformer menu with sub transformer side of the leuchten")

**Menu:** `menuCreate` "Transformatoren (Top-Menü)", handle `menu-transformatoren`, `gid://shopify/Menu/358610993489`, `userErrors: []`. It has 2 levels:
- Normale Transformatoren → 5V / 12V / 24V
- IP67-wasserdichte Transformatoren → IP67 12V / IP67 24V
- Slim · Mini · Blau-Orange Gehäuse · Schwarz-Weiß Gehäuse · Konstantstrom LED-Treiber

**Blau-Weiß hidden:**
- It was left out of the new menu. Its only other link is in `hauptnavigation`, which the live theme does not use.
- The collection itself is not deleted (0 products, so it can be re-linked later).

**Theme (live MAIN `mega-store-fixed-umino-2-4-0`, 214393061713):**
1. Pulled the live `config/settings_data.json` first. Its only drift from git was `"show_compare": false`, which was kept.
2. Added the dropdown block `hm-transformatoren` (top bar) and `vm-transformatoren` (side menu), each placed right after Leuchten in `block_order`.
3. JSON validated: horizontal 6/6 blocks, vertical 14/14.
4. Committed `13aab16` **before** the deploy (Rule 2).
5. Ran `shopify theme push --only config/settings_data.json --allow-live --nodelete`. Only this one file was pushed.

**Live check (`/collections/leuchten`, cache-busted):**
- Each of the 14 Transformatoren links appears 2× (top + side menu).
- `transformatoren-blue-white` appears 0×.
- Menu order: Leuchten → Transformatoren → Lampenschirme.

**Rollback:**
- Remove the 2 blocks and their `block_order` entries, then push `settings_data.json` again (or revert `13aab16` and push).
- Run `menuDelete` on Menu/358610993489.

## Phase 2: Step 6, pendant sub-categories (SKU-based) live (2026-12-31, Piranav approved "ok": packs stay in Einzel, Flaschenzug own collection, +16 spider)

**Plan:** `reports/homingmbh/homingmbh-pendant-subcategory-product-list-2026-12-31.md` v2 (commit 37807d8).
- Scratchpad tag plan: `pendant_sku_tags.json`.
- Classifier: `reports/homingmbh/classify_pendants_sku-2026-12-31.py`.

**Writes:**
- 336 × `tagsAdd` (407 tag adds) in 6 aliased batches (60/60/60/60/60/36), all with `userErrors: []`. `tagsAdd` only adds, so existing tags were kept.
- 5 × `collectionCreate`, rule = tag AND stock > 0, all with `userErrors: []`:

| Collection | Handle | ID |
|---|---|---|
| Hanfseil-Pendelleuchten | hanfseil-pendelleuchten | Collection/704619807057 |
| Flaschenzug-Pendelleuchten | flaschenzug-pendelleuchten | Collection/704619839825 |
| Mehrflammige Pendelleuchten | mehrflammige-pendelleuchten | Collection/704619872593 |
| Einzel-Pendelleuchten | einzel-pendelleuchten | Collection/704619905361 |
| Pendel-Kabelsets | pendel-kabelsets | Collection/704619938129 |

- 5 × `publishablePublish` to the Online Store, all with `userErrors: []`.
- `menuUpdate` menu-leuchten (Menu/357353849169):
  - Pendelleuchten now has 5 children: Einzel, Mehrflammig, Hanfseil, Flaschenzug, Kabelsets.
  - All 6 top-level items keep their IDs.
  - Spinnenlampen stays top-level.

**Admin tag counts:** pendel-spinne 47 · pendel-hanfseil 51 · pendel-flaschenzug 10 · pendel-mehrflammig 65 · pendel-einzel 201 · pendel-kabelset 33. All equal the plan.

**Live storefront (in stock):**

| Collection | Expected | Live |
|---|---|---|
| Spinnenlampen | 45 | 45 |
| Hanfseil | 49 | 49 |
| Flaschenzug | 10 | 10 |
| Mehrflammig | 58 | 58 |
| Einzel | 185 | 185 |
| Kabelsets | 30 | 30 |

- Deckenleuchten 100 → **88**: 12 ceiling-typed products were newly tagged `pendel-spinne` and are excluded by its rule.
- The 5 new menu links each appear 2× on `/collections/leuchten` (top + side menu).

**Rollback:**
- Run `tagsRemove` per the plan JSON. The 31 step-2 `pendel-spinne` tags must be kept.
- Run `collectionDelete` on the 5 IDs above.
- Run `menuUpdate` with the Pendelleuchten item without children.

## Phase 2: Step 7, top-menu level-2 flyouts fixed (2026-12-31, Piranav: "main menu not open sub menu for transformer and pendant")

**Root cause (theme code, Umino):**
- `assets/theme.min.js` HoverIntent only adds `.visible` to `.bls__menu-parent` (level 0).
- `base.min.css` shows `.default_dropdown li > .subLinks` only on `li.visible`, or on `:hover` in the **vertical** menu only.
- So level-1 items in the **top** dropdown (Transformatoren › Normale/IP67, Leuchten › Pendelleuchten) could never open their children on desktop.

**Fix:**
1. Pulled the live `assets/custom-inner-demo.css` first; it matched git, with no drift.
2. Appended a desktop-only (`min-width: 1200px`) rule: `.horizontal-list .default_dropdown li:hover/:focus-within > .subLinks { opacity:1; visibility:visible; pointer-events:unset; transform:none }`.
3. Committed `42f696a` before the deploy (Rule 2).
4. Ran `shopify theme push --only assets/custom-inner-demo.css --allow-live --nodelete`. Success.

**Live check:** the live CSS URL (`/cdn/shop/t/18/assets/custom-inner-demo.css`) contains the rule (grep = 1). The hover behaviour itself needs Piranav's desktop browser check, because tools cannot hover.

**Rollback:** remove the appended block and push the file again (or revert `42f696a` and push).

## Phase 2: Step 8, Kronleuchter collection + cable products moved to Pendelleuchten (2026-12-31, Piranav approved "ok")

**Plan:** `reports/homingmbh/homingmbh-deckenleuchten-kronleuchter-pendel-move-2026-12-31.md`.
**Prompt:** `prompts/shopify/homingmbh-product-collection-organisation-audit.md`, section "Use 2026-12-31: Deckenleuchten clean-up". It was saved before the writes.

**Writes (all with `userErrors: []`):**
- 6 × `tagsAdd decke-kronleuchter` on the `LSCA…` products: 15632984506705, …83327057, …82278481, …81131601, …79951953, …78936145.
- 10 × `productUpdate productType` "Deckenleuchten & Spinnenlampen" → "Pendelleuchten" (the `PH…` cable products), plus `tagsAdd`:
  - einzel ×6;
  - mehrflammig ×4;
  - 15632977297745 also got flaschenzug, which it already had.
- `collectionCreate` **Kronleuchter**, `gid://shopify/Collection/704620101969`, handle `kronleuchter`. Rule: tag `decke-kronleuchter` AND stock > 0. Published to the Online Store.
- `collectionUpdate` Deckenleuchten (692770177361): exclusion condition 29891199313 now reads TAGGED_WITH ANY [`pendel-spinne`, `decke-kronleuchter`].
- `menuUpdate` menu-leuchten: new item "Kronleuchter" after Deckenleuchten. All other item IDs and the 5 Pendelleuchten children were kept.

**Admin counts:** tag decke-kronleuchter 6 · type Pendelleuchten 304 → 314 · pendel-einzel 201 → 207 · pendel-mehrflammig 65 → 69.

**Live storefront:**

| Collection | Live |
|---|---|
| Kronleuchter | 6 |
| Deckenleuchten | 88 → 72 |
| Einzel | 185 → 191 |
| Mehrflammig | 58 → 61 |
| Flaschenzug | 10 (unchanged) |

- Deckenleuchten has no stock rule, so all 16 left it. The plan's "about 73" had counted only in-stock items.
- The Kronleuchter link appears 2× on `/collections/leuchten`.

**Rollback:**
- Run `tagsRemove decke-kronleuchter` on the 6 products.
- Set the type back to "Deckenleuchten & Spinnenlampen" on the 10 products, and run `tagsRemove` for their pendant tags. Keep `pendel-flaschenzug` on 15632977297745.
- Delete collection 704620101969.
- Set the exclusion back to [`pendel-spinne`].
- Remove the Kronleuchter menu item.

## Phase 2: Step 9, D3 done + D4–D6 SKU check (2026-12-31, Piranav approved "ok")

**D3:** `productUpdate` Product/15637473427793 "DC-Stromanschluss 2,1 × 5,5mm – Weiblicher Stecker" (`CODCCR`). productType changed from "Netzteile & LED-Treiber" to "Abzweigdosen & Verbinder", the same type as sibling `CODCCR3PK`. `userErrors: []`. Rollback: set the type back.

**D4–D6 SKU check.** The SKU contradicts the audit's proposed type changes. The type is right and the title is wrong, so the types were not changed:

| # | Product | SKU → parts (inventory titles) | Finding |
|---|---|---|---|
| D4 | 11346045010257 "3-flammige Pendelleuchte 21cmWandleuchte …" (Wandleuchten, 10 stock) | `CRSF100BM` ceiling/wall rose + `WSTR135BM` "E27 Wall Light Sconce Black Swan Neck Switch Holder" + `LSCY210BG` 21 cm curvy shade | 1-light swan-neck **wall light**. Type correct; "3-flammige Pendelleuchte" in the title is wrong. |
| D5 | 11346045305169 "Industrie-Lampenschirm Silber für Decke, Wand & Pendel" (Wandleuchten, 10 stock) | same combo with `LSCY210BS` silver | Complete **wall light**, not a loose shade. Type correct; title wrong. |
| D6 | 15637495415121 "Elegante Wohnzimmer Stehlampe im Ballon-Drahtkäfig-Design" (Lampenschirme, 0 stock) | `WCBNBM` balloon wire cage + `RPR44WH` reducer ring | **Shade only**, same as its siblings WCBNBC/WCBNCH/WCBNRR. Type correct; "Stehlampe" in the title is wrong. |

Next: title fixes proposed to Piranav; they need approval because they overwrite content.

## Phase 2: Step 10, D4–D6 titles corrected (2026-12-31, Piranav approved "ok")

| # | Product | Old title | New title | SEO title |
|---|---|---|---|---|
| D4 | 11346045010257 | 3-flammige Pendelleuchte 21cmWandleuchte Vintage Metall Schwarz E27 Kuppel | Vintage Schwanenhals Wandleuchte E27 Schwarz Gold – Ø 21 cm Kuppelschirm | old one repeated the wrong title → "Vintage Schwanenhals Wandleuchte E27 Schwarz Gold – Ø 21 cm \| Homin" |
| D5 | 11346045305169 | Industrie-Lampenschirm Silber für Decke, Wand & Pendel | Vintage Schwanenhals Wandleuchte E27 Silber – Ø 21 cm Kuppelschirm | → "Vintage Schwanenhals Wandleuchte E27 Silber – Ø 21 cm \| Homin" |
| D6 | 15637495415121 | Elegante Wohnzimmer Stehlampe im Ballon-Drahtkäfig-Design | Ballon Drahtkäfig Lampenschirm Metall Schwarz | unchanged (already "Industrieller Ballonkäfig-Lampenschirm aus schwarzem Draht") |

- All `productUpdate` calls returned `userErrors: []`.
- Handles (URLs) are unchanged, so no redirects are needed.
- Product types were not changed: the SKU check in step 9 found them correct.
- Rollback: set the old titles and SEO titles from this table.
- Not changed: the D4/D5 descriptions may still describe a loose shade. Check them in a later content pass.

## Phase 2: Step 7b, flyout fix corrected (2026-12-31, Piranav: "does not work yet")

**Reproduced:** headless Chrome over CDP with real `Input.dispatchMouseEvent` hover, at 1440 and 1100 px. The `li` matched `:hover`, but the flyout stayed `opacity:0; visibility:hidden`.

**Root cause:** a bug that was already in `assets/custom-inner-demo.css`. The `@media (max-width: 576px) {` block opened at line 254 was never closed. The step-7 rule was appended after it, so it sat inside a phone-only media query and never applied on desktop. The browser's matched-rules list showed only the base.min.css hide rule.

**Fix (theme commit 8e67c74, committed before the push):**
- Added the missing `}` right after the `:root { --grey-color }` block. The rules inside the 576 px block keep their behaviour.
- Changed the flyout rule breakpoint from 1200 px to **1025 px**, the theme's own desktop-menu breakpoint in base.min.css.
- Brace balance is now 0.
- Pushed with `shopify theme push --only assets/custom-inner-demo.css --allow-live --nodelete`. Success.

**Proof:**
1. The rule was injected into the live page first: flyouts visible at 1440 and 1100 px.
2. After the push, the live site with no injection: flyouts visible (`opacity 1, visibility visible`) at **1440 / 1366 / 1100 px**, for Transformatoren › Normale (5V/12V/24V) and Leuchten › Pendelleuchten (5 sub-links).
3. Screenshots and the test script are in `evidence/piranav/homingmbh-menu-flyout-2026-12-31/`.

**Side observation, not changed:**
- At 1366 px the header nav wraps onto a second line: "Alle Kategorien" drops below and "Steampunk" is not visible.
- In the Transformatoren dropdown, the "IP67-wasserdichte Transformatoren" label runs under its chevron.

## Phase 2: Step 11, header layout fixes (2026-12-31, Piranav: "ok fix")

**1. Top menu wrapped to 2 lines on laptops.**
- At 1366 px the centre column was 743 px wide, but the 6 items needed 790 px: 15 px item padding from `--spacing-menu`, a 270 px (25%) "Alle Kategorien" column and a 248 px "Zuletzt angesehene Produkte" column. "Steampunk" dropped to row 2. At 1280 and 1100 px, 2–3 items wrapped.
- Fix, in `assets/custom-inner-demo.css`:
  - 1025–1439 px: `.navigation.horizontal { --spacing-menu: 9px }` and `.col-header-left` fixed at 240 px.
  - 1025–1365 px: `.text-recently` hidden, so it shows the clock icon only. The link and its aria-label stay.

**2. "IP67-wasserdichte Transformatoren" ran under its ">" arrow.**
- Fix: dropdown level-1 links get `padding-right: 36px` (≥1025 px), so the dropdown widens to fit the label.

**Process:**
1. Pulled the live file first; there was no drift.
2. Tested each change by injecting it in headless Chrome before writing it.
3. Committed (theme commit 19de2ce) before the push (Rule 2).
4. Ran `shopify theme push --only assets/custom-inner-demo.css --allow-live --nodelete`. Success.

**Live check (no injection):**
- All 6 items are on one line at **1100 / 1280 / 1366 / 1440 / 1920 px**. Before the fix, it wrapped at 1100, 1280 and 1366.
- Flyouts still open at 1280 and 1440 (opacity 1, visible).
- Screenshots are in `evidence/piranav/homingmbh-menu-flyout-2026-12-31/`.

**Not covered:** 1025–1099 px may still wrap one item (seen in the injected test at 1025).

**Rollback:** remove the 2 appended blocks and push the file again.

## Phase 2: Step 12, Wandleuchten + Lampenschirme sub-collections live (2026-12-31, Piranav approved "ok")

**Plan:** `reports/homingmbh/homingmbh-wandleuchten-lampenschirme-subcategory-list-2026-12-31.md`.
- Classifier: `reports/homingmbh/classify_wall_shade_sku-2026-12-31.py`.
- Decisions: curve-arm (`WSWH`/`WSCH`) is **not** tagged Schwanenhals; Zubehör sits in the Lampenschirme dropdown.
- The prompt was saved first, in `prompts/shopify/homingmbh-product-collection-organisation-audit.md` ("Use 2026-12-31: Wandleuchten + Lampenschirme").

**Writes (all with `userErrors: []`):**
- 226 products: `tagsAdd` (234 tag adds) in 4 aliased batches (60/60/60/46).
- 3 × `collectionCreate` (rule: tag AND stock > 0) + 3 × `publishablePublish`:
  - Verstellbare Wandleuchten 704620626257 (`wandleuchten-verstellbar`)
  - Stoff-Lampenschirme 704620659025 (`lampenschirme-stoff`)
  - Lampenschirm-Zubehör 704620691793 (`lampenschirm-zubehoer`)
- The existing Schwanenhals-, Käfig-Wandleuchten, Metall- and Drahtkäfig-Lampenschirme collections were checked: already published.
- `menuUpdate` menu-leuchten: Wandleuchten (item 953933300049) gets 3 children: Schwanenhals, Verstellbar, Käfig. Other items were kept.
  - Note: I sent the Kronleuchter item with a guessed ID. Shopify accepted it and the menu still has exactly 1 Kronleuchter item (959531483473), so there was no impact.
- `menuCreate` `menu-lampenschirme` (Menu/358613614929): Metall, Drahtkäfig, Stoff, Zubehör.
- Theme `config/settings_data.json`: blocks `hm-lampenschirme` and `vm-05` changed from `single_link` to `dropdown` with `menu: menu-lampenschirme`.
  - The live file was pulled first; there was no drift.
  - Committed as 18ac7fc before the push.
  - `shopify theme push --only config/settings_data.json --allow-live --nodelete`: success.

**Admin tag counts (all equal the plan):**

| Tag | Count |
|---|---|
| wand-schwanenhals | 22 |
| wand-verstellbar | 39 |
| wand-kafig | 10 |
| wand-aussen | 1 |
| wand-holz | 1 |
| shade-metall | 69 |
| shade-drahtkafig | 71 |
| shade-stoff | 14 |
| shade-zubehoer | 5 |
| shade-glas | 2 |

**Live storefront (in stock):**

| Collection | Live |
|---|---|
| Schwanenhals | 22 |
| Verstellbar | 39 |
| Käfig | 10 |
| Außen | 1 |
| Holz | 1 |
| Metall | 67 |
| Drahtkäfig | 63 |
| Stoff | 13 |
| Zubehör | 5 |
| Glas | 1 |
| Käfig-Lampenschirme (duplicate, left empty) | 0 |

- Each of the 7 new menu links appears 2× on `/collections/leuchten`.
- Real-hover CDP test at 1366 px:
  - Leuchten › Wandleuchten flyout is visible.
  - The Lampenschirme dropdown opens with 4 links.
- The header stays on one line at 1100 / 1280 / 1366 / 1440 px.
- Screenshots are in `evidence/piranav/homingmbh-menu-flyout-2026-12-31/`.

**Rollback:**
- Run `tagsRemove` per `wall_shade_tags.json`, or by tag query.
- Delete the 3 new collections.
- Run `menuUpdate` with Wandleuchten without children.
- Delete `menu-lampenschirme`.
- Revert 18ac7fc and push `settings_data.json`.

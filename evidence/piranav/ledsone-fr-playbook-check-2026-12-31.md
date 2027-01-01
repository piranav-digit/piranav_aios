# LED Sone FR — playbook check (read-only) — 2026-12-31

Playbook: `docs/shopify/store-redesign-and-collections-playbook.md`. Piranav: "from my aios playbook check" (after switching the Shopify connector to LED Sone FR). No store or theme change made.

## 0. Before you start
| Check | Result |
|---|---|
| Store | LED Sone FR, ledsone.fr, `jedsz8-km.myshopify.com`, Basic plan, EUR, Europe/Paris; country setting "United Kingdom" |
| Live theme | `mega-store 1.0` #129671528523 (MAIN), updated 2026-12-31 05:44 UTC |
| Old theme copies | 10 unpublished (Dawn + 9 mega-store copies/backups, last touched 2026-09-15) |
| Local copy | `shopify_projects/ledsone-fr-theme/` — Umino 2.4.0 (same version as Homingmbh), 370 files, last commit 54712ba 2026-09-07, 1 uncommitted file (`snippets/pk-discount-banner.liquid`) |
| Source-map row | Missing for the FR theme |
| Theme architecture doc | Missing (`docs/shopify/` has UK, DE, electricalsone only) |
| Shopify CLI access | **Blocked** — CLI logged in with an account that has no access to `jedsz8-km` ("you don't have access to this dev store"). Live-vs-local comparison not run. Fix: `shopify auth logout`, log in with the FR-store account |

## 2. Filters (live `/collections/lampes-suspendues`)
- Only **Availability** and **Price** (Search & Discovery defaults); no product type / colour filter.
- Sidebar headings in English on the French store: "Category", "Availability".

## 3. Collections — in-stock rule (variant inventory > 0)
68 collections read via Admin GraphQL.
| Group | Count | Collections |
|---|---|---|
| Have the rule | 19 | lumiere-daraignee, applique-murale, eclairage-de-table, abat-jour, plafonniers, cage-metallique, support-de-lampe, ampoule-led, tous-les-produits, suspension-rotin, produits-les-plus-vendus, offres-du-nouvel-an-2026, promotion-hebdomadaire, nouveautes-derniers-produits-arrives, eclairage-led, illuminez-votre-interieur, luminaires-en-corde-de-chanvre, offres-de-noel, soldes-du-nouvel-an-2027 |
| Match ALL, rule can be added | 36 | transformateurs-led + 5v / 12-v / 24v / ip20 / ip67 / ip45, transformateur-de-courant-constant, ampoules-e27 / b22 / e14, decor-led, panneaux-led, modules-led, cables + 4 cable sub-collections, rosaces-de-plafond, supports-de-rosace-de-plafond, anneau-dombrage, connecteurs-de-fils-boite-de-jonction, interrupteurs-et-prises, eclairage-des-conduits, lumieres-de-conduit-metal, eclairage-de-plug-in, eclairage-dombre-a-motif, eclairage-de-la-chambre, luminaire-salon, appliques-murales-dexterieur, vente-en-liquidation, offres-speciales, horloge, rideau-de-douche, tapis-de-sol |
| Match ANY — rule can NOT simply be added | 7 | lampes-suspendues (251), lumieres-led-dinterieur (365), ajustement-facile (164), conduit-metallique (101), eclairage-de-cuisine (43), eclairage-de-tuyaux (21), crochets-et-anneaux (17) |
| Manual (no rules) | 6 | frontpage, meilleure-vente, produits-tendance, luminaires-tendance, livraison-gratuite, clients-achetent |

Other points:
- `livraison-gratuite` (handle = "free delivery") is titled "Lampes Suspendues Modernes & Vintage" — handle and title do not match.
- Seasonal collections still live: Offres de Noël, Offres du Nouvel An 2026, Soldes du Nouvel An 2027.
- Non-lighting collections: Horloge, Rideau de douche, Tapis de sol (menu "Appareils électroménagers").

## 3. Menus
- 7 header menus (Lumières, Ajustement facile, Transformateurs LED, Indice IP, Ampoule LED, Appareils électroménagers, éclairage des conduits) + Footer Content.
- 4 menu links use the full `https://jedsz8-km.myshopify.com/...` address (Lumières → Lampes suspendues, Lumière d'araignée); others mix `https://ledsone.fr/...` and relative links. Should all be relative/collection links.
- Menu labels in lowercase / mixed: "connecteurs de fils-boîte de jonction", "supports de plafond", "éclairage des conduits", leading spaces in " Rosaces de plafond", " Anneau d'ombrage".
- Not in any menu: Transformateur de courant constant (linked in theme blocks), Modules LED, Éclairage de plug-in, Câbles parent (cable sub-collections are linked in theme blocks on the homepage).

## Next (needs Piranav decisions)
1. Fix CLI login → full live-vs-local theme comparison + snapshot commit.
2. Add source-map row + FR theme architecture doc.
3. In-stock rule on the 36 ALL collections (yes needed); approach for the 7 ANY collections.
4. Filters in Search & Discovery: product type + colour (grouping list first); translate sidebar headings.
5. Menu clean-up: relative links, label case/spaces, missing collections.
6. Homepage redesign step by step (same Umino 2.4.0 as Homingmbh — the Homingmbh CSS blocks can be reused after selector check).


## Step 1 done — fresh theme download (Piranav: "not consider local theme, fresh download and work with that"; option A login)
- CLI: `shopify auth logout` (all accounts); Piranav logged in with the FR-store email; `shopify theme list --store jedsz8-km.myshopify.com` shows `mega-store 1.0 [live]`.
- Backup of the never-committed local change: `evidence/piranav/ledsone-fr-theme-fresh-download-2026-12-31/pk-discount-banner.liquid.uncommitted-local-backup` (9 insertions, 3 deletions vs the Sep commit).
- Full pull of #129671528523 (372 files) replaced `shopify_projects/ledsone-fr-theme/` (old Sep files removed; old version stays in git history). Before: 74 files differed from live. After: 0 differences (content comparison). Commit 837f84a.
- Git change: 123 files: 115 modified, 5 added (assets/product-b2b.css + .js, sections/category-grid, sections/main-product-b2b, templates/product.b2b.json), 3 removed (sections/product-offer-cards, special-deals-section, todays-deals).
- Note: the CLI is now on the FR account; Homingmbh needs logout/login again (or Theme Access passwords).

## Step 2 done — menu links & labels (Piranav: "Fix the menu links and labels" → asked "are you sure problem 1?" → "ok")
Prompt: `prompts/shopify/shopify-menu-links-labels-cleanup.md`.

**Live check before change (correction of my first claim):** the 2 myshopify links appeared twice each in the live homepage HTML, but `https://jedsz8-km.myshopify.com/collections/lampes-suspendues` returns **301 → https://ledsone.fr/collections/lampes-suspendues**. So customers were never left on the internal address; impact was an extra redirect + off-domain internal link. The 4 hand-typed `https://ledsone.fr/...` links work and were left as they are (Piranav approved only the 2 + labels).

**Applied** (`menuUpdate`, full item lists, every item ID and order kept, handles unchanged; all 5 returned `userErrors: []`):
| Menu (handle) | Item ID | Before | After |
|---|---|---|---|
| lumi-res | 468058898507 | Lampes suspendues — HTTP `https://jedsz8-km.myshopify.com/collections/lampes-suspendues` | COLLECTION 280214929483 (`/collections/lampes-suspendues`) |
| lumi-res | 468058931275 | Lumière d'araignée — HTTP `https://jedsz8-km.myshopify.com/collections/lumiere-daraignee` | COLLECTION 280198905931 (`/collections/lumiere-daraignee`) |
| ajustement-facile | 469516222539 | " Rosaces de plafond" | Rosaces de plafond |
| ajustement-facile | 469603057739 | " Anneau d'ombrage" | Anneau d'ombrage |
| ajustement-facile | 472773886027 | connecteurs de fils-boîte de jonction | Connecteurs et boîtes de jonction |
| ajustement-facile | 515314221131 | supports de plafond | Supports de plafond (link unchanged) |
| indice-ip | 468267958347 | "IP45 Transformateur LED " | IP45 Transformateur LED |
| clairage-des-conduits (menu title) | Menu 201273868363 | éclairage des conduits | Éclairage des conduits |
| clairage-des-conduits | 475635318859 | éclairage des conduits | Éclairage des conduits |
| footer-content | 467888013387 | politique de confidentialité | Politique de confidentialité |
| footer-content | 495397470283 | installation du produit | Installation du produit |

**Verified:** re-read menus → all titles/types as above. Live homepage `https://ledsone.fr/`: myshopify collection links 2+2 → **0**; new labels each found 1×; old lowercase labels 0×.

**Not done (separate decisions):** main menu Home/Catalog (English), Transformateurs LED "12 V Transformateur" wording, 4 collections not in any menu (Modules LED, Éclairage de plug-in, Câbles, Transformateur de courant constant).

## Step 3 done — in-stock rule on 36 collections (Piranav: "Add the in-stock rule to the 36 collections")
Prompt: `prompts/shopify/shopify-collection-in-stock-rule.md`.

**Impact check before writing** (per-product `totalInventory` / `tracksInventory`; note: `productsCount(query:"collection_id:X AND inventory_total:>0")` is NOT usable — Shopify warns the two filters are mutually exclusive and returns 0):
- All products in all 36 collections track inventory (no untracked products hidden by mistake).
- No collection becomes empty. All 36 confirmed `matchType: ALL` before writing.

**Applied:** `collectionUpdate(collection:{id, sourcesToUpdate:[{condition:{id:<CollectionConditionsSource>, inclusion:{conditionsToCreate:[{variantInventory:{relation:GREATER_THAN, value:0}}]}}}]})` — tested on modules-led first, then the other 35 in one request; all `userErrors: []`.

| Collection | Before | After |
|---|---|---|
| transformateurs-led | 68 | 57 |
| 5v-transformateurs-led | 8 | 7 |
| 12-v-transformateur | 20 | 14 |
| 24v-transformateurs-led | 17 | 16 |
| ip20-transformateurs-led | 20 | 17 |
| ip67-transformateur-led | 22 | 19 |
| ip45transformateur-led | 5 | 2 |
| transformateur-de-courant-constant | 19 | 17 |
| ampoules-e27 | 32 | 28 |
| ampoules-b22 | 22 | 14 |
| ampoules-e14 | 10 | 7 |
| decor-led | 9 | 8 |
| panneaux-led | 10 | 3 |
| modules-led | 6 | 5 |
| cables | 89 | 86 |
| cable-rond-a-2-conducteurs | 21 | 21 |
| cable-rond-a-3-conducteurs | 20 | 18 |
| cable-torsade-a-2-conducteurs | 23 | 23 |
| cable-torsade-a-3-conducteurs | 24 | 23 |
| rosaces-de-plafond | 33 | 32 |
| supports-de-rosace-de-plafond | 18 | 17 |
| anneau-dombrage | 3 | 3 |
| connecteurs-de-fils-boite-de-jonction | 15 | 14 |
| interrupteurs-et-prises | 4 | 4 |
| eclairage-des-conduits | 62 | 46 |
| lumieres-de-conduit-metal | 30 | 9 |
| eclairage-de-plug-in | 6 | 6 |
| eclairage-dombre-a-motif | 4 | 3 |
| eclairage-de-la-chambre | 6 | 5 |
| luminaire-salon | 8 | 6 |
| appliques-murales-dexterieur | 9 | 9 |
| vente-en-liquidation | 90 | 84 |
| offres-speciales | 4 | 4 |
| horloge | 7 | 5 |
| rideau-de-douche | 4 | 1 |
| tapis-de-sol | 3 | 2 |

**Verified:** re-read all 68 collections — all 55 ALL-match smart collections now carry the variant-inventory rule; matchType unchanged; 7 ANY + 6 manual untouched. Live storefront `products.json`: lumieres-de-conduit-metal 9, panneaux-led 3, rideau-de-douche 1, transformateurs-led 57, cables 83 (published only) — sold-out products shown: 0 in each.

**To watch:** Lumières de conduit 30 → 9 and Panneaux LED 10 → 3 — many out-of-stock products; Rideau de douche shows 1 product. Products reappear automatically when restocked.

## Step 4 done — collections missing from menus (Piranav: "Add the 4 collections that are in no menu")
**Correction of the Step 0 audit:** the header is the theme's `horizontal-menu` mega menu (`config/settings_data.json`, not `header-group.json`, which is empty). It mixes menus with theme blocks:
- **Câbles** — already a top-level header item (`menu_item` "Câbles", url `shopify://collections/cables`) with the 4 cable sub-collections as tiles → not missing.
- **Transformateur de courant constant** — already a collection tile in the Transformateurs LED mega menu → not missing.
- Only **Modules LED** and **Éclairage de plug-in** were really unreachable from the header.

**Applied** (`menuUpdate`, full lists, existing IDs/order kept, new item appended; userErrors []):
- `ampoule-led` (Menu 198331236427, header dropdown "Ampoule LED"): + **Modules LED** → COLLECTION 295564279883.
- `lumi-res` (Menu 198184337483, header mega menu "Lumières"): + **Éclairage de plug-in** → COLLECTION 280665030731.

**Verified live** (`https://ledsone.fr/`): `collections/modules-led` 1 link, `collections/eclairage-de-plug-in` 2 links, `/collections/cables` header link 1, `transformateur-de-courant-constant` 4 links.

Lesson for the playbook: on Umino/mega-store, audit the header from `horizontal-menu` blocks in `config/settings_data.json` (or header-group) — menus alone do not show what customers see.

## Step 5 done — homepage redesign: glass header + glass footer (Piranav: "Homepage redesign here header and the footer glass")
Prompt: `prompts/shopify/homingmbh-homepage-umino-redesign.md` (new "Reuse on another Umino store" section).

**Port check (live DOM, headless Chrome):** same Umino structure as Homingmbh — `header.page-header`, `#sticky-header`, `.header-container`, `.middle-bottom`, scroll class `header_scroll_down`; `--btn-primary-bg` #0d53bb. Difference: footer inner box is `.bls__footer-middle > .container` (Homingmbh: `.container-fluid`) → selector adapted. CSS injected on the live page first (no write); header menu items identical with/without CSS ("Offres" and "Appareils électroménagers" are hidden by the theme already — pre-existing, not caused by this).

**Change:** `shopify_projects/ledsone-fr-theme/assets/custom-inner-demo.css` — 3 marked blocks appended (`/* === LEDSone FR: ... — 2026-12-31 (ported from Homingmbh) === */`): `:root{--hm-glow}`, frosted-glass header (top + sticky, blur on `::before`), glass footer card. Commit 20b88a3, pushed `--only assets/custom-inner-demo.css --allow-live --nodelete` (success).

**Problem found after push:** live desktop showed no change, although the served CSS contained the blocks. Cause (pre-existing): `@media (max-width: 576px) {` at line 254 was never closed → every rule after it applied on phones only. Fix: added the missing `}` right before the new blocks (old phone-only rules keep the same behaviour; file brace depth now 0). Commit e2ab789, pushed (success).

**Verified live (no injection):**
| Check | Result |
|---|---|
| Homepage 1366 top of page | header `position:relative`, `::before` rgba(255,255,255,.55), `blur(14px) saturate(1.4)` |
| Homepage 1366 scrolled 1500px | header `position:fixed`, `::before` rgba(255,255,255,.78) |
| /collections/lampes-suspendues 1366 | same glass header + footer card (blur 18px, radius 28px) |
| Footer 1920 | card 248–1658 (centred), no horizontal scroll caused (scrollWidth 1905 = scrollbar) |
| Footer 390 | card 12–378 |
| Mobile 390 menu panel | opens 390×900 |

Screenshots: `evidence/piranav/ledsone-fr-glass-2026-12-31/` (header-top-1366/390, footer-1366/390 = injected test; live-header-top-1366, live-header-sticky-1366, live-footer-1920, live-footer-390 = live).

## Step 6 — analysed, NOT applied (Piranav: "set layout with 1600px like homin header and everything" → clarified with screenshots → "not yet, done today")
- Piranav meant the **boxed/centred layout**, not a bigger number. Live at 1920: both stores use `general_layout` Default (`--body-custom-width-container` 1260px, fluid 1410px); Homingmbh's saved `custom_width_bd` 1600 is inactive.
- Real differences: (1) global theme setting `container` (Theme settings → General → Layout, used in `snippets/header.liquid` line 6) = `full-width` on FR vs `container-fluid` on Homingmbh → FR header row spans 0–1905 (logo at 30px) vs Homingmbh 218–1688 (logo at 248px). (2) FR hero is the custom `responsive-banner` section (`responsive_banner_DWqtVz`), whose `full_width` checkbox has no CSS effect → always edge to edge; Homingmbh uses a `slideshow` with container-fluid, padding-top 30, rounded.
- Preview (injected CSS only, nothing written): `evidence/piranav/ledsone-fr-glass-2026-12-31/preview-boxed-1920.png`. Preview CSS: header `.full-width.d-flex.align-items-center` max-width fluid+gutter; `.template-index [id*="__responsive_banner_"]` padding 30px gutter 0, inner `[class^="banner-"]` max-width var(--bls-container-fluid-width), radius 22 (mobile 12px / 16).
- **Proposed next session (needs yes):** pull fresh `config/settings_data.json`, set `container` → `container-fluid` only, push `--only config/settings_data.json`; append boxed-banner CSS block to `custom-inner-demo.css`; verify 1920/1366/390.

## Step 6 done — boxed layout like Homingmbh (2027-01-01; Piranav: "ok do it" after plain explanation of risks)
- Fresh pull of `config/settings_data.json` showed 2 live editor changes since 2026-12-31 (desktop logo → `Gemini_Generated_Image_0702659c341c99a5.png`, `custom_width_bd` 1400 → 1600, inactive) → kept, committed as snapshot f4e462a.
- Change (commit d426e89, pushed `--only config/settings_data.json --only assets/custom-inner-demo.css --allow-live --nodelete`, success):
  - `settings_data.json` top-level `"container": "full-width"` → `"container-fluid"` (exactly 1 line; JSON compared: everything else identical; the 2nd occurrence inside `sections` untouched).
  - `custom-inner-demo.css` block "LEDSone FR homepage: boxed hero banner" — `.template-index [id*="__responsive_banner_"]` padding 30px/gutter (mobile 12px), inner `[class^="banner-"]` max-width `var(--bls-container-fluid-width)` radius 22px (mobile 16px). Brace depth 0.

**Verified live:**
| Check | Result |
|---|---|
| 1920 homepage | logo 248–393, cart →1658, banner 248–1658, radius 22px — identical to Homingmbh (logo 248, cart 1658) |
| 1366 homepage | logo 30, banner 30–1321 (unchanged look on laptop) |
| 390 homepage | banner 12–378, radius 16px |
| 1920 scrolled | sticky glass header fixed, logo 248 |
| /collections/plafonniers 1920 | logo 248, no horizontal scroll |
| Mega menu hover (real mouse) 1920 | Lumières panel opens, content aligned at 248; Transformateurs LED panel opens correctly |
| Mobile 390 menu | opens 390×900 |
Screenshots: `evidence/piranav/ledsone-fr-glass-2026-12-31/live-boxed-1920.png`, `live-boxed-1366.png`, `live-boxed-390.png`, `live-boxed-megamenu-lumieres-1920.png`, `live-boxed-megamenu-trafo-1920.png`.
Undo: set Theme settings → General → Layout back to Full width; delete the boxed-banner CSS block.

## Step 7 done — glass sticky add-to-cart bar (2027-01-01; Piranav: "now the sticky add to cart also want to glass")
- Element: `.bls__sticky-addcart` (`snippets/product-sticky.liquid`), fixed bottom, white from colour scheme, z-index 4. Desktop shows it after real scrolling (tested with mouse-wheel events; `window.scrollTo` does not trigger it).
- CSS block "LEDSone FR: frosted-glass sticky add-to-cart bar" in `custom-inner-demo.css`: bar transparent + `::before` rgba(255,255,255,.72) `blur(16px) saturate(1.4)`, top highlight border + soft upward shadow, fallback .97.
- **Found (pre-existing):** the product-comparison table's sticky column `th.pcp-sticky.pcp-feat-col` (z 4, later in the DOM) covered the left of the bar (product picture + start of title).
  - 1st fix (commit 73b23de): bar z-index 8 → the bar then covered the bottom of the **mini-cart drawer**, because the drawer sits inside `.header-container` (stacking context z 5). Caught in verification.
  - Final fix (commit 98e98b5): bar stays z 4; `.pcp-sticky{z-index:3}` (all sticky cells are in the same left column, stacked vertically → no overlap between them).

**Verified live** (`/products/plafonnier-semi-encastre-style-ancien`):
| Check | Result |
|---|---|
| 1366 bar glass | `::before` .72, blur 16px; picture, title, price visible over the comparison table |
| 1366 mini-cart open | drawer covers the bar (correct) |
| 390 bar glass | blur applied, page text visible blurred behind |
Screenshots: `evidence/piranav/ledsone-fr-glass-2026-12-31/atc-before-1366.png`, `atc-glass-test-1366.png`, `live-atc-1366.png`, `live-atc-minicart-1366.png`, `live-atc-390.png` (cookie notice hidden in test browser only).
Noted, not changed: on mobile the chat bubble overlaps the right end of the "Ajouter au panier" button (pre-existing).

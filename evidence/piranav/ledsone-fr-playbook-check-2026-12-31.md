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

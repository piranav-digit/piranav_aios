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

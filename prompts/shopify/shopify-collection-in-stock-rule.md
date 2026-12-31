# Prompt — Add the in-stock rule to smart collections (any store)

**Created:** 2026-12-31 (first use: LED Sone FR, 36 collections)
**Category:** shopify / collections / implementation (approval-gated)

## Task
Add the condition "Inventory stock is greater than 0" (`variantInventory GREATER_THAN 0`) to smart collections so out-of-stock products are hidden from collection pages.

## Steps
1. **Read** all collections with their rule sets: `collections{ handle title productsCount sources{ ... on CollectionConditionsSource{ inclusion{ matchType conditions{...} } } } }`.
2. **Classify**: already has the rule / match ALL (rule can be added) / match ANY (adding the rule would ADD every in-stock product of the store — never add) / manual (rules don't apply).
3. **Impact check before writing**, per target collection: products total vs products with `totalInventory > 0`; count products with `tracksInventory: false` (they show 0 stock and would be HIDDEN even though they can be sold). Flag collections that would become empty or lose untracked products, and collections linked in menus/theme blocks.
4. **Report** in plain words and wait for a yes on the exact list (drop flagged ones unless approved).
5. **Apply** per collection with `collectionUpdate(collection:{id, sourcesToUpdate:[{condition:{id:<sourceId>, inclusion:{conditionsToCreate:[{variantInventory:{relation:GREATER_THAN, value:0}}]}}}]})` — look the input up in the schema first. Never touch match ANY collections.
6. **Verify**: re-read rules (rule present, matchType still ALL), poll storefront `/collections/<handle>/products.json` counts until they match the expected in-stock numbers (smart collections update asynchronously).
7. Evidence (before/after counts per collection), validation, closure.

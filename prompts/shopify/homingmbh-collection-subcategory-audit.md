# Prompt — Shopify collection + sub-collection organisation audit (and fix after approval)

Created: 2026-12-31 (from Piranav: "Textilkabel & Kabelzubehör check this collection with sub category collection and products right to organized or not")
Store example: Homingmbh (homingmbh.de). Reusable for any store/collection.

## Task
Audit one parent collection and its sub-collections and report whether every product is in the right place. Change nothing until the owner says yes.

## Steps
1. Read the parent collection's rule via Admin GraphQL (`collectionByIdentifier` → `sources { ... on CollectionConditionsSource { inclusion { matchType conditions } exclusion { ... } } }`; condition fields use `values`, not `value`).
2. List every product in the parent (handle, title, tags, productType, totalInventory).
3. Read each sub-collection's rule (usually a tag such as `cable-3r` + variant inventory > 0) and its count.
4. For each product without a sub-collection tag, decide the right one from title AND description (e.g. "3-Kern-Rundkabel", "verdrillt" = twisted). Flag products that are not this category at all (e.g. a plug-in pendant inside cables) and name the existing collection they belong to; check that collection's other products and product type first.
5. Check the menus (`menus { items { items } }`) and the live header DOM (top menu, vertical "Alle Kategorien", mobile) to confirm the sub-collections are linked everywhere.
6. Report: rule summary, sub-collection table, missing-tag table (stock + target), wrong-category products, menu gaps, smaller points (in-stock rule missing, accessories without a sub-collection, empty collections).
7. Ask one yes/no question per change.

## Fixes (only after "yes")
- Tags: `tagsAdd` (add only). Verify with live `/collections/<handle>/products.json` counts; smart collections update a few seconds later — poll, do not assume.
- Product type: `productUpdate(product:{id, productType})`; verify `product.collections`.
- Exclusion on a parent: `collectionUpdate(collection:{id, sourcesToUpdate:[{condition:{id:<sourceId>, exclusion:{conditionsToCreate:[{productTag:{matchType:ANY, relation:TAGGED_WITH, values:[...]}}]}}}]})`.
- Menu children: `menuUpdate` takes the FULL item list — read the menu first and resend every existing item with its `id`; verify with a real mouse hover (CDP `Input.dispatchMouseEvent`).
- Never add "inventory > 0" to a collection whose matchType is ANY (it would add every in-stock product).

## Output
Evidence appended to the store's existing collection evidence file (no duplicate file), commit, closure row.

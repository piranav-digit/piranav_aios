# Prompt: Shopify Product → Collection Organisation Audit (approval-gated)

**Category:** shopify / discovery → implementation
**Pattern Name:** `homingmbh-product-collection-organisation-audit`
**First used:** 2026-12-31 — Homingmbh DE (homingmbh.de, `1vwdeh-v6.myshopify.com`)
**Original instruction (Piranav, casual):** "analysis the product and organize them and add the now created collection if not them suitable categories and create new collection and link with my live theme — first we need check then i verify and do the work"
**Builds on:** `prompts/discovery/homingmbh-shopify-product-list-discovery.md`, `prompts/discovery/homingmbh-shopify-collection-list-discovery.md`, `prompts/discovery/homingmbh-unmatched-product-analysis.md`, `prompts/shopify/homingmbh-shopify-collection-creation-and-product-tagging.md`, `prompts/shopify/homingmbh-shopify-menu-creation-graphql.md`

---

## Prompt

You are a senior Shopify merchandiser and developer working on the [STORE] store through the Admin GraphQL API, with the Shopify connector signed in to that store.

Analyse every product in the store, decide which collection each one belongs in, and produce a plan to (a) place products into the collections that already exist, (b) create new collections where no existing collection fits, and (c) link the collections into the **live** theme's navigation. Work in two phases. Phase 1 is read-only. Phase 2 runs only after the owner approves the Phase 1 report in writing.

### Phase 1 — Read-only analysis (no writes of any kind)

1. **Store check:** confirm the connected store (`shop { name myshopifyDomain }`). Stop if it is not [STORE].
2. **Products:** fetch all products, paginated 250 per page: id, title, handle, status, productType, vendor, tags, totalInventory, the SKU of the first variant, and the collections each product is in.
3. **Collections:** fetch all collections: id, title, handle, productsCount, smart rules (`ruleSet { appliedDisjunctively rules { column relation condition } }`), published status.
4. **Live theme:** find the theme with role MAIN. Read its header and menu settings to see which menus it renders (from `config/settings_data.json` and the header section). Then read those menus with the `menus` query.
5. **Classify every product** into one target category from its title, productType, tags and SKU prefix. Use German category names that fit the store.
6. **Gap analysis:**
   - Products that are in no collection, or only in the "Home page" collection.
   - Products whose productType does not match any collection rule (naming mismatch).
   - Collections with 0 products, and why they are empty (wrong type, all DRAFT, all out of stock, or a tag nobody has).
   - Product groups of 5 or more ACTIVE products with no suitable collection. These are candidates for a new collection.
   - Collections that exist but are not linked in the live theme menus.
7. **Proposal:** for each change, give: action (re-type / tag / add to existing / create new / link in menu), target, rule type (productType or tag, plus `variantInventory > 0` if the store uses it), affected product count with examples, and risk.
8. **Save** the report to `reports/[store]/[store]-product-collection-organisation-audit-[date].md` and the evidence to `evidence/piranav/`. Then stop and wait for approval.

### Phase 2 — Implementation (only after written approval, only the approved rows)

- Pre-flight: check that none of the new handles exist yet.
- Create collections with an aliased `collectionCreate` and publish them with `publishablePublish` to Online Store.
- Tag products in batches of 15 or fewer with `tagsAdd`, which never removes existing tags. Do not change productType unless that row was approved.
- Add the approved collections to the live theme's menu with `menuUpdate`. `menuUpdate` replaces the whole item list, so send the full existing item tree plus the new items. Re-read the menu and diff it before and after.
- Re-fetch the counts and confirm they match the report's expected numbers.

### Constraints

- Phase 1 performs no mutations at all.
- Do not delete, unpublish or rename existing collections or menus without explicit approval of that row.
- Never remove existing product tags. Never change prices, inventory, SKUs, descriptions or metafields.
- Do not edit theme files in Phase 2 unless the approval says so. Menu linking is done through Admin menus, not code.
- Never report success until Shopify returns zero `userErrors` and the re-fetched counts match.

### Expected output

- Phase 1: the report file, with a product→category table, a gap list and a numbered proposal table, plus an evidence file and a validation file.
- Phase 2: an evidence file with the mutation results, before and after counts, and the menu diff, plus a closure row.

## Use 2026-12-31: Deckenleuchten clean-up (Kronleuchter + cable products)

Reusable sub-task prompt:
> In the Homingmbh store, split chandeliers out of the ceiling-light collection and move pendant-cable products typed as ceiling lights to the pendant type.
> 1. Read the products of type "Deckenleuchten & Spinnenlampen" and decode their SKUs. Use `enc_map` / `inventory.products.sku_original` for ENC codes, and `inventory.products.title` for part meaning.
> 2. Treat as chandeliers the products whose shade part is `LSCA…` ("chandelier light"). Tag them `decke-kronleuchter`. Create the smart collection "Kronleuchter" (rule: tag AND variant stock > 0), publish it to the Online Store, and add the tag to the Deckenleuchten exclusion conditions.
> 3. Treat as pendants the products whose SKU contains a `PH…` pendant holder (a holder with cable), as opposed to `LH…`/`WS…` fittings mounted on the rose. Set their productType to "Pendelleuchten" and add pendant sub-tags (einzel / mehrflammig) from the pendant SKU classifier.
> 4. Add a "Kronleuchter" link to `menu-leuchten`, after Deckenleuchten. Keep all existing item IDs.
> 5. Verify Admin counts and live storefront counts. Record evidence, validation and closure.
> Constraints: plan first, write only after approval; `tagsAdd` only; no deletions.

## Use 2026-12-31: Wandleuchten + Lampenschirme sub-collections (SKU-based)

Reusable sub-task prompt:
> In the Homingmbh store, fill the empty tag-based Wandleuchten and Lampenschirme sub-collections from product SKUs.
> 1. Read the live storefront feeds `/collections/wandleuchten` and `/collections/lampenschirme`. Split combo SKUs on `+`, remove pack suffixes, and resolve ENC codes via `inventory.products.sku_original`. Get each part's meaning from `inventory.products.title`.
> 2. Tag rules (classifier `reports/homingmbh/classify_wall_shade_sku-2026-12-31.py`):
>    - `WSHR`/`WSNW`/`WSTR` swan neck → `wand-schwanenhals`. Curve-arm `WSWH`/`WSCH` stays excluded unless approved.
>    - `WSLS`/`WSST` or a title matching verstellbar/schwenk → `wand-verstellbar`.
>    - `WC…` → `wand-kafig` / `shade-drahtkafig`.
>    - metal `LS…` → `shade-metall`.
>    - `LSFC`/`TPFC`/`WCRT` → `shade-stoff`.
>    - `LSGLULSG`/`WCCYSP` → `shade-glas` / `wand-glas`.
>    - ring- or plate-only products (`SCRN`/`RPM`/`RPR`/`HRE`) → `shade-zubehoer`.
>    - titles matching holz / außen / IP → `wand-holz` / `wand-aussen`.
> 3. Create smart collections (tag AND stock > 0), publish them, and make sure the existing ones being linked are published.
> 4. Menus:
>    - `menu-leuchten` › Wandleuchten gets children Schwanenhals / Verstellbar / Käfig. Keep all existing item IDs.
>    - Create `menu-lampenschirme` (Metall, Drahtkäfig, Stoff, Zubehör).
>    - Switch the Lampenschirme header blocks in `settings_data.json` to `dropdown`. Pull live first and commit before `theme push`.
> 5. Verify Admin tag counts and live storefront counts, plus the menu links. Record evidence, validation and closure.
> Constraints: review list first; `tagsAdd` only; near-empty or duplicate collections stay unlinked.

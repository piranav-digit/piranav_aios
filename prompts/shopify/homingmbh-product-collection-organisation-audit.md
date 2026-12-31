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

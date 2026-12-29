# Evidence — LEDSone UK: `/pages/all-product-cat` size trim (Phase A) + `?ref=wholesale_trendy` removal

**Date:** 2026-12-29
**Source:** Piranav's Screaming Frog 24.3 (free) crawl of ledsone.co.uk
**Prompts:** `prompts/seo/shopify-catalogue-page-html-size-trim.md`, `prompts/seo/shopify-remove-internal-link-tracking-param.md`

---

## 1. SEO-REF-PARAM-2026-12-29-001: internal links with `?ref=wholesale_trendy`

**Screaming Frog:** "Canonicals: Non-Indexable Canonical" on `/collections/led-bulbs?ref=wholesale_trendy`, canonicalised to `/collections/led-bulbs`.

**Analysis:**
- The canonical itself was correct. The target was probably marked non-indexable because Shopify returned **HTTP 429** during the fast crawl (about 25 URLs/s). Claude's own fetch of `/collections/led-bulbs` also got 429 with `retry-after: 60` five times in a row; it returned 200 later.
- **Source of the link:** `sections/wholesale-trendy-discovery.liquid` (homepage), bottom-row cards: `href="{{ col.url }}?ref=wholesale_trendy"`. The live homepage had 3 such links: `ceiling-lights-for-flash-lights`, `led-bulbs`, `led-panels`.
- **Attribution check:** Shopify stores `?ref=` as `referralCode` on customer visits (seen in `Staff-requirements/api/data/salesuk-sajeepan-2026-06.json`). Section clicks are also tracked by `assets/homepage-tracker.js` (section `wholesale_trendy_discovery_frMkB7`). Piranav chose to remove the parameter.

**Fix:** Piranav edited the live theme in Shopify admin and changed it to `href="{{ col.url }}"`. Piranav confirmed it works. The local copy was updated to match the live theme.
**Note:** the Shopify CLI has no access to `ledsone.myshopify.com` with the current login (same blocker type as the FR store).

---

## 2. SEO-CAT-SIZE-2026-12-29-001: "Validation: HTML Document Over 2MB" on `/pages/all-product-cat`

**Template:** `templates/page.cat_universal.liquid` (confirmed by Piranav)

**Live analysis before the fix:**
- 9.45 MB uncompressed HTML, 4,110 `pl-card` variant cards, 4,111 images, 8,409 links, about 2 KB per card
- `data-collection` 1,665 KB (all collections of each product), `data-title` 1,150 KB (included **product tags**), whitespace 2,579 KB
- **Public leak:** 1,134 cards had internal staff tags in `data-title` (e.g. `DO NOT COPY`, `LBySonya`, `Dracarys`, `Vermax`, `LMS`)
- The page JS reads `data-collection` (category filter, 10 handles in `catalogue_handles`), `data-title` (search) and `data-color/size/bulb/watt/volt/type` (filters)
- Piranav confirmed that no one searches by tags

**Change (card loop only, lines 613–777 → new block):**
1. `prod_cats` keeps only handles in `catalogue_handles`
2. `product.tags` removed from `data-title` (both branches)
3. `{%- -%}` whitespace trimming and one-line card HTML. Classes, attributes, visible text, CSS and JS are unchanged.

Files: `evidence/seo/ledsone-uk-all-product-cat-size-trim-2026-12-29/`
- `page.cat_universal.before.liquid`, `page.cat_universal.after.liquid`, `card-loop-replacement.liquid`

Local diff: 33 insertions, 95 deletions. Liquid tag balance: for 21/21, if 28/28, unless 1/1, paginate 2/2, comment 7/7, case 1/1.
Pre-apply estimate (the changes simulated on the live HTML): 4.76 MB.

**Applied by:** Piranav, manually in the live theme code editor.

**Live verification (re-fetch after Piranav's save):**

| Check | Before | After |
|---|---|---|
| HTML size | 9.45 MB | **4.73 MB** |
| Cards | 4,110 | 4,110 |
| Non-catalogue handles in `data-collection` | 86,714 | 0 |
| Empty `data-collection` | 0 | 0 |
| Cards with internal tags | 1,134 | 0 |
| Compare-at prices | 2,011 | 2,011 |
| Filter JS present | yes | yes |

**Still over 2 MB.** Phase B (output about 100 cards, load the rest as compact JSON, search and filters on that data, on a duplicate theme) is needed to get under 2 MB.

---

## Session context
- Screaming Frog's crawl showed 70 and then 138 Client Error (4xx). These are probably 429s from the fast crawl speed. Recommend Max Threads 1 and Max URI/s 2, plus excluding `.*\?.*`, then re-crawling.
- Claude explained how a custom crawler could be built (5-part architecture, Phase 1–5) and its capacity, based on live sitemap counts: UK 24,265 URLs (about 6,066 per language × 4), DE 9,679 (about 3,226 × 3); about 7,200 pages/hour at a safe 2 pages/s. Not built: Piranav wants to fix the Screaming Frog findings first.

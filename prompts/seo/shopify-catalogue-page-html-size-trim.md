# Prompt — Shrink an oversized Shopify catalogue page (Phase A: trim card markup)

**Category:** seo / shopify theme
**Created:** 2026-12-29
**Trigger example:** Screaming Frog "Validation: HTML Document Over 2MB" on `ledsone.co.uk/pages/all-product-cat` (9.45 MB, 4,110 variant cards, template `templates/page.cat_universal.liquid`).

## Prompt

> The page [URL] uses template [TEMPLATE] and renders every variant as an `<article class="pl-card">` card, so the HTML is over Google's 2 MB limit. Do Phase A: trim the per-card markup without changing how the page looks or works.
>
> **Before editing:**
> 1. Measure the live page: total HTML size, card count, and KB used by `data-collection`, `data-title` and whitespace.
> 2. Read the page's filter/search JS and list every card attribute it reads (here: `data-collection` for the category filter, `data-title` for search, `data-color/size/bulb/watt/volt/type` for filters).
> 3. Confirm with Piranav that no one searches by internal product tags (confirmed 2026-12-29: no one does).
> 4. Pull the LIVE template (`shopify theme pull --store ledsone.myshopify.com --theme <LIVE_ID> --only templates/page.cat_universal.liquid`), or use code Piranav pastes. Never edit a stale local copy.
>
> **Changes (card loop only, both the multi-variant and single-variant branches):**
> - `data-collection`: output only handles that are in `catalogue_handles` (`{%- if catalogue_handles contains c.handle -%}`).
> - `data-title`: remove `{{ product.tags | join: ' ' }}`. Keep product title, variant title and product type. This also stops internal staff tags (e.g. `LBySonya`, `DO NOT COPY`) appearing in public HTML.
> - Whitespace: use `{%- -%}` trimming and compact the card HTML inside the loop. Keep one space between the price and compare-at spans.
> - Do not change classes, attribute names, the JS, filters, CSS or visible text.
>
> **Verify:** diff shown to Piranav → "go" → push `--only` the template → live re-fetch: card count unchanged (4,110), 0 product tags in `data-title`, `data-collection` values only from the 10 catalogue handles, HTML size before/after. Browser test: search, all 7 filters, category links, `?category=` links, Clear All, "No products found".
>
> **Expected:** about 9.45 MB → ~5 MB. Phase B (batch loading, target under 2 MB) is a separate task on a duplicate theme.

# Evidence — LEDSone UK /collections/dc-24v-transformer description cleanup

**Requirement ID:** SEO-COLL-DESC-2026-12-29-001
**Date:** 2026-12-29
**Store:** ledsone.co.uk
**URL:** https://ledsone.co.uk/collections/dc-24v-transformer
**Prompt:** `prompts/seo/shopify-blog-article-html-cleanup.md` (Collection descriptions extension)

## Trigger
Screaming Frog (free v24.3) reported "Meta Description: Outside <head>" for this collection. Piranav's view-source showed 2 matches for `name="description"`: 1/2 in `<head>` (the theme, `layout/theme.liquid` line 64) and 2/2 in `<body>`.

## Root cause
The collection description (Shopify admin, not the theme) held a full pasted HTML document. It contained:
- `<p>` blocks wrapping `<meta name="description">` (2 blocks) → renders in `<body>` through `sections/main-collection-heading.liquid` block type '2'
- a global `<style>` block (body Arial, margin 20px, …) that leaks into the theme
- the guide duplicated (2 × "Ultimate Guide to Choosing the Best DC 24V LED Transformers in the UK" H2)
- all 8 images with alt="rope pendant light"
- markdown asterisks (*higher*, *must*, *Is*, *preferred*, *just*, *can*)
- the last link going to the homepage with target="_blank"

## Action taken (Piranav, manually in Shopify admin)
- Both meta `<p>` blocks removed from the collection description. **DONE** (Piranav confirmed "done").
- Remaining items (style, duplicate guide, alt text, asterisks, last link): recommended. Claude offered a cleaned, merged version (keep Guide 2, merge Guide 1's unique points). **Not yet accepted.**

## Live verification
- Claude fetch: HTTP 429 and then HTTP 403 bot challenge (10 retries × 2 min, all blocked). No usable result from automated checks.
- Piranav's view-source counts: **PENDING**.

## Related Screaming Frog finding (same session)
The crawl's "Internal Client Error (4xx)" list = 141 URLs, every row `429 Too Many Requests` (false positives caused by rate limiting). Guidance given: wait 1–2 h, Max Threads 1, Limit URL/s 1–2, Re-Spider the 4xx list. Also still open: 1 × 5xx URL (not yet identified) and 5 × Missing Alt Text (low priority).

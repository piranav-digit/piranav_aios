# Prompt — Remove a tracking parameter from internal theme links (Shopify)

**Category:** seo / shopify theme
**Created:** 2026-12-29
**Trigger example:** Screaming Frog "Canonicals: Non-Indexable Canonical" or "Canonicalised" on a URL like `/collections/led-bulbs?ref=wholesale_trendy`, meaning an internal link carries a tracking parameter.

## Prompt

> On [STORE], Screaming Frog found the internal URL `[URL?param=value]`, which canonicalises to the clean URL. Remove the tracking parameter from the internal link at its source.
>
> 1. **Find the source:** grep the local theme for the parameter (`ref=`, `utm_`, etc.) and confirm it in Screaming Frog → URL → Inlinks. Menus and blog content live in Shopify admin, not theme files; check those if the grep finds nothing.
> 2. **Check who uses the parameter before removing it.** Shopify stores `?ref=` as the "referral code" on customer visits and orders; check sales data and trackers (e.g. `assets/homepage-tracker.js`). Get Piranav's decision if attribution would be lost.
> 3. **Pull the LIVE file first** (`shopify theme pull --store X --theme LIVE_ID --only <file>`). The local copy may be stale. Edit only the pulled live version.
> 4. Make the minimal change (e.g. `href="{{ col.url }}?ref=x"` → `href="{{ col.url }}"`), show the diff, wait for Piranav's "go".
> 5. Push with `--only <file>` to the confirmed theme ID, pull back and diff to verify, then fetch the live page and confirm 0 occurrences of the parameter in the HTML.
>
> **Output:** diff, push/verify log, live HTML check, evidence + validation + closure.

## Notes
- The SEO impact of a canonicalised internal parameter URL is low (canonical consolidates signals), but it wastes crawl budget and Screaming Frog's 500-URL free limit.
- A "Non-Indexable Canonical" on the clean target can be a false result from crawl rate-limiting (HTTP 429). Verify the target's status before treating it as broken.

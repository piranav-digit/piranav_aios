# electricalsone.co.uk — Live Website Analysis

**Date:** 2026-12-30 · **Requirement ID:** ES-SITE-ANALYSIS-2026-12-30-001
**Prompt:** `prompts/seo/electricalsone-live-website-analysis.md`
**Evidence:** `evidence/audits/electricalsone-website-analysis-2026-12-30.md`
**Method:** Read-only public HTTP GET of 30 URLs (homepage, 8 collections, 9 products, policies, contact/about, blog, search, 404, 8 sitemap "pages"), robots.txt, sitemap index + 5 child sitemaps, theme file `templates/robots.txt.liquid` (local copy).
**Not tested:** Lighthouse / CrUX (PageSpeed API daily quota exhausted), GSC, GA4, Shopify admin, checkout, real mobile device rendering.

---

## 1. Executive summary

**Score: 58 / 100 (AMBER).**

The basics are good: HTTPS, www/http → https 301 redirects, correct canonicals (including `/collections/x/products/y` → `/products/y`), a single H1 on most pages, Product + Offer + BreadcrumbList + FAQPage schema, WebP images with alt text, and no render-blocking scripts in `<head>`.

Five problems hold the site back:

1. **robots.txt is broken.** It is 2,459 lines long but has only 32 unique rules: every rule is repeated up to 87 times, and one line is malformed. A theme-code bug causes this.
2. **Index bloat.** XML feed pages, test pages (`transformersss`, `all-prodcuts`), promo collections and duplicate collections are all in the sitemap and indexable.
3. **Heavy pages.** Collection HTML is 1.2–1.8 MB, and every image is lazy-loaded, including the ones above the fold.
4. **Trust and conversion gaps.** Prices are shown "EXCL .VAT" in red `<FONT>` tags. The homepage has no delivery, returns or reviews messaging. PDPs show "Available!!!" and "Only 800 items in stock!".
5. **Product data quality.** Titles contain internal codes (`~1838`, `~1710`) and typos (`Vinatge`, `Fiting`, `Conner`), and casing is inconsistent.

---

## 2. Scorecard

| Category | Weight | Score | Main reason |
|---|---|---|---|
| Crawlability & indexability | 15 | 8 | robots.txt duplication + malformed rule; feed/test pages in sitemap |
| On-page SEO | 15 | 9 | Homepage meta 324 chars; codes/typos in titles; H1 issues on 3 page types |
| Structured data | 10 | 6 | Product/Breadcrumb/FAQ present; Organization ×2; no shipping/return/GTIN; ratings on 1/9 PDPs |
| Performance | 15 | 7 | 0.5–1.8 MB HTML, 36 ext + 48 inline scripts, 18 CSS, all images lazy (lab data not tested) |
| UX / UI | 15 | 8 | 237-country selector, "!!!" copy, wishlist/compare clutter, cart drawer H2/H3 ahead of the H1 |
| Conversion & trust | 15 | 7 | EXCL VAT pricing, no homepage USPs/reviews, 2–4 day delivery only on PDP |
| Canonical / duplicates | 5 | 5 | Canonicals correct everywhere tested |
| International & security | 10 | 8 | HTTPS + HSTS + nosniff + XFO; HSTS only ~91 days; `lang="en"` not `en-GB` |
| **Total** | **100** | **58** | |

---

## 3. Findings

### CRITICAL / HIGH

| ID | Area | Finding | Evidence | Fix |
|---|---|---|---|---|
| ES-01 | Crawl | **robots.txt is 2,459 lines with 32 unique rules.** Each `User-agent: *` rule is repeated 65–87 times. | `Disallow: /search` ×65, `/60277031118/orders` ×87 | In `templates/robots.txt.liquid` the custom rule list sits **inside** `{% for rule in group.rules %}`, so it prints once per default Shopify rule. Move the custom list outside that inner loop (print it once per group). |
| ES-02 | Crawl | **Malformed rule** `Disallow: /*/*?*ls=*&ls=*'}}` | live line 25 | Liquid typo `{{'Disallow: /*/*?*ls=*&ls='}}*'}}`. Correct it to `{{ 'Disallow: /*/*?*ls=*&ls=*' }}` |
| ES-03 | Crawl | **Shopify default protections replaced.** The `*` group no longer has `/cart`, `/checkout`, `/checkouts/`, `/account`, `/carts`. Only `*` and `adsbot-google` groups are output (Nutch/MJ12bot/Pinterest defaults lost). The `Googlebot` and `' AhrefsBot'` (leading space) branches can never match, and `{% else group.user_agent.value == ... %}` ignores its condition. | live robots.txt; local template | Rebuild the template the Shopify way: keep `group.rules` output, then **append** the custom rules. |
| ES-04 | Index | **XML feed pages in the sitemap and indexable.** `/pages/transformersss`, `/transfomer`, `/transformers2`, `/metal-holders-1`, `/component-3` and `/fifth-week-promotion-collection` return `<rss>` Google product feeds. `fifth-week…` is **empty** (0 items). | titles "Electricalsone Products", no H1/canonical | Hide them from search (`seo.hidden` metafield = 1). Check which feed Merchant Center actually uses, then delete the dead or empty ones. |
| ES-05 | Index | **Test/utility pages indexable**: `/pages/all-prodcuts` (H1 "ALL prodcuts"), `/pages/config-product-buy` (H1 "Empty Compare"), `/pages/trade-login`, `/pages/quote` | sitemap_pages_1 (35 URLs) | Hide or delete them. |
| ES-06 | Index | **Duplicate / overlapping collections** compete for the same keywords: `led-transformers` vs `led-transformer`; `switches-and-sockets` vs `switches-sockets`; `led-modules` vs `led-modules-1`; `best-seller` / `best-selling-collection` / `best-selling-products` / `top-selling`; `components` / `component-2`; promo collections `weekly-promotion`, `product-promotion`, `firstweek-promotion-collection`. 68 collections in the sitemap. | sitemap_collections_1 | Pick one URL per topic, 301-redirect the rest, and hide promo/merch collections from search. |
| ES-07 | Trust / CRO | **Prices shown "EXCL .VAT"** in a red `<FONT COLOR="ff0000"><small>` tag. The cart says "Taxes … calculated at checkout". UK consumers expect VAT-inclusive prices, and Google Shopping UK requires VAT-inclusive prices, so ex-VAT prices risk a feed/landing-page price mismatch. | PDP `£10.19 GBP EXCL .VAT` | Confirm the store's tax setting. If prices really are ex-VAT, show inc-VAT as the main price with ex-VAT secondary (a trade toggle). Replace `<FONT>` with a CSS class. **Needs Piranav confirmation.** |
| ES-08 | Performance | **Very heavy collection HTML:** lamp-holders 1,427 KB, led-bulbs 1,836 KB, ceiling-rose 1,647 KB, `/collections/all` 1,849 KB. PDPs 500–900 KB, homepage 511 KB. | evidence §3 | Trim inline JSON (variant/metafield dumps), the predefined filter markup and the 474 country `<option>` / link entries. This is the same pattern as the UK `all-product-cat` trim (SEO-CAT-SIZE-2026-12-29). |
| ES-09 | Performance | **All 60 homepage images use `loading="lazy"`**, including the first-screen category icons and hero, which delays LCP. | homepage: 60/60 lazy | First 4–6 visible images: `loading="eager"` + `fetchpriority="high"` on the LCP image. |

### MEDIUM

| ID | Area | Finding | Fix |
|---|---|---|---|
| ES-10 | On-page | Homepage meta description is 324 chars, starts lowercase mid-sentence ("high-quality…"), and the title ("Wholesale LED lights & bulbs…") doesn't match the H1 ("Professional Lighting Components"). | ~150-char description; align the title with the H1 positioning. |
| ES-11 | Product data | Internal codes in product titles/H1 (`~1838`, `~1837`, `~1839`, `~1710`, `~1737`); typos `Vinatge`, `Fiting`, `Conner`, `Screw less`; lowercase starts ("light Green color…", "cable"). | Bulk title cleanup (CSV); keep codes in SKU only. |
| ES-12 | Schema | **Organization JSON-LD output twice** on every page (3× on blog). | Remove the duplicate snippet. |
| ES-13 | Schema | Product offers lack `shippingDetails`, `hasMerchantReturnPolicy` and GTIN/MPN; `AggregateRating` only where Judge.me reviews exist (1 of 9 sampled PDPs). | Add shipping/return schema; push for reviews (post-purchase Judge.me email). |
| ES-14 | Headings | `/pages/contact-us` has **no H1**; `/pages/about-us` and `/collections/led-transformers` have **2 H1s**. The cart drawer's H2/H3s appear before the page H1 in every page's source. | Fix the templates; render the cart drawer as non-heading text or after `<main>`. |
| ES-15 | UX copy | PDP shows "Available!!!", "Only 800 items in stock!" (false scarcity at high stock), and "Couldn't load pickup availability Refresh" text in the markup. | Show the stock count only at ≤10; neutral "In stock – dispatched in 1–2 days"; turn off pickup availability if not offered. |
| ES-16 | UX | The currency/country selector lists **237 countries** (474 entries, duplicated in the header). It was already flagged in the 2026-11-27 competitor analysis. | Limit it to the markets you actually sell to (UK, IE, EU), or hide it. |
| ES-17 | Conversion | Homepage has **no USP bar**: no free-delivery threshold, delivery time, returns, VAT note, reviews or trade benefit. Delivery info (2–4 days UK) only appears on PDPs. | Add an announcement bar plus a trust strip under the hero (also recommended 2026-11-27). |
| ES-18 | Blog | `/blogs/news` 301-redirects to `/blogs/products` (fine), but the blog handle is "products" (confusing URL). The article meta description is 320 chars (auto-generated). | Write per-article meta descriptions; consider a `/blogs/guides` handle with redirects. |
| ES-19 | Tracking | Two GA4 IDs load (G-2J8HTMWT2Q via the Google & YouTube app, G-03Z7F2C3X7 via GTM-5M9B69L). | Already documented in `reports/electricalsone/electricalsone-ga4-revenue-tracking-verification-2026-12-08.md`. No new action; follow that report. |

### LOW

| ID | Finding | Fix |
|---|---|---|
| ES-20 | HSTS `max-age=7889238` (~91 days) | Increase to 1 year once stable |
| ES-21 | `<html lang="en">` | `en-GB` for a UK-only store |
| ES-22 | Search results page is crawlable without `noindex` (it is blocked in robots.txt) | Add `noindex` on the search template |
| ES-23 | 18 stylesheets + 24 inline `<style>` blocks on the homepage | Consolidate section CSS |
| ES-24 | Third parties: Judge.me, Clarity, TikTok, LinkedIn, shop.app, jsdelivr, apps.anhkiet.info | Audit the app list; remove unused app embeds |

### PASS

- HTTP → HTTPS and www → apex 301; 404 returns a real 404
- Canonical correct on all 28 tested indexable URLs (collection-path PDPs canonicalise to `/products/…`)
- Product, Offer (per variant, GBP, availability), Brand, BreadcrumbList, FAQPage, Article, WebSite + SearchAction schema present
- Images WebP with width/height; alt text missing on only 0–6 images per PDP (one bundle PDP: 40/161)
- No render-blocking scripts in `<head>`; no jQuery
- Phone, email and full address in the footer; T&C, privacy, delivery and returns pages linked
- Sitemap: 793 products, 68 collections, 35 pages, 27 articles; `sitemap_agentic_discovery.xml` present

---

## 4. Prioritised action plan

**Quick wins (≤1 day, theme or admin):**
1. Fix `robots.txt.liquid` (ES-01/02/03). One template file. Pull the live theme first, because the local copy differs from live.
2. Hide feed, test and promo pages and collections from search (ES-04/05/06 part 1).
3. Make above-the-fold images eager (ES-09).
4. Remove the duplicate Organization schema (ES-12) and fix the H1 issues (ES-14).
5. Rewrite the homepage meta description (ES-10).

**This month:**
6. Decide the VAT display with Piranav (ES-07). This is the biggest trust and Shopping-feed risk.
7. Consolidate duplicate collections with 301s (ES-06).
8. Trim collection HTML size (ES-08).
9. Add a USP bar and trust strip; clean up the PDP stock copy (ES-15/17).
10. Bulk-clean product titles (ES-11).

**Later:**
11. Shipping/return/GTIN schema plus a review-generation push (ES-13).
12. Simplify the currency selector (ES-16), longer HSTS, `en-GB`, CSS consolidation (ES-20–24).

---

## 5. Limitations

- **Performance not lab-tested:** the PageSpeed Insights API returned "Quota exceeded". Re-run PSI or Lighthouse manually for LCP/INP/CLS numbers.
- Shopify returned `local_rate_limited` once; requests were retried with backoff and all final results are real responses.
- The local `templates/robots.txt.liquid` does not exactly match the live output (live has 2 user-agent groups), so pull the live theme before editing.
- Visual layout and mobile rendering were not screenshotted. This analysis is HTML-level only.
- No checkout or VAT setting access; ES-07 needs admin confirmation.

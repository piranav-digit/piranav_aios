---
name: electricalsone-live-website-analysis
description: Read-only live analysis of electricalsone.co.uk (Shopify, UK) — technical SEO, on-page SEO, structured data, performance, UX/UI, conversion (CRO) and trust signals. Produces prioritised findings with a 100-point scorecard. Reusable for any Shopify store by swapping the domain.
metadata:
  type: prompt
  category: seo
  website: https://electricalsone.co.uk/
  platform: Shopify
  market: UK
  created: 2026-12-30
  based_on: prompts/seo/ledsone-uk-live-technical-seo-audit.md (extended with UX/CRO/trust)
  original_instruction: "https://electricalsone.co.uk/ anaylis the webiste" (Piranav, 2026-12-30)
---

## Objective

Perform a read-only, public analysis of https://electricalsone.co.uk/ and report what is working,
what is broken, and what to fix first — across SEO, performance, UX and conversion.

## Scope

1. **Crawlability & indexability** — robots.txt, sitemap.xml (and child sitemaps), HTTP status codes,
   redirects (www / non-www, http → https, trailing slash), noindex usage, canonical tags.
2. **On-page SEO** — title length/uniqueness, meta description, single H1, heading hierarchy,
   image alt text, internal linking, thin content, duplicate content (Shopify `/collections/x/products/y` paths).
3. **Structured data** — Organization, WebSite/SearchAction, Product + Offer + AggregateRating,
   BreadcrumbList, FAQPage. Flag fake / unsupported review markup.
4. **Performance** — page weight, number of scripts/apps, render-blocking resources, image formats,
   lazy-loading. Use PageSpeed Insights / CrUX where reachable; label lab vs field data.
5. **UX / UI** — header & navigation, search, homepage hierarchy, collection filters/sorting,
   PDP layout (price, variants, stock, delivery, add-to-cart), mobile layout, accessibility basics.
6. **Conversion & trust** — delivery/returns info, reviews, contact details, company info,
   payment badges, VAT clarity, trade/B2B offer, urgency messaging accuracy.
7. **International / market** — `lang`, hreflang, currency, UK English.
8. **Security** — HTTPS, mixed content, key security headers.

## Representative pages

Homepage, 2–3 top collections, 2–3 products (one with variants), search results page,
a blog article, contact/about/delivery/returns policy pages, cart.

## Safety constraints

READ-ONLY. Public HTTP GET/HEAD only. Do not touch Shopify admin, theme files, apps,
tracking or production config. Anything needing authenticated access (GSC, GA4, Shopify admin)
is marked NOT TESTED.

## Scoring (100 points)

| Category | Weight |
|---|---|
| Crawlability & indexability | 15 |
| On-page SEO | 15 |
| Structured data | 10 |
| Performance | 15 |
| UX / UI | 15 |
| Conversion & trust | 15 |
| Canonical / duplicate management | 5 |
| International & security | 10 |

## Finding format

Finding ID · Category · Severity (CRITICAL / HIGH / MEDIUM / LOW / PASS / NOT TESTED) ·
URL(s) · Observation · Evidence (raw snippet / header / count) · Impact · Recommendation.

## Deliverables

- `reports/electricalsone/electricalsone-website-analysis-YYYY-MM-DD.md` — executive summary,
  scorecard, findings, prioritised action list (Quick wins / This month / Later), limitations.
- `evidence/audits/electricalsone-website-analysis-YYYY-MM-DD.md` — raw fetch outputs, headers, counts.
- `validation/piranav/electricalsone-website-analysis-YYYY-MM-DD.md` — checklist PASS/FAIL.
- Closure row + PROMPT_REGISTER row.

## Cross-reference before reporting

Check existing truth so findings are not duplicated or contradicted:
- `evidence/audits/electricalsone-layout-audit-2026-06-1*.md`
- `reports/competitive-analysis-lights-pro-vs-electricalsone-2026-11-27.md`
- `electricalsone_urgent_fixes/` (fake Judge.me rating fix, 2026-10-05)
- `evidence/shopify/electricalsone-cheapest-variant-default-audit-2026-12-08.md`
- Memory: electricalsone theme fixes pending test (18 local uncommitted files)

# Validation — electricalsone.co.uk website analysis (2026-12-30)

**Requirement ID:** ES-SITE-ANALYSIS-2026-12-30-001

| # | Check | Result |
|---|---|---|
| 1 | Prompt saved before execution (`prompts/seo/electricalsone-live-website-analysis.md`) | PASS |
| 2 | Existing assets searched (UK TSEO prompt, 2026-06 layout audits, 2026-11-27 competitor analysis, 2026-12-08 GA4 report) | PASS |
| 3 | Read-only: no theme, admin or production change | PASS |
| 4 | Redirects + security headers captured | PASS |
| 5 | robots.txt analysed (2,459 lines / 32 unique) + root cause found in theme template | PASS |
| 6 | Sitemap index + 5 child sitemaps counted (793 / 68 / 35 / 27 / 1) | PASS |
| 7 | 30 URLs fetched across 8 page types; status, title, meta, H1, canonical, schema recorded | PASS |
| 8 | PDP schema parsed + variant prices cross-checked with `.js` | PASS |
| 9 | Rate-limited response retried; no rate-limit body used as data | PASS |
| 10 | PageSpeed Insights / CrUX | NOT TESTED (API quota exceeded) |
| 11 | Visual / mobile screenshot check | NOT TESTED |
| 12 | VAT setting (ES-07) confirmed in admin | NOT TESTED (needs Piranav) |
| 13 | Report, evidence, validation, closure and register rows written | PASS |

**Totals:** 10 PASS · 3 NOT TESTED · 0 FAIL

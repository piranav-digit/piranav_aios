# Validation — LEDSone UK blog table-lamp article HTML cleanup (2026-12-29)

**Requirement ID:** SEO-BLOG-HTML-2026-12-29-001
**Output:** `evidence/seo/ledsone-uk-blog-table-lamp-html-cleanup-2026-12-29/article-clean.html`

| # | Check | Method | Result |
|---|---|---|---|
| 1 | Stray canonical exists in the live body | `grep rel="canonical"` on the live HTML: lines 46 (head) and 2181 (body) | PASS (confirmed) |
| 2 | Stray canonical target is a 404 | `curl` of `/blogs/new/table-lamps-uk-buying-guide` returned 404 | PASS (confirmed) |
| 3 | 0 `<meta>` in output | script count | PASS |
| 4 | 0 `rel="canonical"` in output | script count | PASS |
| 5 | 0 `bis_size` in output | script count (332 → 0) | PASS |
| 6 | 0 `<main>/<header>/<footer>/<h1>` | script count | PASS |
| 7 | Links unchanged | 73 → 73 | PASS |
| 8 | Images unchanged | 11 → 11 | PASS |
| 9 | H2 structure unchanged | 12 → 12 | PASS |
| 10 | All CSS selectors scoped under `.lg-guide` | script regex check: "unscoped: NONE" | PASS |
| 11 | HTML `<div>` balance | 64 open / 64 close | PASS |
| 12 | Pasted into Shopify and saved | Piranav | PENDING |
| 13 | Visual check in browser (theme header, footer, title unaffected; article looks the same) | Piranav | PENDING |
| 14 | Screaming Frog re-crawl (List mode) shows no canonical or meta-description issues for this URL | Piranav | PENDING |
| 15 | GSC URL Inspection: Google-selected canonical = self | Piranav | PENDING |

**Total:** 11 PASS / 0 FAIL / 4 PENDING (need Piranav)

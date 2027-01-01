# Validation — LED Sone FR schema + AI-search audit — 2027-01-01

| # | Check | Result |
|---|---|---|
| 1 | Prompt saved + registered before audit (Rule 1) | PASS |
| 2 | 3 page types fetched (server + rendered) | PASS |
| 3 | Every JSON-LD block parsed (0 JSON errors) and saved | PASS |
| 4 | Source file found for each block | PASS |
| 5 | robots / llms.txt / sitemap checked | PASS |
| 6 | Barcode data checked in Admin (read-only) | PASS |
| 7 | No changes made (read-only) | PASS |
| 8 | Fix 1+2: diff only schema lines; commit 1c349e7 before push | PASS |
| 9 | Live: 0 JSON errors, InStock 18/18 + 4/4 (2 products), no "farce" | PASS |
| 10 | Theme Product + Judge.me Product same @id; page unchanged; buy flow OK | PASS |
| 11 | Google Rich Results Test | OPEN — to be run in browser by Piranav |
| 12 | Breadcrumb + CollectionPage: additions only, commit 70a1bef before push | PASS |
| 13 | 6 live pages: 0 JSON errors, 1 breadcrumb per page, pagination positions correct, home unchanged | PASS |
| 14 | Collection filter + buy flow unchanged | PASS |
| 15 | Blog/article schema: commit 7f77b55 before push; 0 JSON errors on 2 articles + blog p1/p2 + collection regression | PASS |
| 16 | Article mainEntityOfPage = own URL; dateModified, description, logo present | PASS |
| 17 | Article + blog pages render unchanged | PASS |
| 18 | Article microdata removed (15 attrs), 1 BlogPosting left, 0 JSON errors, page renders; commit c55a1d6 before push | PASS |

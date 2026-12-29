# Validation — SHOP-EMAIL-ASSEMBLY-PDF-2026-12-29-001

| # | Check | Result |
|---|---|---|
| 1 | Docx read: 142 text lines, 3 tables, 4 images | PASS |
| 2 | Docx moved to `docs/shopify/` (Downloads copy gone) | PASS |
| 3 | Searchable .md companion with full Liquid code | PASS (108 lines, START/END markers 1/1) |
| 4 | Liquid tags balanced (capture/for/if ×2) | PASS |
| 5 | Metafield `custom.assembly_instructions_pdf_link` URL type on product (screenshot) | PASS (from report) |
| 6 | Test email renders section + button for 1 product (screenshot) | PASS (from report) |
| 7 | Button opens correct PDF | PENDING |
| 8 | Order with no PDF product → no section | PENDING |
| 9 | Mixed / multi-PDF order | PENDING |
| 10 | Mobile + Outlook rendering | PENDING |

**Summary:** 6 PASS / 4 PENDING (live test cases, done by Piranav).

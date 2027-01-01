# Validation — LED Sone FR deal carousel UI/UX — 2027-01-01

| # | Check | Result |
|---|---|---|
| 1 | Source of current look found (section editor custom_css in index.json) | PASS |
| 2 | Injected tests 1366 + 390 before write, 3 iterations (image padding, sale weight, alignment, phone buttons) | PASS |
| 3 | Real-mouse hover on visible card: lift + glow | PASS |
| 4 | Fresh pull; brace depth 0; commit before push (bbf89f6); push success | PASS |
| 5 | Live 1366 + 390 computed styles match test | PASS |
| 6 | Scoped: collection page cards unchanged | PASS |
| 7 | No horizontal scroll on phone | PASS |

Evidence: `evidence/piranav/ledsone-fr-deal-carousel-2027-01-01.md`.

## Follow-up (shadow + collection cards)
| # | Check | Result |
|---|---|---|
| 8 | Shadow visible (new value) on homepage + collection | PASS |
| 9 | Collection grid cards equal height per row, prices aligned (test + live) | PASS |
| 10 | Deal-only block replaced in place; brace depth 0; commit 1cc06a4 before push | PASS |
| 11 | 2 collections checked live (plafonniers, lampes-suspendues) 1366 + 390 | PASS |
| 12 | Untargeted homepage products-carousel unchanged | PASS |

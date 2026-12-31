# Validation — LED Sone FR glass header + footer — 2026-12-31

| # | Check | Result |
|---|---|---|
| 1 | CLI on FR account; fresh pull of custom-inner-demo.css before edit (no live change since morning download) | PASS |
| 2 | Live DOM selectors match (header/sticky/footer); footer selector adapted to `.container` | PASS |
| 3 | Injected-CSS test on live page before any write (header 1366/390, footer 1366/390) | PASS |
| 4 | Header menu items identical with/without CSS | PASS |
| 5 | Committed before push (20b88a3, e2ab789) | PASS |
| 6 | Push `--only assets/custom-inner-demo.css --allow-live --nodelete` success ×2 | PASS |
| 7 | Pre-existing unclosed `@media (max-width:576px)` found and closed; brace depth 0 | PASS |
| 8 | Live homepage: glass top state (.55) + sticky state (.78) | PASS |
| 9 | Live collection page: glass header + footer card | PASS |
| 10 | Footer card centred at 1920, fits at 390 | PASS |
| 11 | Mobile menu still opens (390×900) | PASS |

Evidence: `evidence/piranav/ledsone-fr-playbook-check-2026-12-31.md` (Step 5) + screenshots in `evidence/piranav/ledsone-fr-glass-2026-12-31/`.

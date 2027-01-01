# Validation — LED Sone FR main menu glass (2027-01-01)

| # | Check | Result |
|---|---|---|
| 1 | Prompt step saved before work (prompt step 10 + PROMPT_REGISTER row 326) | PASS |
| 2 | Live CSS pulled before edit, no drift vs git | PASS |
| 3 | Committed before each push (562b0c7, 89c186b, 18ed2ae) | PASS |
| 4 | CSS braces 0, parentheses 0, 0 unbalanced lines | PASS |
| 5 | Live file contains menu + glass blocks (curl) | PASS |
| 6 | Browser parses whole file (menu rules applied) | PASS after 89c186b (FAIL at 562b0c7) |
| 7 | 5 desktop dropdowns open on real hover, glass bg .62, radius 16 | PASS |
| 8 | Panels centred, content width (546/740/250/580/1100) | PASS |
| 9 | Phone drawer opens, bar white, ✕ visible | PASS |
| 10 | Phone sub level clean (no see-through) | PASS after 18ed2ae |
| 11 | Product buy flow 1366 + 390 (43.38 EUR, cart cleared) | PASS |
| 12 | Product page phone rules now active (h2 22px, arrows 0, padding 32/40) | PASS |
| 13 | Links/names/order unchanged | PASS |

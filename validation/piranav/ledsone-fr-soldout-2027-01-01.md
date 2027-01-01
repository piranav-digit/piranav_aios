# Validation — LED Sone FR sold-out variant style (2027-01-01)

| # | Check | Result |
|---|---|---|
| 1 | Prompt step 11 saved before change + PROMPT_REGISTER updated | PASS |
| 2 | Stock confirmed via Admin GraphQL (3 sold-out combos) | PASS |
| 3 | Theme flags `data-disabled` correctly on load + after each choice | PASS |
| 4 | Live CSS pulled, no drift; parentheses/braces 0 | PASS |
| 5 | Commit before push (811a41c) | PASS |
| 6 | Live: sold-out pills dashed + grey, in-stock unchanged | PASS |
| 7 | Sold-out selection → ATC "Épuisé" disabled | PASS |
| 8 | Buy flow unaffected (43.38 EUR, cart cleared) | PASS |

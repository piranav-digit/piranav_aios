# Validation — LED Sone FR menu links & labels — 2026-12-31

| # | Check | Result |
|---|---|---|
| 1 | Connector on correct store (LED Sone FR, jedsz8-km) | PASS |
| 2 | Collection IDs looked up by handle (not guessed): lampes-suspendues 280214929483, lumiere-daraignee 280198905931 | PASS |
| 3 | 5 × menuUpdate, userErrors empty | PASS |
| 4 | Menu handles unchanged (lumi-res, ajustement-facile, indice-ip, clairage-des-conduits, footer-content) | PASS |
| 5 | Item count / order unchanged in every menu (7, 8, 3, 2, 6) | PASS |
| 6 | 2 relinked items now type COLLECTION with `/collections/...` URL | PASS |
| 7 | 9 labels + 1 menu title read back as approved | PASS |
| 8 | Live homepage: myshopify collection links 4 → 0 | PASS |
| 9 | Live homepage: new labels present, old lowercase labels absent | PASS |
| 10 | No theme file changed | PASS |

Evidence: `evidence/piranav/ledsone-fr-playbook-check-2026-12-31.md` (Step 2).

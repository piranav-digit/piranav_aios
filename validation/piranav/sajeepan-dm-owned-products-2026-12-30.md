# Validation — Sajeepan DM-owned products section (2026-12-30)

| # | Check | Result |
|---|---|---|
| 1 | New tests `tests/test_sajeepan_dm_owned.py` | PASS — 33 tests (setting, ownership UK-only, cache, ID split, labels, R1 scope, R2 waste/rising rules, R3 bands unchanged + in-both, R4 levels + scope) |
| 2 | Full backend suite | PASS for this change — 2,008 passed; the same 36 failures + 4 collection errors exist without the change (pre-existing on `main`) |
| 3 | `npm run build` after every push | PASS |
| 4 | `oxlint` on new code | PASS — 0 new warnings (pre-existing warnings in the 4 page files untouched) |
| 5 | Real data, read-only, all 4 builders | PASS — see evidence table |
| 6 | Old response keys unchanged | PASS — only `dm_owned` added; band and level rules extracted into functions with identical logic (band test pins all 10 bands) |
| 7 | Push size (CONTRACT §6.3) | PASS — each push < 400 lines, < 30 files |
| 8 | DC Voltage excluded | PASS — `marketplace` uk / NULL only |
| 9 | Local browser check | PASS — Piranav checked all 4 Sajeepan pages on local dashboard (backend restarted with new code, background jobs off) and confirmed "ok" |
| 10 | Pushed | PASS — `79897387..0e825047 piranv -> piranv` as `piranav-digit` (collaborator), 2026-12-30 |

Overall: 10 PASS

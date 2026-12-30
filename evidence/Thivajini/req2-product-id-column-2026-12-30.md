# Evidence — Thivajini Req 2: Product ID column (2026-12-30)

**Requirement ID:** DMDASH-TV-REQ2-PID-2026-12-30-001
**Prompt:** `prompts/Thivajini/req2-add-product-id-column-2026-12-30.md`
**Page:** Product-Level Performance — Winner / Loser Classification (ledsone.fr), UAM key `thivajini.ProductPerformance`

## Session context
1. `dm-dashboard/` was missing on disk (main repo still records it as a gitlink at `a173b45`). Re-cloned from `websitetecteam-arch/dm-dashboard` (account `websitetecteam-arch`).
2. Local `piranv` fast-forwarded to `main` `7c556d11` (was 106 behind, 0 ahead) and pushed on Piranav's instruction: `7c9a0bc9..7c556d11 piranv -> piranv`.
3. Page read and explained: classification rules (`_tv_classify`), the 14 table columns and 7 issues found (orders + zero cost → High Priority Cut; hard-coded thresholds; "to" date = today; others). No fix made to those yet.

## Change
| Item | Value |
|---|---|
| Repo / branch | `websitetecteam-arch/dm-dashboard` / `piranv` |
| Commit | `79897387` — Product-Level Performance (FR): add Product ID column, include it in CSV export and search |
| File | `frontend/src/dashboard_pages/ProductPerformance2.jsx` (+10 / −6) |
| Backend | unchanged — API already returns `id` = `google_ads.product_performance.product_item_id` |
| Pushed | NO — waiting for Piranav |

What changed:
- New **Product ID** column after Product (monospace, `user-select: all` so one click selects the whole ID)
- CSV export: `Product ID` column after `Product`
- Search box matches title **or** ID (placeholder "Search product or ID…")
- Empty-row `colSpan` 14 → 15

## ID format (read-only query, business DB `ledsone`, top 5 by spend, last 30 days, Thivajini's 3 campaigns)
```
shopify_zz_7464969207883_41846603776075   147 clicks
shopify_zz_7296038436939_41287458717771   121
shopify_zz_7294869274699_41283069968459    67
shopify_zz_7621123407947_42205877207115    56
shopify_zz_7594638475339_42152368472139    36
```
Format = `shopify_zz_<Shopify product ID>_<variant ID>`, which is the ID Google Ads uses for product exclusions.

# Evidence — Sajeepan pages: DM-owned products section (build, 2026-12-30)

**Requirement ID:** DMDASH-SJ-DMOWNED-2026-12-30-001
**Prompt:** `prompts/sajeepan/dm-owned-products-on-staff-pages.md` · **Plan:** `implementation/sajeepan/dm-owned-products-plan-2026-12-30.md`
**Decisions (Piranav):** all 4 pages · separate section · UK only (no DC Voltage) · same ROAS bands · "in both" = red warning

## Commits — dm-dashboard `piranv` (NOT pushed)

| Push | Commit | Content | Lines |
|---|---|---|---|
| 1 | `517dd17b` | setting `sajeepan_dm_owned_campaign_ids` + `dashboard_pages/sajeepan_dm_owned.py` + tests | +228 |
| 2 | `02ebc9e8` | R1 Product Intelligence + shared `SajeepanDmOwnedSection.jsx` / `sajeepanDmOwnedColumns.jsx` | +289 / −26 |
| 3 | `38552c1c` | R2 Revenue Protection | +156 / −1 |
| 4 | `6723d827` | R3 Action Dashboard (red duplicate-spend warning, `roas_band()` extracted unchanged) | +225 / −22 |
| 5 | `0e825047` | R4 Feed Optimization (`_levels()` extracted unchanged, Track → same tracker drawer) | +121 / −18 |

Every push < 400 lines and < 30 files (CONTRACT §6.3).

## How it works
- Owned IDs: app DB `id_system.staff_product_ownership`, `staff_key='sajeepan'`, `COALESCE(marketplace,'uk')='uk'` → 1,465 IDs, cached 60 s.
- DM rows: business DB `google_ads.product_performance`, `campaign_id = ANY(setting ids) AND split_part(lower(product_item_id),'_',3) = ANY(owned)`.
- Each page response gets a new key `dm_owned`; old keys unchanged. A failure only affects that section (`section()` wrapper).
- Product level only: no DM campaign totals, budget, status, target ROAS, search terms, LIMITED or campaign-drop checks.

## Real-data results (read-only runs, 2026-12-01 → 2026-12-30; setting row NOT written)

| Page | Result |
|---|---|
| R1 | DM 46 All (owned): 1,097 products · £2,498 cost · £7,425 revenue · ROAS 297% (prev 289%). DM 46 2 New (owned): 474 products · £262 · £567 · ROAS 216% (prev 241%). 29 trend days, 500 product rows |
| R2 | 38 wasted-spend products (0 conv, > £5); 71 spend-up / ROAS-down; windows 30d ROAS 290%, 60d 282%, 90d 300% |
| R3 | 3,766 DM product rows; **521 run in BOTH his own campaigns and a DM campaign (red warning)**; 67 out of stock but spending; 200+ Merchant Center disapprovals; bands: scale 151, keep 24, monitor 16, reduce 32, exclude 23, oos 20, low-stock 5, zero-low 228, zero-high 1 |
| R4 | Level 1: 181 · Level 2: 19 · Level 3: 19; rows carry the same fields as his own rows (tracker drawer works) |

## Findings for follow-up (not changed)
1. Product titles come from the Shopify variant listing title, so some show as variant names ("40cm / No", "Ten"). Same on his existing sections — fix would be a parent-title lookup.
2. R3 frontend `getBand` and backend `roas_band` differ for 0-conv products costing £5–£10 with no price (frontend → exclude, backend → zero-low). Displayed band = frontend. Pre-existing.
3. Tests: 36 failures + 4 collection errors exist on `main` before this work (verified identical with and without the change).

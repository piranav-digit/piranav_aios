# Plan — Sajeepan pages: "DM campaigns — your owned products" section

**Date:** 2026-12-30 · **Status:** PLAN ONLY — waiting for Piranav OK · **Prompt:** `prompts/sajeepan/dm-owned-products-on-staff-pages.md`
**Repo:** `websitetecteam-arch/dm-dashboard`, branch `piranv`

---

## 1. Decisions (Piranav, 2026-12-30)

| Question | Decision |
|---|---|
| Which pages | **All 4** — R1, R2, R3, R4 |
| Merged or separate | **Separate section** — his own campaign numbers stay exactly as today |
| DC Voltage | **Not now** — UK only |
| Start | Plan today, build later |

## 2. Facts checked today (read-only, last 30 days)

| | DM 46 All `20810136438` | DM46_2_KL_AGU `24199938236` |
|---|---|---|
| Whole campaign | £10,645 spend · 9,142 products | £864 spend · 2,153 products |
| **Sajeepan-owned only** | **1,099 products · £2,559 spend · 227 conv · £7,496 sales · ROAS 293%** | **475 products · £282 spend · 27 conv · £797 sales · ROAS 283%** |

- Product Ownership: Sajeepan owns **1,794** IDs → **1,465 UK** (used) + 329 DC Voltage (later). All are in the `sales` scope, so ads pages and Sales use the same list.
- Sales already credits him for DM orders of these products (`sales_new/uk/shared_rules.py:499`, "product-owned, moved from DM Campaigns"). This change makes his ads pages agree with his Sales numbers.

## 3. How it works

```
App DB  id_system.staff_product_ownership  ──► 1,465 UK product IDs (cached 60 s)
                                                     │ passed as a parameter
Business DB  google_ads.product_performance  ◄───────┘
   WHERE campaign_id = ANY(DM ids from settings)
     AND split_part(lower(product_item_id),'_',3) = ANY(owned ids)
                     │
                     ▼
   each page response gets a NEW key  "dm_owned": {...}   (old keys unchanged)
                     │
                     ▼
   frontend: a separate section "DM campaigns — your owned products" below the existing content
```

## 4. Per page — what the separate section shows

| Page | Shows for DM-owned products | Not shown (and why) |
|---|---|---|
| **R1 Product Intelligence** | One card per DM campaign (owned product count, spend, sales, conv, ROAS, change vs previous period), daily trend line, product table | DM budget / status / target ROAS — campaign-level, belong to Muguntha |
| **R2 Revenue Protection** | Wasted-spend products (0 conv, spend > £5); spend-up / ROAS-down products vs previous period | Negative keyword candidates — search terms are campaign-level and cannot be split by product owner. Cross-platform section already product-based, unchanged |
| **R3 Product Action Dashboard** | Out-of-stock best sellers in DM, Merchant Center disapprovals, ROAS bands (oos / zero / scale / keep / monitor / reduce / exclude), **new flag: his product running in both his own campaign and a DM campaign** | LIMITED campaigns, sudden campaign ROAS drops — campaign-level |
| **R4 Feed Optimization** | Level 1 / 2 / 3 lists for DM-owned products, same rules; tracker works (it is keyed by product + campaign, so a DM row is tracked separately) | — |

Every DM row carries a source label ("DM 46 All (owned)" / "DM46_2 (owned)").

## 5. Files

| # | File | Change |
|---|---|---|
| 1 | `backend/app/core/settings.py` | Seed text setting `sajeepan_dm_owned_campaign_ids` = `20810136438,24199938236` (with note) |
| 2 | `backend/app/dashboard_pages/sajeepan_dm_owned.py` **(new)** | `dm_campaign_ids()` (from setting), `owned_uk_product_ids()` (app DB, 60 s cache, `marketplace` uk/NULL), `fetch_dm_owned_rows(conn, from, to)` (business DB), `dm_label(cid)` |
| 3 | `backend/app/dashboard_pages/product_intelligence.py` | add `dm_owned` to `/req1` |
| 4 | `backend/app/dashboard_pages/revenue_protection.py` | add `dm_owned` to `/req2` |
| 5 | `backend/app/dashboard_pages/product_action_dashboard.py` | add `dm_owned` to `/req3` |
| 6 | `backend/app/dashboard_pages/feed_optimization.py` | add `dm_owned` to `/req4` |
| 7 | `frontend/src/dashboard_pages/SajeepanDmOwnedSection.jsx` **(new, flat like the other pages)** | shared heading, source badge, empty / "not configured" states |
| 8–11 | `ProductIntelligence.jsx`, `RevenueProtection.jsx`, `ProductActionDashboard.jsx`, `FeedOptimization.jsx` | render the separate section |
| 12 | `backend/tests/test_sajeepan_dm_owned.py` **(new)** | ownership filter, UK-only, setting missing → clear error, product-ID split, old keys unchanged |

No new database table. No change to Sales, Product Ownership or the business DB.

## 6. Push order (CONTRACT: < 400 lines, < 30 files each)

| Push | Content | Est. lines |
|---|---|---|
| 1 | Setting + `sajeepan_dm_owned.py` + tests | ~150 |
| 2 | R1 backend + frontend + shared `SajeepanDmOwnedSection.jsx` | ~250 |
| 3 | R2 backend + frontend | ~200 |
| 4 | R3 backend + frontend (incl. "in both" flag) | ~300 |
| 5 | R4 backend + frontend | ~250 |

Each push: backend tests, `npm run build`, local browser check, AIOS evidence + validation + closure, push `piranv` only on "push" (account **websitetecteam-arch**), then PR → `main`.

## 7. Open questions (answer before Push 2)

1. **ROAS bands for DM products (R3):** use the same bands as his own campaigns (400 / 300 / 250 / 100)? *(Recommended: yes.)*
2. **Who sees it:** only Sajeepan's pages, or should admin also see the same section in User View? *(It comes with the page, so admin sees it in User View automatically.)*
3. **"In both" flag (R3):** when one of his products runs in his own campaign *and* a DM campaign, show it as information only, or as a red "duplicate spend" warning?
4. **Later phase:** DC Voltage (329 IDs + SJDCGB campaigns) and the same pattern for other staff (Sonya also has DM product-owned sales).

## 8. Risks

| Risk | Handling |
|---|---|
| DM 46 All has ~9,000 products — slow query | Filter by owned IDs inside SQL (`= ANY`), only ~1,100 rows return |
| Ownership changes | 60 s cache — a newly added ID shows within a minute, no restart |
| Someone reads DM totals as his | Product-level only, separate section, every row labelled "(owned)" |
| Setting deleted | Section shows "not configured — setting `sajeepan_dm_owned_campaign_ids`", rest of page still works |

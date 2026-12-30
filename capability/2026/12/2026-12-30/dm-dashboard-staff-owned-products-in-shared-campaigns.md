# Capability — Staff-owned products inside shared DM campaigns (dm-dashboard)

**Created:** 2026-12-30 · **Status:** ACTIVE (built, not yet pushed) · **First use:** Sajeepan R1–R4
**Code:** `dm-dashboard/backend/app/dashboard_pages/sajeepan_dm_owned.py`, `frontend/src/dashboard_pages/SajeepanDmOwnedSection.jsx`, `frontend/src/dashboard_pages/sajeepanDmOwnedColumns.jsx`
**Evidence:** `evidence/sajeepan/dm-owned-products-build-2026-12-30.md`

## What it does
Shows on a staff member's own ad pages only the products they own (Product Ownership) inside shared campaigns that many people's products run in (e.g. Muguntha's DM 46 All), as a separate section — product level only. Also flags products running in both the staff member's own campaigns and a shared campaign (duplicate spend).

## How to reuse for another staff member (e.g. Sonya)
1. Add a text setting `<staff>_dm_owned_campaign_ids` in `core/settings.py` (`_ADDED_TEXT_VALUES`).
2. Generalise `sajeepan_dm_owned.py` (`OWNER`, `SETTING_KEY`) or copy it with the staff key.
3. In each page builder: `q = {**scope_params(), ...}`, add `OWNED_FILTER_SQL` to a `google_ads.product_performance pp` query, wrap with `section(...)`, return as `dm_owned`.
4. Frontend: `<DmOwnedShell dm={data.dm_owned}>` + `<DmProductTable rows columns labels />` with `dmBaseColumns(labels)`.

## Rules it keeps
- Ownership (app DB) and Google Ads (business DB) combined in Python, never one SQL join (CONTRACT §1.2).
- Campaign ids in settings; a missing setting fails loudly in that section only (CONTRACT §1.5).
- Never shows shared-campaign totals, budget, status, target ROAS, search terms.

## Queryability
YES — grep `dm_owned` / `sajeepan_dm_owned_campaign_ids` in dm-dashboard; this file in `capability/INDEX.md` (2026-12).

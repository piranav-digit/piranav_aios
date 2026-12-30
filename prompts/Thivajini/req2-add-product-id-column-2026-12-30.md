# Prompt — Thivajini Req 2: add Product ID column to Product-Level Performance table

**Date:** 2026-12-30
**Category:** dm-dashboard / implementation
**Original instruction (Piranav):** "here we add product id"
**Reusable for:** adding an identifier column to any dm-dashboard staff requirement table whose API already returns the ID.

---

## Task

On the dm-dashboard page **Product-Level Performance — Winner / Loser Classification** (ledsone.fr, Thivajini Requirement 2, UAM key `thivajini.ProductPerformance`), add a **Product ID** column to the main table.

## Files

| Layer | File | Change |
|---|---|---|
| Frontend | `dm-dashboard/frontend/src/dashboard_pages/ProductPerformance2.jsx` | Add `Product ID` header + cell after `Product`; bump empty-row `colSpan` 14 → 15; add `Product ID` to CSV export; make the search box also match the ID |
| Backend | `dm-dashboard/backend/app/dashboard_pages/product_performance_segmentation.py` (`GET /api/thivajini/req2`) | **No change** — each product already returns `id` = Google Ads `product_item_id` (e.g. `shopify_zz_<productId>_<variantId>`) |

## Constraints

- The value shown is the **Google Ads / Merchant Center item ID exactly as Google Ads stores it** (`google_ads.product_performance.product_item_id`) — it is the ID used to exclude a product from a campaign (the "Exclude" action).
- Show it in a small monospace style; it must be selectable/copyable.
- No change to classification rules, totals or API shape.
- dm-dashboard rules (CONTRACT.md): work on branch `piranv`, push < 400 lines / < 30 files, never push to `main`, push only when Piranav says "push".
- Run `npm run build` (and lint if available) before commit.

## Expected output

- Table shows 15 columns: Product, **Product ID**, Avail., Price €, …, Segment, Action.
- CSV export has a `Product ID` column after `Product`.
- Searching an ID fragment (e.g. a variant ID) filters the table.
- Commit on `piranv` in `piranav_aios/dm-dashboard/`; AIOS evidence + validation + closure + register row.

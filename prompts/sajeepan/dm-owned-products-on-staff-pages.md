# Prompt — Show a staff member's owned products from DM campaigns on their own ad pages

**Registered:** 2026-12-30
**Category:** dm-dashboard / planning → implementation
**Original instruction (Piranav, casual):** "Product Ownership, there sajeepan id's and 2 campaigns (Muguntha DM 46 All, DM46_2_KL_AGU) from his product id performance also show his dashboard … All page, separate, not now dc voltage, today give me a plan"
**Reusable for:** any staff member whose owned product IDs (Product Ownership) also run in shared DM campaigns.

---

## Task

On every Google Ads page of **Sajeepan** in dm-dashboard (R1 Product Intelligence, R2 Revenue Protection, R3 Feed & PPC Product Action Dashboard, R4 Feed Optimization), add a **separate section** that shows the performance of **only the products Sajeepan owns** (Product Ownership) inside two shared DM campaigns:

| Campaign | ID | Account |
|---|---|---|
| Pmax UK \| Muguntha \| Shoptimised \| GB \| DM 46 All \| MCV \| UK | `20810136438` | UK `4503486236` |
| Shopping UK \| Muguntha \| Klarna \| DM46_2_KL_AGU \| DM 46 2 New \| TROAS \| UK | `24199938236` | UK `4503486236` |

## Data rules

- Ownership: app DB `id_system.staff_product_ownership`, `staff_key='sajeepan'`, `COALESCE(marketplace,'uk')='uk'` (UK only — DC Voltage out of scope for now).
- Performance: business DB `ledsone`, `google_ads.product_performance`, `campaign_id = ANY(<DM ids>)`, matched by `split_part(lower(product_item_id),'_',3)` = owned Shopify product ID (`shopify_gb_<pid>_<vid>`).
- The two DBs cannot be joined in one query: read the owned IDs from the app DB, pass them as a parameter to the business-DB query (CONTRACT §1.2).
- **Product level only.** Never show DM campaign totals, budget, status or target ROAS — those belong to Muguntha / other staff.
- DM campaign IDs live in `sales_cache.app_settings` (text setting), not in code (CONTRACT §1.5); missing setting fails loudly.
- Existing response keys and sections stay unchanged; the new data goes under a new key `dm_owned`.
- Every DM row is labelled with its source ("DM 46 All (owned)", "DM46_2 (owned)").

## Constraints

- Branch `piranv`; each push < 400 lines and < 30 files; show the file plan and wait for OK before coding (CONTRACT §6.3–6.4).
- Backend tests + `npm run build` + local browser check before each push; push only on Piranav's "push".

## Expected output

1. Today: a written plan (files, endpoints, per-page sections, push order, open questions) — no code.
2. Later: one push per stage, each with evidence + validation + closure.

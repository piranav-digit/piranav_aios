# Validation — Electricalsone UK sales gap (ES-UK-SALES-GAP-2026-12-30-001)

| Check | Result |
|---|---|
| Gap SKUs in count query = rows in export query | 8,239 = 8,239 PASS |
| Gap units count query = sum of export Total | 80,981 = 80,981 PASS |
| Amazon + eBay + Web = Total (31,647 + 14,289 + 35,045) | 80,981 PASS |
| market_place 23 = UK (order_management.market_place) | PASS |
| Electricalsone own Shopify (sub_source 112) excluded | PASS |
| Listing data freshness (max updated_at) | 2026-12-30 04:03 UTC PASS |
| xlsx opens, 2 sheets, header + 8,239 rows | PASS |

**Overall:** PASS

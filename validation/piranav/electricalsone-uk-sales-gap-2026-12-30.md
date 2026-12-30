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

## Corrected report — listed on ES, not selling
| Check | Result |
|---|---|
| Zero-ES SKUs: summary count = sheet rows | 1,731 PASS |
| Amazon + eBay + Web = other total (12,113 + 14,970 + 19,575) | 46,658 PASS |
| Parent title matched for every exported SKU | 1,952 / 1,952 PASS |
| ES active + zero sales + other sold + dead + ES-sold reconciles (1,731 + 1,397 + 236 = 3,364) | PASS |

# Evidence — Electricalsone UK sales gap (ES-UK-SALES-GAP-2026-12-30-001)

**Date:** 2026-12-30 · **Requested by:** Piranav · **Mode:** read-only SQL (ledsone-db-mcp)

## Question
Which products sold on Amazon UK, eBay UK and our UK websites in the last 6 months are NOT on the Electricalsone Shopify active list — with per-platform sold counts and ASIN / eBay item ID / Shopify product ID.

## Baseline — Electricalsone Shopify (listings.shopify_listings, channel='Electricalsone', synced 2026-12-30 04:03 UTC)
| Status | Products (parents) | Variants (sellable) |
|---|---|---|
| active | 799 | 3,706 |
| draft | 130 | 544 |

## Filters
- Period 2026-06-30 → 2026-12-30, `orders.market_place='23'` (UK)
- Sources AMAZON, EBAY, SHOPIFY; excluded sub_source 112 (Electricalsone's own Shopify)
- Excluded statuses Cancelled / Refunded / Deleted
- Match: upper(trim(item_sku)) vs Electricalsone active sku + mapped_sku

## Result
| Metric | Value |
|---|---|
| UK-sold SKUs already on Electricalsone (active) | 1,952 SKUs / 64,523 units |
| **UK-sold SKUs NOT on Electricalsone** | **8,239 SKUs / 80,981 units** |
| — Amazon UK units | 31,647 |
| — eBay UK units | 14,289 |
| — Website UK units | 35,045 |
| Sold on all 3 platforms | 541 SKUs |
| SKUs with 50+ units | 281 |
| Present as draft on Electricalsone | 131 |

## Top 10 gap SKUs (total units)
| SKU | Amazon | eBay | Web | Total |
|---|---|---|---|---|
| TPOSBDBM (crow table lamp) | 753 | 90 | 92 | 935 |
| LDMST64E276 (ST64 filament bulb) | 1 | 82 | 481 | 564 |
| SPSDP3YB (V hook) | 3 | 4 | 381 | 388 |
| WCDTBM2PK+RPR44WH2PK | 336 | 5 | – | 341 |
| PCBSM2FBM (draft on ES) | 12 | – | 306 | 318 |
| PCUPVC2540WH (PVC trunking) | 293 | 2 | 6 | 301 |
| COI9BBM (IP68 junction box) | – | – | 284 | 284 |
| LHCTOSN | – | 77 | 204 | 281 |
| LDMST64E2786PK | 59 | 16 | 206 | 281 |
| SW13ASFNEWH (13A FCU) | 240 | 33 | 7 | 280 |

## Output
`reports/electricalsone/electricalsone-uk-sales-gap-2026-12-30.xlsx` — sheets: Summary, Not on Electricalsone (8,239 rows, filter + freeze).

## Caveats
- Combo SKUs (`A+B+C`) are matched as the whole string; a combo may be absent even if its parts are listed on Electricalsone.
- Website = other UK Shopify stores (ledsone, dcvoltage-2, vintage-light-web, 045e77-2 BesBet).

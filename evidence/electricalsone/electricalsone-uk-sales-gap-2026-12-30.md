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

---

## CORRECTION — Piranav's actual requirement (2026-12-30)

The section above answers "sold elsewhere, NOT listed on Electricalsone". Piranav's requirement is **"listed on Electricalsone (active) but Electricalsone did not get the sale — other platforms did"**. The first report is kept as a by-product (listing-gap ideas) but is NOT the answer.

**Corrected rule:** Electricalsone active sellable SKU (`all_list=1`) AND UK sales on Amazon / eBay / other Shopify sites in 2026-06-30 → 2026-12-30; Electricalsone Shopify sales = sub_source 112. Same status exclusions.

| Metric | Value |
|---|---|
| ES active sellable SKUs | 3,364 |
| ES SKUs with any ES Shopify sale | 236 (1,246 units) |
| **Listed on ES, 0 ES sales, other platforms sold** | **1,731 SKUs / 46,658 units** (Amazon 12,113 / eBay 14,970 / Web 19,575) |
| Listed on ES, some ES sales, others sold too | 221 SKUs |
| Listed on ES, no sales anywhere | 1,397 SKUs |

Top: LDMG125E278 (516 other / 0 ES), LHSHE27GB (505), LDSSTRE274 (451), CL2RBM (408), LDCWA65HB22156PK (369).
Product titles come from the parent row via `listings.shopify_listings_parent_child_mapping` (child rows only hold variant titles).

**Output:** `reports/electricalsone/electricalsone-listed-not-selling-uk-2026-12-30.xlsx`

### Stock added (2026-12-30)
Source `listings.shopify_listings.quantity` (Electricalsone Shopify stock, synced ~05:33 UTC; matches warehouse 1 qty − reserved, e.g. CL2RBM 1706−3=1703).
- Zero-ES-sales sheet: **260 / 1,731 SKUs out of stock on ES** (6,707 other-platform units); **1,471 in stock but not selling**.
- Some-ES-sales sheet: 18 / 221 out of stock (717 units).
- Top SKU LDMG125E278 = 0 ES stock (warehouse 10 holds 502) → root cause for that SKU.

### Best listing columns added (2026-12-30)
Per SKU: best platform, account, listing ID (ASIN / eBay item / Shopify product), units, share % — all 1,952 SKUs matched.

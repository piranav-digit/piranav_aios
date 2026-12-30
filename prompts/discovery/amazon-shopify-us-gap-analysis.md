# Prompt: Amazon vs Shopify US Gap Analysis

**Category:** discovery  
**Pattern Name:** `amazon-shopify-us-gap-analysis`  
**First Used:** 2026-11-27  
**Status:** ACTIVE

---

## Purpose

Identify all products active on Amazon (US + North America neighbour markets) that do not exist on a Shopify US store — to quantify the listing gap and produce a full export for action.

---

## Prompt Template

```
Using the ledsone DB (listings schema):

1. Confirm Amazon USA marketplace data — check amazon_marketplaces for site = 'US', list all amz_token_id values.
2. Identify North America neighbour markets (CA, MX, BR) sharing the same token group.
3. Pull Shopify US account detail: sub_source = [X], count active listings, price range, top product types, collections.
4. Pull Amazon US account detail: active/buyable/discoverable SKU count, price range, order revenue, CS metrics.
5. GAP QUERY: Count distinct SKUs on Amazon US (site='US', status IN ('Active','Buyable','Discoverable')) NOT matched by SKU in Shopify US (sub_source=[X]).
6. Extend gap to neighbour markets: repeat for site IN ('Canada','Mexico','Brazil'), show which SKUs are unique to each neighbour (not on Amazon US either).
7. Export full gap list: sku, title, price, product_type, amazon_markets, status, total_stock — ordered by product_type then price DESC.
8. Summarise by product_type: count, avg_price, total_stock.
```

---

## Key Technical Notes

- `listings.amazon_listings.site` uses country name strings: `'US'`, `'Canada'`, `'Mexico'`, `'Brazil'` (NOT marketplace IDs)
- `listings.shopify_listings.sub_source` is the Shopify account identifier — LEDSone US = **245**
- Match key between platforms: `sku` column (not `mapped_sku` — mapped_sku returned false zero in this session)
- Amazon status values in use: `Active`, `Buyable`, `Discoverable`, `Inactive`
- Shopify US `status = 'Active'` returns 0 SKUs — use sub_source filter only, or check status values before filtering
- North America Unified Account: US, Canada, Mexico share `amz_token_id`; Brazil is separate token

---

## Results — First Run (2026-11-27)

| Metric | Value |
|---|---|
| Amazon US active SKUs | 2,844 |
| Shopify US active SKUs (matched) | 481 |
| Amazon US → Shopify gap | **2,363** |
| Canada-only gap (not on Amazon US or Shopify US) | **984** |
| Mexico-only gap | **71** |
| **Total gap** | **3,438** |

Top gap categories: LIGHT_FIXTURE (1,502), LAMPSHADE (1,073), ELECTRONIC_WIRE (282)  
Total stock in gap: 146,783 units

---

## Output File

`reports/amazon-shopify-us-gap-full-export-2026-11-27.csv`

---

## Variant B — Sales-based gap: UK sold SKUs not listed on a target Shopify store (added 2026-12-30, ES-UK-SALES-GAP-2026-12-30-001)

Use when the question is "what sells on Amazon / eBay / our other websites in [country] but is NOT listed on [Shopify store]" — sales-driven, not listing-driven.

```
Using the ledsone DB (order_management + listings schemas), last [N] months:

1. Target store active SKU set: listings.shopify_listings WHERE channel='[Store]' AND status='active' — take upper(trim()) of BOTH sku and mapped_sku. Also build the same set for status='draft' (flag only).
2. Sales set: order_management.orders o JOIN order_item_info oi ON oi.order_id=o.id JOIN sub_source ss ON ss.id=o.sub_source_id JOIN source src ON src.id=ss.source_id
   WHERE o.order_date >= [start] AND o.market_place='[mp id]' (UK = '23', DE = '10', FR = '9', US = '24')
   AND src.source_name IN ('AMAZON','EBAY','SHOPIFY') AND ss.id <> [target store's own Shopify sub_source, Electricalsone = 112]
   AND o.status NOT IN ('Cancelled','Refunded','Deleted').
3. Match key = upper(trim(oi.item_sku)) (listing SKU; real_sku can carry suffixes like ' AM').
4. Per SKU NOT in the active set: title, units per platform (amazon / ebay / web), total units, orders, string_agg ASINs (oi.item_asin), eBay item IDs (oi.item_id), Shopify product IDs (oi.product_id), selling accounts, draft-on-target flag.
5. Order by total units DESC; export to xlsx under reports/[store]/ with a Summary sheet (period, filters, totals).
```

**Notes:** `item_quantity` is varchar — cast with regexp cleanup, default 1. Result is large (8k+ rows) — MCP output spills to a tool-results file; parse it with Python → openpyxl.

### Variant B2 — Listed on target store but sale went to other platforms (2026-12-30)
Requirement wording to watch for: "store HAS the listing but other platforms got the sale". Start from the target store's ACTIVE sellable SKUs (`all_list=1`), LEFT JOIN UK sales, split units into target-store (its own sub_source) vs Amazon / eBay / other Shopify sites, keep rows where other units > 0. Two sheets: target 0 sales, target some sales. Child rows only hold variant titles: get the product title / ID / handle from the parent via `listings.shopify_listings_parent_child_mapping` (child_id → parent_id). **Confirm which direction (listed vs not listed) before running.**

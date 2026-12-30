# Prompt: Product FAQs + FAQPage schema from a marketplace listing

**Category:** seo · **Pattern:** `product-faq-schema-from-marketplace-listing` · **First used:** 2026-12-30 (ES-FAQ-B0DH4KYFPD-2026-12-30-001) · **Status:** ACTIVE

## Prompt
```
Given an Amazon ASIN (or eBay item ID / SKU):
1. Pull the UK listing from ledsone DB: listings.amazon_listings (asin, site='UK', status='Active') — title, product_description, selected_variations, price;
   bullets from listings.amazon_listing_bullet_points (product_id = amazon_listings.id, ORDER BY view_order).
2. Write the MINIMUM useful FAQ set (5–6 Q&As) using ONLY facts in the listing (size, material, pack contents, install, rooms).
   Do not invent specs (max wattage, IP rating, certification, warranty) — if a buyer would ask it but the listing does not say, flag it as "needs confirming" instead of answering.
3. UK English, plain answers of 1–3 sentences, no marketing fluff.
4. Output: (a) visible HTML block for the Shopify product description/FAQ metafield, (b) FAQPage JSON-LD whose text matches the visible answers word for word.
5. Save to docs/seo/product-faqs/[sku-or-asin].md.
```

## Notes
- Google shows FAQ rich results only for well-known government/health sites (since Aug 2023). The schema still helps search engines and AI answers understand the page. Do not promise rich results.
- Schema answers must match the visible on-page text.

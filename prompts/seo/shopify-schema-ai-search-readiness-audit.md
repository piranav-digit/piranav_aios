---
name: shopify-schema-ai-search-readiness-audit
description: Read-only audit of a live Shopify store's structured data (JSON-LD / microdata) and AI-search readiness on the homepage, a collection page and a product page, against current Google rich-result rules and AI answer engines (Google AI Overviews / AI Mode, ChatGPT search, Perplexity, Bing Copilot). Output = findings per page type + prioritised fix plan. No changes without owner approval.
created: 2027-01-01
origin: Piranav — "now verify theme's schema's collection product and home page prepare for 2027 and ai searchable wise" (LED Sone FR, ledsone.fr)
related: prompts/seo/ledsone-uk-live-technical-seo-audit.md (broad 100-point tech audit; this prompt goes deeper on schema + AI search only), prompts/seo/product-faq-schema-from-marketplace-listing.md (FAQ content)
---

# Shopify schema + AI-search readiness audit

## Scope
Store: <domain> (Shopify, theme <name>). Pages: homepage, 1 collection (with products), 1 product with variants + reviews + FAQ. Desktop render is enough for schema.
READ-ONLY: do not edit theme, admin, robots.txt, metafields or apps until the owner approves the fix plan.

## Steps
1. Fetch each page's rendered HTML (headless browser, no injected CSS). Extract every `application/ld+json` block and any microdata (`itemtype`). Record source (theme section/snippet, app, custom-liquid) by grepping the local theme copy.
2. Validate per type (flag duplicates, conflicts, JSON errors, wrong language/currency):
   - Home: `Organization` (name, url, logo, sameAs, contactPoint) / `OnlineStore`, `WebSite` (+ `SearchAction` optional), no Product spam.
   - Collection: `BreadcrumbList`, `CollectionPage` + `ItemList` (optional), no fake reviews.
   - Product: ONE `Product`/`ProductGroup` per page — name, description, image[], sku, gtin/mpn, brand, `offers` (price, priceCurrency EUR, availability, url per variant, priceValidUntil optional), `hasMerchantReturnPolicy` + `shippingDetails` (Merchant listing), `aggregateRating`/`review` only if reviews are visible on page, `ProductGroup` + `hasVariant` + `variesBy` for variants; `BreadcrumbList`; `FAQPage` only if FAQ visible (note: Google shows FAQ rich results only for gov/health sites since 2023, still useful for AI engines).
3. AI-search readiness: robots.txt rules for OAI-SearchBot / ChatGPT-User / GPTBot / PerplexityBot / Google-Extended / Bingbot / ClaudeBot; `/llms.txt`; sitemap; `<html lang>`, hreflang, canonical; title + meta description present and in page language; H1 unique; key facts in plain HTML text (not only images/JS); page language consistency (English strings on a French site hurt).
4. Compare against Google Search Central current docs (Product / Merchant listing, Organization, Breadcrumb) — cite.
5. Output: findings table per page type (OK / Missing / Wrong / Duplicate, source file), then fix plan ranked (impact × effort), with exact files. Save evidence + report + validation + closure.

# Evidence — electricalsone.co.uk live website analysis (2026-12-30)

**Requirement ID:** ES-SITE-ANALYSIS-2026-12-30-001
**Report:** `reports/electricalsone/electricalsone-website-analysis-2026-12-30.md`
**Method:** `curl` / Python `urllib` public GET from Piranav's machine. Read-only. No theme/admin change.

## 1. Redirects & headers

```
http://electricalsone.co.uk/      -> 301 https://electricalsone.co.uk/
https://www.electricalsone.co.uk/ -> 301 https://electricalsone.co.uk/
https://electricalsone.co.uk/     -> 200
  x-frame-options: DENY
  content-security-policy: block-all-mixed-content; frame-ancestors 'none'; upgrade-insecure-requests;
  strict-transport-security: max-age=7889238
  X-Content-Type-Options: nosniff
```

## 2. robots.txt

- 2,459 lines; 2,061 `Disallow` lines; **32 unique** Disallow values
- Top repeats: `/60277031118/orders` ×87, `/60277031118/checkouts` ×87, `/*preview_theme_id*` ×87, `/search` ×65, `/collections/*sort_by*` ×65
- User-agent groups live: `*` (line 3), `adsbot-google` (line 2216). `Sitemap:` line 2214
- Malformed: line 25 `Disallow: /*/*?*ls=*&ls=*'}}` (repeats)
- 0 occurrences of `Disallow: /cart`, `/checkout`, `/checkouts/`, `/account`, `/carts` in the `*` group
- Root cause (local `shopify_projects/electricalsone-theme/templates/robots.txt.liquid`, last commit 0e7cac4): the custom `{{ 'Disallow: …' }}` list is inside `{% for rule in group.rules %}`; typo `{{'Disallow: /*/*?*ls=*&ls='}}*'}}`; `' AhrefsBot'` has a leading space; `{% else group.user_agent.value == 'AhrefsSiteAudit' %}`

## 3. Sitemaps

| Child sitemap | URLs |
|---|---|
| products_1 | 793 |
| collections_1 | 68 |
| pages_1 | 35 |
| articles_1 | 27 |
| blogs_1 | 1 |
| agentic_discovery | 1 (`/agents.md`) |

## 4. Page sample (status · HTML KB · title len · desc len · H1 count · canonical self · words · alt-missing/imgs · schema)

```
200 511KB  /                          T 70 D 324 H1 1 can ok   imgs 60 (60 lazy, 0 alt-missing)  Organization×2 WebSite SearchAction
200 1427KB /collections/lamp-holders  T 49 D 146 H1 1 ok W5519 2/39  Breadcrumb FAQPage(6)
200 1836KB /collections/led-bulbs     T 65 D 127 H1 1 ok W2988 1/52  Breadcrumb FAQPage(8)
200 1647KB /collections/ceiling-rose  T 57 D 155 H1 1 ok W1930 1/31  Breadcrumb FAQPage(26)
200 1236KB /collections/led-transformers T 50 D 132 H1 2 ['LED Transformers','LED Transformers & Drivers']
200 1454KB /collections/led-transformer  T 64 D 160 H1 1 ['Transformers & Adapters']
200 775KB  /collections/weekly-promotion T 87 D 242 H1 1
200 1436KB /collections/component-2   T 29 D 0   H1 1 ['Component 2']
200 1849KB /collections/all           T 26 D 0   H1 1 ['Products']
200 604KB  /products/short-arm-half-thin-holder-wall-light  6/60  Product Offer×9
200 511KB  /products/3-core-twisted-…-0-75mm-2  H1 'light Green color 3 Core…'  6/15
200 608KB  /products/e27-es-vintage-threaded-lamp-bulb-holder-chrome  0/67  FAQPage(4)
200 503KB  /products/white-color-screw-less-2-gang-wall-light-switch  6/15
200 567KB  /products/1m-army-green-twisted-cable-e27-base-green-brass-holder  H1 '… ~1710'
200 634KB  /products/brushed-color-retro-barn-light-shades-…  30/67  AggregateRating 5.0 (3)
200 501KB  /products/lamp-holder-e27-b22-bayonet-…  D 320
200 580KB  /products/classic-e27-ceiling-pendant-light-fixture  D 54
200 904KB  /products/ceiling-rose-light-fixing-strap-…  40/161  Offer×24
200 608KB  /collections/lamp-holders/products/e27-es-…  canonical -> /products/e27-es-vintage-threaded-lamp-bulb-holder-chrome
404        /this-page-does-not-exist-xyz
200 512KB  /search?q=e27+holder  no meta robots
200        /policies/refund-policy, /policies/shipping-policy
200 378KB  /pages/contact-us  H1 0
200 373KB  /pages/about-us    H1 2
200        /blogs/news -> 301 /blogs/products ; article Article+Person schema, D 320
```

Feed / test pages (all 200, in sitemap):
```
/pages/transformersss   title "Electricalsone Products" <rss xmlns:g=…>  218KB
/pages/transfomer       same  196KB
/pages/transformers2    same  218KB
/pages/metal-holders-1  same  123KB
/pages/component-3      same  199KB
/pages/fifth-week-promotion-collection  same, EMPTY channel (0 items)
/pages/all-prodcuts     H1 "ALL prodcuts"
/pages/config-product-buy  H1 "Empty Compare"
```

## 5. PDP detail — /products/classic-e27-ceiling-pendant-light-fixture

- Product JSON-LD keys: `@context, @type, brand, description, image, name, offers, sku, url` (no gtin/mpn/aggregateRating)
- Offer keys: `@type, sku, availability, price, priceCurrency, url` (no shippingDetails / hasMerchantReturnPolicy / priceValidUntil)
- Variants (`.js`): 2M/No £11.09 · 2M/Yes £13.79 · 1M/Yes £12.89 · 1M/No £10.19. Page shows £10.19 (cheapest variant default)
- Price markup: `£10.19 GBP &nbsp; <FONT COLOR="ff0000"><small>EXCL .VAT</small></FONT>`
- Copy: "Available!!! Estimate Delivery Standard delivery times:2-4 days(UK),7-15 days(Europe)… Only 800 items in stock!… Couldn't load pickup availability Refresh"
- Fetch 1 returned body `local_rate_limited` (18 bytes); refetched after 20s backoff (595,362 bytes)

## 6. Homepage

- H1 "Professional Lighting Components"; H2 ×11, H3 ×63; 2,134 words
- Title "Wholesale LED lights & bulbs UK's Largest Supplier | Electricalsone UK"
- Meta description 324 chars
- 36 external scripts (29 same-origin, 4 cdn.shopify, 1 shop.app, 1 jsdelivr), 48 inline scripts, 18 stylesheets, 24 `<style>` blocks
- JS 600 KB + CSS 179 KB (uncompressed); 0 render-blocking scripts in `<head>`
- 474 country entries (237 countries ×2)
- Tracking: GTM-5M9B69L, G-2J8HTMWT2Q, G-03Z7F2C3X7, Clarity, Judge.me (66 `jdgm-` refs). See the 2026-12-08 GA4 report
- No "delivery", "VAT", "returns" or "reviews" text on the homepage

## 7. PageSpeed Insights

```
mobile/desktop: ERROR Quota exceeded for quota metric 'Queries' … pagespeedonline.googleapis.com
```
Not tested. Re-run manually.

Raw working files (temporary, not tracked): scratchpad `es/` folder (home.html, robots.txt, sitemaps, cols.json, prods.json, misc.json, junk.json).

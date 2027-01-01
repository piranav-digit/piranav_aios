# Evidence — LED Sone FR schema + AI-search audit — 2027-01-01

Request (Piranav): "not yet now verify theme's schema's collection product and home page prepare for 2027 and ai searchable wise..!"
Prompt saved first: `prompts/seo/shopify-schema-ai-search-readiness-audit.md` (commit e4684f0) + PROMPT_REGISTER row.
Report: `reports/ledsone-fr/ledsone-fr-schema-ai-search-audit-2027-01-01.md`.

Raw data:
- `ledsone-fr-schema-2027-01-01/jsonld-server-2027-01-01.json` — every JSON-LD block from server HTML of the 3 pages.
- `ledsone-fr-schema-2027-01-01/robots-2027-01-01.txt` — live robots.txt (123 lines, `User-agent: *` + adsbot-google only).
Key proofs:
- Product offers availability counter: `{'http://schema.org/farce': 18}`.
- `locales/fr.json` → products.product.instock = 'farce', outstock = 'hors de gamme'; en.default = 'instock'/'outstock'.
- Rendered DOM adds Judge.me Product `{"@id":"…/plafonnier-semi-encastre-style-ancien#product","aggregateRating":{"ratingValue":4.73,"reviewCount":11}}`; theme Product has no @id.
- Admin GraphQL: product ~1653 variants barcodes = []; first 100 active products: 0 barcodes; vendor "LED Sone FR".
- HTML sizes: home 1,638,267 B, collection 1,658,080 B, product 1,616,085 B.
- /llms.txt 200 (76 lines, Shopify agent guide/UCP); /llms-full.txt 200; sitemap includes sitemap_agentic_discovery.xml → /agents.md.
Read-only: no theme, admin or data change.

## Fix 1 + 2 applied (Piranav: "ok but before it not break my current theme right ..!" → safety explained → done)
- `sections/main-product.liquid` + `sections/main-product-layout-2.liquid`, inside the JSON-LD block only:
  - availability `http://schema.org/{{ 'products.product.instock' | t }}…` → `https://schema.org/{% if variant.available %}InStock{% else %}OutOfStock{% endif %}` (no translation dependency).
  - added `"@id": {{ request.origin | append: product.url | append: '#product' | json }}` (same @id Judge.me uses).
  - diff = exactly these lines (2 × 2). `locales/fr.json` NOT touched (visible label fix = plan item 6).
- Commit 1c349e7, pushed `--only` both files after fresh pull.
Verified live:
- Product ~1653 (server HTML): 0 JSON errors; @id `…/plafonnier-semi-encastre-style-ancien#product`; availability `{'https://schema.org/InStock': 18}`; "farce" left = 0.
- Product 2 (`malleable-cast-thread-iron-pipe-conduit-lighting-pipe-fitting`): @id set, `{'https://schema.org/InStock': 4}`.
- Rendered DOM: 2 Product blocks (theme + Judge.me) share the same @id → one entity with offers + aggregateRating 4.73.
- Page unchanged (`after-fix-1366.png`); buy test: Rouge/Oui €21,69, qty 2, cart 2x 43.38 EUR, cleared.
- Google Rich Results Test not run from here (browser tool of Google) — Piranav to run: https://search.google.com/test/rich-results?url=https%3A%2F%2Fledsone.fr%2Fproducts%2Fplafonnier-semi-encastre-style-ancien

## Fix — BreadcrumbList + CollectionPage/ItemList (Piranav: "ok")
- `snippets/breadcrumbs.liquid` (+46 lines): BreadcrumbList JSON-LD for product + collection templates only, mirrors the visible breadcrumb (Maison > [collection] > product; direct product URL = Maison > product).
- `sections/main-collection-product.liquid` (+31 lines, inside `paginate`): CollectionPage (@id #collection, name, url, description ≤300 chars, inLanguage, isPartOf WebSite) + ItemList of products on the current page (positions continue across pages).
- Only additions (77 lines), nothing removed. Commit 70a1bef, pushed `--only` after fresh pull.
Verified live (server HTML, 0 JSON errors on all):
| Page | Schema |
|---|---|
| /collections/lampes-suspendues | Organization, Breadcrumb [Maison > Lampes suspendues], CollectionPage 15 items pos 1–15 (fr, desc), FAQPage |
| …?page=2 | same, positions 16–30 |
| /collections/ip67-transformateur-led | Organization, Breadcrumb, CollectionPage 15 items, FAQPage |
| /products/plafonnier-semi-encastre-style-ancien | Organization, Breadcrumb [Maison > product], Product, FAQPage |
| /collections/lampes-suspendues/products/… | Breadcrumb [Maison > Lampes suspendues > product] |
| / (home) | Organization only (unchanged) |
- Exactly 1 BreadcrumbList per page. Filtered URL `?filter.v.price.lte=20`: 83 products found, filter chip shown, schema 15 items (`collection-filter-1366.png`). Buy test 390: cart 2x 43.38 EUR, cleared.

## Fix — blog + article schema (Piranav: "ok")
Files (commit 7f77b55, pushed `--only` after fresh pull; diff 99+ / 34−, only inside JSON-LD blocks + breadcrumb condition):
- `sections/main-article.liquid` + `sections/main-article-portfolio.liquid`: Article → BlogPosting with `@id` #article, `mainEntityOfPage` = article URL (was homepage via empty `page.url`), `description` (excerpt or first 160 chars), `inLanguage`, `dateModified` (article.updated_at), `isPartOf` Blog, publisher url + logo (`settings.logo_image_desktop`, fallback shop.brand.logo).
- `sections/main-blog.liquid`: Blog schema (inside paginate) with BlogPosting list of current page.
- `snippets/breadcrumbs.liquid`: BreadcrumbList extended to article (Maison > blog > article) and blog templates.
Verified live, 0 JSON errors:
| Page | Schema |
|---|---|
| article table-à-manger | Breadcrumb [Maison > News > article], BlogPosting page = own URL, modified 2026-07-31, desc 160, logo yes, fr |
| article petite-cuisine-2026 | same, modified 2026-12-17 |
| /blogs/news + ?page=2 | Blog [News, 12 posts] |
| /collections/lampes-suspendues | unchanged (Breadcrumb, CollectionPage, FAQPage) |
- Blog listing has no visible breadcrumb (heading section doesn't render it) → no BreadcrumbList there (schema mirrors visible content, correct).
- Pages unchanged: article H1 + 8,089 chars body (`article-after-1366.png`), blog 12 cards (`blog-after-1366.png`).
Open (admin/content, Piranav decision): 60–80 vs 75–90 cm conflict, blog title "News" → French + meta description, 2 empty blogs (/blogs/guide, /blogs/comment-choisir-…).

## Fix — old article microdata removed (Piranav screenshot: Tiny SEO showed 2 × BlogPosting → "ok")
- Cause: `sections/main-article.liquid` (10 attrs) + `main-article-portfolio.liquid` (5 attrs) had microdata `itemscope itemtype=BlogPosting`, `itemprop=headline/image/author/articleBody/datePublished` → a second, incomplete BlogPosting next to the JSON-LD one. No CSS/JS used these attributes.
- Change: attributes removed only (no text/elements). Commit c55a1d6, pushed `--only` after fresh pull.
- Verified live `/blogs/news/noel-2026-et-nouvel-an-2027-idees`: microdata attrs 0; JSON-LD = Organization, BreadcrumbList, FAQPage (7 Q, all visible, written in article content), BlogPosting; 0 errors; 1 H1; author still shown; page renders (`noel-after-1366.png`).

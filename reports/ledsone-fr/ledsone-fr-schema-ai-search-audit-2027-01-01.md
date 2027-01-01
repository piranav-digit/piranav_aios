# LED Sone FR — structured data (schema) + AI-search readiness audit — 2027-01-01

Store: ledsone.fr (jedsz8-km), live theme `mega-store 1.0` #129671528523 (Umino). READ-ONLY audit — nothing changed.
Prompt: `prompts/seo/shopify-schema-ai-search-readiness-audit.md`.
Pages: home `/` · collection `/collections/lampes-suspendues` · product `/products/plafonnier-semi-encastre-style-ancien` (18 variants, 11 reviews, FAQ).
Method: server HTML (curl) + rendered DOM (headless Chrome) for app-injected JSON-LD; theme source grep; Admin GraphQL (barcodes).

## 1. What each page outputs today

| Page | Schema blocks | Source |
|---|---|---|
| Home | `Organization` only | `snippets/header.liquid` (on every page) |
| Collection | `Organization`, `FAQPage` (6 Q) | header + custom-liquid section in `templates/collection.json` |
| Product | `Organization`, `Product` (theme), `FAQPage` (5 Q), `Product` #2 with `aggregateRating` 4.73 / 11 | header, `sections/main-product.liquid` L1771, `snippets/product-faq-ui.liquid`, Judge.me app (JS) |

## 2. Findings

### Product (most important — Google Shopping, rich results, AI shopping answers)
| # | Finding | Severity | Where |
|---|---|---|---|
| P1 | **availability = `http://schema.org/farce` on all 18 offers** → invalid; Google cannot read stock. Cause: schema takes the word from translations; `locales/fr.json` `products.product.instock` = "farce", `outstock` = "hors de gamme" (machine-translated technical keys). Even English default "instock" would be invalid (must be `InStock`). | 🔴 Critical | `sections/main-product.liquid` L1794, `sections/main-product-layout-2.liquid` L1742 |
| P2 | **Two separate Product entities**: theme Product has no `@id`; Judge.me adds Product `@id …#product` with the rating. Rating not attached to the product that has price/offers → review stars less likely. | 🔴 High | main-product.liquid |
| P3 | Only 1 image (featured); Google recommends several. | 🟠 Medium | main-product.liquid |
| P4 | No `shippingDetails` / `hasMerchantReturnPolicy` (Merchant listing). Page states 5–7 days FR, 7–15 EU, 30-day returns. | 🟠 Medium | main-product.liquid (or Organization-level return policy) |
| P5 | No `itemCondition`, no product-level `sku`, no `gtin`/`mpn`. **0 barcodes on first 100 active products** (Admin). | 🟠 Medium (data) | product data |
| P6 | 18 variants listed as flat offers; no `ProductGroup` / `hasVariant` / `variesBy` (colour, bulb). | 🟡 Low–Med | main-product.liquid |
| P7 | Brand = vendor; spelled "LED Sone FR" and "LEDSone FR" across products. | 🟡 Low (data) | product vendor field |
| P8 | `FAQPage` present and matches visible FAQ ✅ (Google shows FAQ rich results only for gov/health sites since 2023, but AI engines use it). | ✅ | product-faq-ui.liquid |

### Collection
| # | Finding | Severity |
|---|---|---|
| C1 | No `BreadcrumbList` (site-wide: no breadcrumb schema anywhere, though product pages show a visible breadcrumb). | 🟠 Medium |
| C2 | No `CollectionPage` / `ItemList` (optional, helps AI understand the listing). | 🟡 Low |
| C3 | `FAQPage` 6 Q ✅; meta description good French ✅; title has "Ledsone – LED Sone FR" brand twice. | ✅ / 🟡 |

### Home / site-wide
| # | Finding | Severity |
|---|---|---|
| H1 | `Organization` weak: no `logo`, no contact; `sameAs` has 7 empty strings + generic `https://uk.pinterest.com/` + UK Facebook page. | 🟠 Medium |
| H2 | No `WebSite` schema (site name / search). | 🟡 Low–Med |
| H3 | `locales/fr.json` "farce" / "hors de gamme" also used by the quick-view stock label (`snippets/content-bottom.liquid`) → customers can see "farce". | 🟠 Medium (visible) |
| H4 | HTML size ~1.6 MB per page (home 1.64 MB, collection 1.66 MB, product 1.62 MB) — heavy for crawlers/AI fetchers and speed. | 🟠 Medium |

### AI-search readiness (2027)
| Check | Result |
|---|---|
| `<html lang="fr">`, 1 H1, canonical, French title + meta description on all 3 pages | ✅ |
| robots.txt (Shopify default): no block on GPTBot / OAI-SearchBot / PerplexityBot / Google-Extended / ClaudeBot → all allowed | ✅ |
| sitemap.xml incl. `sitemap_agentic_discovery.xml` → `/agents.md` | ✅ (Shopify) |
| `/llms.txt`, `/llms-full.txt` (Shopify agent guide, UCP `/.well-known/ucp`, MCP endpoint) | ✅ (Shopify-managed) |
| hreflang | none — fine for a single-language FR store |
| English text on French pages (tabs, FAQ heading, "In Stock", "People Also Bought", compare texts, viewing counter) | ⚠️ mixed language weakens AI/French relevance — Step 2 list |
| Product facts as plain text (description, spec table, FAQ) | ✅ |

## 3. Fix plan (needs Piranav approval — nothing done yet)
| Prio | Fix | Type | Files | Effort |
|---|---|---|---|---|
| 1 | availability → fixed `https://schema.org/InStock` / `OutOfStock` (no translation) | theme code | main-product.liquid, main-product-layout-2.liquid | 5 min |
| 2 | Add `"@id": "<url>#product"` to theme Product → merges Judge.me rating | theme code | same | 5 min |
| 3 | Product: all images, `sku`, `itemCondition` New, `seller`, `shippingDetails` (FR/EU days), `hasMerchantReturnPolicy` (30 days, FR) — values to confirm | theme code | same | 30 min |
| 4 | `BreadcrumbList` on product + collection | theme code | breadcrumb section/snippet | 20 min |
| 5 | Organization: logo, clean `sameAs` (only real FR profiles — Piranav to give URLs), + `WebSite` | theme code | snippets/header.liquid | 20 min |
| 6 | fr.json stock labels → "En stock" / "Rupture de stock" | text | locales/fr.json | 5 min |
| 7 | `ProductGroup` + `hasVariant` | theme code | main-product.liquid | 1–2 h |
| 8 | `CollectionPage` + `ItemList` | theme code | main-collection-product | 30 min |
| 9 | EAN/GTIN (or MPN) in variant barcodes; one vendor spelling | data (team) | Shopify admin | team |
| 10 | HTML weight 1.6 MB investigation | perf | apps / inline scripts | separate task |
| 11 | English → French strings | text | Step 2 list | — |

Test after each fix: Google Rich Results Test + Schema Markup Validator on the 3 URLs; buy test on product page.

## 4. Collection page deep check (follow-up, 2 collections: lampes-suspendues, ip67-transformateur-led)
| Check | lampes-suspendues | ip67-transformateur-led | Status |
|---|---|---|---|
| Schema blocks | Organization, FAQPage (6 Q) | Organization, FAQPage (3 Q) | — |
| FAQ schema matches visible FAQ | 6/6 | 3/3 | ✅ |
| BreadcrumbList (visible "Maison / …" exists) | missing | missing | ❌ |
| CollectionPage + ItemList (15 products on page 1) | missing | missing | ❌ (recommended) |
| H1 unique, French | "Lampes suspendues" | "IP67 Transformateur LED" | ✅ |
| Title | "… \| Ledsone – LED Sone FR" (brand twice) | OK | 🟡 |
| robots meta | index, follow | index, follow | ✅ |
| Canonical page 2 | self (`?page=2`) | — | ✅ correct |
| Canonical filtered URL | → base collection | — | ✅ |
| Intro / SEO text | ~3,780 words | — | ✅ strong for AI |
| Product links in grid | `/collections/<c>/products/<p>` (Shopify "within collection" URLs; product canonical = `/products/<p>`) | same | 🟡 low — cleaner to link `/products/<p>` |
| Organization (site-wide) | weak (no logo, empty sameAs) | same | 🟠 (plan item 5) |

## 5. Blog (follow-up) — blog `/blogs/news` (86 articles in sitemap) + article `/blogs/news/comment-choisir-la-suspension-parfaite-pour-votre-table-a-manger`
### Article page — `Article` JSON-LD from `sections/main-article.liquid`
| # | Finding | Severity |
|---|---|---|
| B1 | `mainEntityOfPage.@id` = `https://ledsone.fr` (homepage) on every article — uses `page.url`, which is empty on articles. Should be the article URL. | 🔴 High |
| B2 | No `dateModified` (only datePublished 2025-02-19). Freshness signal for Google + AI engines. No visible date on page either. | 🟠 Medium |
| B3 | No `description` (article excerpt empty → field skipped). | 🟡 Low–Med |
| B4 | `publisher` has no `logo` (`settings.share_image` not set). | 🟠 Medium |
| B5 | `author` Person "Dan Chen" (shown on page 10×), no `url` / author page → weak E-E-A-T for 2027 AI answers. | 🟡 Low–Med |
| B6 | No BreadcrumbList on article / blog (visible breadcrumb exists; my snippet covers product + collection only). | 🟠 Medium |
| B7 | **Content conflict**: meta description says "entre 60 et 80 cm", article text says "75 et 90 cm". AI/Google may quote either. | 🟠 Medium (content) |
| B8 | `articleBody` = full 7,985-char text in schema (fine, duplicates content). Title, canonical, og:article, 1 H1 ✅. HTML 540 KB (lighter than shop pages). | ✅ |
### Blog listing `/blogs/news`
| # | Finding | Severity |
|---|---|---|
| L1 | Title "News" (English), meta description = generic homepage text, **no H1**, no `Blog` schema. | 🟠 Medium |
| L2 | 2 extra empty blogs return 200 and are in `sitemap_blogs_1.xml`: `/blogs/guide`, `/blogs/comment-choisir-la-suspension-parfaite-pour-votre-table-a-manger` (0 articles) → thin pages. | 🟡 Low–Med (admin) |
### Fix plan (blog)
| Prio | Fix | Type |
|---|---|---|
| 1 | Article: `mainEntityOfPage` = article URL, add `dateModified`, `description` fallback (first 160 chars), publisher logo (theme logo), `BlogPosting` type, author `url` optional | theme code `sections/main-article.liquid` (+ `main-article-portfolio.liquid`) |
| 2 | BreadcrumbList for article + blog (extend `snippets/breadcrumbs.liquid`) | theme code |
| 3 | Blog listing: `Blog` schema + visually-hidden/visible H1 | theme code |
| 4 | Blog "News" → French title + own meta description | admin content |
| 5 | Fix 60–80 vs 75–90 cm conflict in the article | content |
| 6 | Hide/delete the 2 empty blogs | admin (owner decision) |

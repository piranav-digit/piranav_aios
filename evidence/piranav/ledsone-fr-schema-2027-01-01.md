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

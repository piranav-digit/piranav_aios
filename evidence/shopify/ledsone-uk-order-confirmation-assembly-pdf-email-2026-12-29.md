# Evidence — LEDSone UK Order Confirmation: Assembly Instructions PDF

**Requirement ID:** SHOP-EMAIL-ASSEMBLY-PDF-2026-12-29-001
**Date:** 2026-12-29
**Source:** Piranav's implementation report `Shopify_Assembly_Instructions_Email_Implementation_Report.docx` (Downloads, 645,591 bytes, 17:52). **Moved** to `docs/shopify/ledsone-uk-order-confirmation-assembly-instructions-email-2026-12-29.docx`.

## What the report records
- Product metafield `custom.assembly_instructions_pdf_link` (URL) created and filled in on product **Industrial 8-Way Spider Chandelier 2m Adjustable ~6269** (Shopify Files CDN PDF).
- Liquid block (28 code items) added to **Order confirmation** customer notification HTML.
- Test email received (Gmail, 17:29): "Assembly instructions" heading, product ~6269, blue "Download assembly instructions (PDF)" button, above the footer with sales@ledsone.co.uk.

## Extraction done by Claude
- Text read with python-docx: 142 lines, 3 tables (summary, 28-row line-by-line, 7 Liquid filters), 4 images (`word/media/image1–4.png`).
- Images checked: image2 = product metafield on ~6269, image4 = rendered email.
- Code + explanation copied to `docs/shopify/ledsone-uk-order-confirmation-assembly-instructions-email-2026-12-29.md` (balanced: 1 START / 1 END marker; capture/for/if/endif/endfor/endcapture/if/endif).

## Code review notes
- Safe fallback: `.value | default: field`. `escape` is applied to the title and the URL.
- Section is hidden when there are no PDFs, so other orders are unaffected.
- Risk: accepting Shopify's "updated default template" notice would overwrite the custom block. Keep the .md copy as backup.

## Not verified by Claude
The live notification template, PDF opening and the multi-product/no-PDF test cases. The report does not cover them, and Claude has no admin/CLI access to ledsone.myshopify.com.

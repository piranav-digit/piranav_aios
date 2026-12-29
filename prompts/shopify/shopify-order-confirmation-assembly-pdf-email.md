# Prompt — Shopify Order Confirmation: Assembly Instructions PDF Buttons

**Category:** shopify / customer notifications
**Created:** 2026-12-29
**Requirement ID:** SHOP-EMAIL-ASSEMBLY-PDF-2026-12-29-001
**First use:** LEDSone UK (ledsone.co.uk). Report: `docs/shopify/ledsone-uk-order-confirmation-assembly-instructions-email-2026-12-29.docx`

## Prompt

> On the Shopify store [STORE], add an "Assembly instructions" section to the **Order confirmation** customer notification email. For each ordered product that has an assembly-instructions PDF URL, show the product title and a "Download assembly instructions (PDF)" button. Skip products without a URL. Hide the whole section if no line item has a URL.
>
> **Data:** product metafield `custom.assembly_instructions_pdf_link`, type One → URL (Settings → Custom data → Products). The PDF is uploaded to Shopify Files and the CDN URL is pasted into each product.
>
> **Where:** Settings → Notifications → Customer notifications → Order confirmation → Edit code (HTML body). Insert the block at the chosen position (e.g. after the shipping/billing info, before the footer).
>
> **Technical constraints:**
> 1. Loop `line_items`. Read `line.product.metafields.custom.assembly_instructions_pdf_link`, use `.value | default: field | strip`, and skip it if blank.
> 2. Build the buttons inside `{% capture %}`, `strip` the result, and render the outer section only if it is not blank.
> 3. Email-safe HTML: `role="presentation"` tables, inline styles, `bgcolor` + `mso-padding-alt` for Outlook, and the theme's `row section` / `section__cell` / `container` classes so the block matches the template.
> 4. `escape` the product title and the URL.
> 5. Save a copy of the current template before editing. Do not accept Shopify's "updated default template" while customised code is in place unless you first review the diff.
>
> **Verify:** test order with (a) 1 product with a PDF, (b) no PDF, (c) mixed, (d) 2+ products with PDFs. Each button must open the correct PDF. Check the email on desktop and mobile.
>
> **Output:** the Liquid block, a placement note, the test checklist result, and AIOS evidence/validation.

## Reference code
The full Liquid block and a line-by-line explanation are in `docs/shopify/ledsone-uk-order-confirmation-assembly-instructions-email-2026-12-29.md`.

# LEDSone UK — Order Confirmation Email: Assembly Instructions PDF Buttons

**Date:** 2026-12-29
**Requirement ID:** SHOP-EMAIL-ASSEMBLY-PDF-2026-12-29-001
**Store:** LEDSone UK (ledsone.co.uk; the email footer shows sales@ledsone.co.uk)
**Full report (with 4 screenshots):** `docs/shopify/ledsone-uk-order-confirmation-assembly-instructions-email-2026-12-29.docx` (moved from Downloads; original name `Shopify_Assembly_Instructions_Email_Implementation_Report.docx`)
**Prompt:** `prompts/shopify/shopify-order-confirmation-assembly-pdf-email.md`

This .md is the searchable text companion of the .docx. Source of truth for the code = this file plus the live Shopify notification template.

## 1. What it does
When an ordered product has a PDF URL in its `custom.assembly_instructions_pdf_link` metafield, the Order confirmation email shows an **Assembly instructions** H3 with the product title and a blue **Download assembly instructions (PDF)** button for that product. Products without a URL are skipped. If no product has a URL, the whole section is hidden.

## 2. Configuration
| Item | Value |
|---|---|
| Metafield name | Assembly instructions PDF link |
| Namespace.key | `custom.assembly_instructions_pdf_link` |
| Owner / type | Product / One → URL |
| Where values live | Each product → Product metafields. PDFs are hosted on Shopify Files (`cdn.shopify.com/s/files/1/0250/4094/5248/files/...`) |
| Example product | Industrial 8-Way Spider Chandelier 2m Adjustable ~6269 (PDF `CRFF2008BM…`) |
| Email template | Settings → Notifications → Customer notifications → **Order confirmation** → HTML body |

Steps: Settings → Custom data → Products → create/confirm the definition → paste the PDF URL into each product → Save → insert the Liquid block in the Order confirmation HTML → Save.

## 3. Screenshots (inside the .docx)
1. Metafield definition (Assembly instructions PDF link, URL type)
2. Product ~6269 with the PDF URL filled in
3. Order confirmation notification editor
4. Rendered test email: "Assembly instructions", product ~6269, blue PDF button (Gmail, sent by Piranav)

## 4. Liquid code (as implemented)
```liquid
<!-- START: Assembly instructions PDF buttons -->
{% capture assembly_instruction_links %}
  {% for line in line_items %}
    {% assign pdf_field = line.product.metafields.custom.assembly_instructions_pdf_link %}
    {% assign pdf_url = pdf_field.value | default: pdf_field | strip %}
    {% if pdf_url != blank %}
      <p style="margin: 20px 0 10px; font-size: 16px; font-weight: bold; color: #333333;">
        {{ line.product.title | default: line.title | escape }}
      </p>
      <table role="presentation" border="0" cellpadding="0" cellspacing="0"
        style="margin: 0 0 20px;">
        <tr>
          <td align="center" bgcolor="#0057B8"
            style="background-color: #0057B8; border-radius: 5px; mso-padding-alt: 14px 22px;">
            <a href="{{ pdf_url | escape }}"
              target="_blank"
              style="display: inline-block; padding: 14px 22px; border: 1px solid #0057B8; border-radius: 5px; font-family: Arial, sans-serif; font-size: 14px; font-weight: bold; line-height: 20px; color: #ffffff; text-decoration: none; text-align: center; mso-padding-alt: 0;">
              Download assembly instructions (PDF)
            </a>
          </td>
        </tr>
      </table>
    {% endif %}
  {% endfor %}
{% endcapture %}
{% assign assembly_instruction_links = assembly_instruction_links | strip %}
{% if assembly_instruction_links != blank %}
  <table role="presentation" class="row section">
    <tr>
      <td class="section__cell">
        <center>
          <table role="presentation" class="container">
            <tr>
              <td>
                <h3>Assembly instructions</h3>
                {{ assembly_instruction_links }}
              </td>
            </tr>
          </table>
        </center>
      </td>
    </tr>
  </table>
{% endif %}
<!-- END: Assembly instructions PDF buttons -->
```

## 5. How the logic works
| Step | Code | Why |
|---|---|---|
| 1 | `capture assembly_instruction_links` | Holds the buttons HTML in a variable so it can be checked before output |
| 2 | `for line in line_items` | Checks every product in the order |
| 3 | `pdf_field.value \| default: pdf_field \| strip` | Works whether the metafield returns an object or a string; trims spaces |
| 4 | `if pdf_url != blank` | No URL means no button for that product |
| 5 | `line.product.title \| default: line.title \| escape` | Product title, with a fallback to the line-item title, HTML-escaped |
| 6 | `role="presentation"` table + `bgcolor` + `mso-padding-alt` | Email-safe button that also renders in Outlook |
| 7 | `assembly_instruction_links \| strip` + `!= blank` | Outer section only if at least one button was built |
| 8 | `row section` / `section__cell` / `container` | Uses Shopify's notification layout classes, so the block matches the email width |

Filters used: `capture`, `for`, `assign`, `default`, `strip`, `blank`, `escape`.

## 6. Test checklist (from report)
- [x] Single product with a PDF: section, title and button show (screenshot 4)
- [ ] Button opens the correct PDF (not stated in report)
- [ ] Product without a PDF: no button
- [ ] Mixed order: only eligible products appear
- [ ] 2+ eligible products: each button opens its own PDF
- [ ] Desktop + mobile + common email clients (Outlook)

## 7. Notes / boundaries
- The report says it does not independently verify the live store, the PDF contents or inbox delivery. The screenshot is one test email.
- The right PDF must be on the right product. An empty metafield means no button, by design.
- Save a copy of the current template before editing. The editor shows Shopify's "updated default template available" notice: do not accept it blindly, or the custom block may be lost.
- The button uses `target="_blank"`. Fine for emails.
- Possible next step: add the same block to the **Shipping confirmation** email, and translate the label if FR/DE stores reuse it.

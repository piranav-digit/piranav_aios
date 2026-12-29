---
name: ledsone-de-energy-label-global-css-2026-12-29
description: Validation for LEDSONE-DE-2026-12-29-001 — energy-label-card.css loaded globally in ledsone_de layout/theme.liquid
metadata:
  type: validation
  project: ledsone_de
  date: 2026-12-29
---

# Validation: ledsone_de energy label global CSS (2026-12-29)

| # | Check | Result |
|---|---|---|
| 1 | `git diff layout/theme.liquid`: only 2 lines added (comment + stylesheet_tag) | PASS |
| 2 | New line sits after `render 'head-assets'`, so it comes after `base.css` (`head-assets.liquid:322`) | PASS |
| 3 | `shopify theme check`: no new offenses on the new lines. 5 older offenses in theme.liquid (MissingAsset/AssetPreload L48–50, RemoteAsset L59/L207) are unrelated | PASS |
| 4 | Asset exists: `assets/energy-label-card.css` | PASS |
| 5 | Popup injection keeps head CSS: theme.js injects section HTML into the existing document, so a `<head>` stylesheet applies to injected `.elc-*` markup | PASS (static) |
| 6 | Files changed: 1 theme file (+3 AIOS docs) | PASS |
| 7 | Browser test on a duplicate theme: header search "102" shows a small arrow badge and an underlined Produktdatenblatt link with the PDF icon | PENDING — not pushed |
| 8 | Regression: collection, /search and cart energy labels unchanged | PENDING — browser |
| 9 | Recommendations, wishlist and recently-viewed cards styled | PENDING — browser |

**Overall:** static PASS. Browser checks are OPEN until the change is pushed to a duplicate theme.

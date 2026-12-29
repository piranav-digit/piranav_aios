---
name: ledsone-de-energy-label-global-css-fix-2026-12-29
description: Evidence for loading energy-label-card.css globally in layout/theme.liquid to fix the broken energy label badge in the header predictive-search popup (and other product-item sections)
metadata:
  type: evidence
  project: ledsone_de
  date: 2026-12-29
  requirement_id: LEDSONE-DE-2026-12-29-001
---

# Evidence: Energy Label CSS Loaded Globally — ledsone_de (2026-12-29)

## Symptom (Piranav screenshot, 2026-12-29)

Typing "102" in the header search showed product cards in the popup ("WEITERE ERGEBNISSE" button) with:
- the energy badge as a large black pill button with a small red "G"
- "Produktdatenblatt" as plain text, with no underline and no PDF icon

## Root cause

| Item | Finding |
|---|---|
| Popup source | `assets/theme.js:4223` picks `search-predictive-grid` (popup) or `search-predictive-list` and fetches it via the Section Rendering API (`&section_id=`). It then injects the `#shopify-section-<id>` innerHTML into `[data-predictive-search]` |
| Card markup | `sections/search-predictive-grid.liquid` renders `product-item` → `snippets/product-item.liquid:555` → `energy-label-card` |
| Missing CSS | `energy-label-card.css` was loaded only in `main-search.liquid`, `main-collection-product.liquid` and `main-cart-items.liquid`. The 2026-11-02 fix covered the full `/search` page, not the popup |
| Same gap elsewhere | Sections and snippets that render `product-item` without the CSS: horizontal-menu, page-recently-viewed, page-wishlist, product-recommendations, products-recently-viewed, search-predictive-grid, shop-the-look, collection-sidebar, lookbook-card, menu-splits, product-carousel-layout, product-grid-layout, search-popup, top-search |

## Fix (Option B — approved by Piranav)

`shopify_projects/ledsone_de/layout/theme.liquid`, directly after `{%- render 'head-assets' -%}` (which loads `base.css`):

```diff
     {%- render 'head-assets' -%}
+    {%- comment -%} piranav 2026-12-29: energy label card CSS loaded globally — product-item renders energy-label-card in predictive search, recommendations, wishlist, recently viewed {%- endcomment -%}
+    {{ 'energy-label-card.css' | asset_url | stylesheet_tag }}
```

- 1 file and 1 functional line. No section, snippet or CSS edits.
- The existing per-section loads remain as harmless duplicates: the same asset URL is fetched once and cached.
- The CSS (about 3 KB, render-blocking) is now on every page. This is accepted for full coverage.

## Not done / out of scope

- **Not pushed** to Shopify. Local theme file only.
- Local `theme.liquid` was not re-pulled from live before the edit. Pull live and diff first, so a stale local copy does not overwrite live.
- The hard-coded red "G" badge (`energy-label.liquid:60`, `energy-label-card.liquid:48` ignore `custom.energy_class`) is a separate open question for Piranav.

## Links

- Prompt: `prompts/shopify/ledsone-de-search-energy-label-css-fix.md` (Phase 2 section)
- Validation: `validation/piranav/ledsone-de-energy-label-global-css-2026-12-29.md`
- Prior: `evidence/shopify/ledsone_de/energy-label-search-css-fix-2026-11-02.md`

---
name: ledsone-de-search-energy-label-css-fix
description: Fix energy label CSS breaking on search results page when shared product-item snippet renders without its CSS being loaded
metadata:
  type: prompt
  category: shopify
  project: ledsone_de
  date: 2026-11-02
---

# Prompt: Fix Energy Label CSS on Search Results Page

## Context

The ledsone_de theme uses a shared `product-item.liquid` snippet across collection pages, search results, wishlist, and recommendations. An energy label snippet (`energy-label-card.liquid`) is rendered inside `product-item.liquid`. The CSS file (`energy-label-card.css`) was only loaded on the collection page section — not on the search section. This caused the badge button to inherit the theme's default button styles (black oval) on search results.

## Task

1. Find the search results section file (`sections/main-search.liquid`)
2. Add `{{ 'energy-label-card.css' | asset_url | stylesheet_tag }}` at the top alongside existing stylesheet_tag lines
3. In `assets/energy-label-card.css`, add `!important` to all `.elc-trigger` properties that the theme button styles could override: `display`, `background`, `border`, `border-radius`, `padding`, `margin`, `line-height`, `box-shadow`, `min-width`, `min-height`, `width`, `height`

## Key Constraints

- Do NOT add a gate/condition — load the CSS unconditionally on search
- Do NOT touch `snippets/energy-label-card.liquid` or `snippets/product-item.liquid`
- Only 2 files change: `sections/main-search.liquid` and `assets/energy-label-card.css`
- Push via Shopify CLI: `shopify theme push --only sections/main-search.liquid assets/energy-label-card.css`

## Expected Output

Energy label arrow badge renders with correct styles on search results page. Collection page unaffected.

---

## Phase 2 — Load energy-label-card.css globally (2026-12-29)

### Context

The 2026-11-02 fix loaded `energy-label-card.css` only in `sections/main-search.liquid` (full `/search` page). The **header predictive-search popup** is a different section: `assets/theme.js` (~line 4223) fetches `sections/search-predictive-grid.liquid` (or `search-predictive-list.liquid`) through the Section Rendering API and injects its HTML into `[data-predictive-search]`. That section renders `product-item` → `energy-label-card`, but never loads the CSS. Result: the badge shows as the theme's black pill button and the PDF link has no icon or underline.

The same gap exists in every other section that renders `product-item` without loading the CSS: product-recommendations, products-recently-viewed, page-recently-viewed, page-wishlist, shop-the-look, product-carousel-layout, product-grid-layout, search-popup, top-search.

### Task

1. In `layout/theme.liquid`, directly after `{%- render 'head-assets' -%}` (which loads `base.css`), add:
   `{{ 'energy-label-card.css' | asset_url | stylesheet_tag }}`
2. Do not edit any section file. The existing per-section loads (`main-search`, `main-collection-product`, `main-cart-items`) are harmless duplicates: the browser requests the same URL once and caches it. Remove them later in a separate cleanup only if Piranav asks.

### Key constraints

- One file and one line only: `layout/theme.liquid`
- It must come after `base.css` so the `elc-*` rules win the cascade
- Test on a duplicate DE theme before the live theme
- Push only when Piranav instructs: `shopify theme push --only layout/theme.liquid --theme <duplicate-theme-id>`

### Expected output

Predictive-search popup cards show the small coloured arrow badge and an underlined "Produktdatenblatt" link with the PDF icon, the same as the collection page. Recommendations, wishlist and recently-viewed cards are fixed too. Collection, search and cart pages are unchanged.

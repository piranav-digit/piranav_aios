# LED Sone FR — sold-out variant options visibly marked (2027-01-01)

Reported by Piranav: `/products/applique-murale-vintage-led-eclairage-retro-ajustable` (~2115), variant Chrome out of stock but UI identical.

## Stock (Admin GraphQL, 2027-01-01)
Noir 321/321 · Chrome 0/0 · Cuivre 0/0 · Or rose 99/99 · Nickel satiné 125/125 · Laiton jaune 43 (Non) / 0 (Oui). inventoryPolicy DENY.

## Root cause
Umino `assets/single-product.js` `setAvailability()` correctly sets `data-disabled` on `.bls__option-swatch` (re-runs after each choice) and the ATC shows "Épuisé" + disabled. The theme CSS has no rule for `[data-disabled]` → sold-out options looked in stock. Not caused by the 60dae30 pill redesign (no original rule existed).

## Fix — 811a41c (`assets/custom-inner-demo.css`, CSS only)
Pills `[data-disabled]`: #f9fafb + diagonal line, dashed border, grey text, line-through. `.active[data-disabled]`: #6b7280. Colour circles: opacity .45 + diagonal ::after. Options stay clickable.

## Live check
- Load: Chrome, Cuivre dashed / rgb(156,163,175); others solid.
- Click Chrome → Non, Oui flagged, ATC "Épuisé" disabled. Click Laiton jaune → Oui flagged, ATC "Ajouter au panier".
- Buy flow plafonnier 1366: 2x Rouge / Oui = 43.38 EUR, cart cleared.
- Screenshots: `ledsone-fr-soldout-2027-01-01/` (before-*, preview-*, live-390-*).

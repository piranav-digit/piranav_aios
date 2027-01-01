# LED Sone FR — homepage trust icons (icon-box) — 2027-01-01

Piranav: "ok" to the next step (trust icons + "Livrairson" typo).

## Before
Section `icon_box_TrXPGt` (icon-box, 3 items, container). Raster icons with white squares showing on the grey page; centered text; thin column dividers; middle item had no heading; heading typo "Livrairson rapide"; extra `<br>` lines; 298px tall desktop, 620px on phones. Screenshots `evidence/piranav/ledsone-fr-trust-2027-01-01/before-1366.png`, `before-390.png`.

## Change
- CSS block "trust icons (icon-box) as white cards" in `assets/custom-inner-demo.css`: white card per item (Homingmbh card values: faint border, .04 shadow, 14px, grey hover lift), icon in a 56px white round badge (48px phones) with `mix-blend-mode:multiply` so the icons' white squares disappear, title 700/16px, grey text 14px, left-aligned, 12px gaps, column dividers and margins removed, `<br>` hidden.
- `templates/index.json` (this section's blocks only, JSON compare confirmed every other section identical): "Livrairson rapide" → "Livraison rapide"; middle block heading "" → "Expédition le jour même", description "Expédition le jour même pour toute commande passée avant 14h." → "Pour toute commande passée avant 14h.".
- Commit 3d21b14, pushed `--only` both files (fresh pull first, no live changes).

## Verified live
| Check | 1366 | 390 |
|---|---|---|
| Titles | Livraison rapide · Expédition le jour même · Support en ligne | same |
| Card radius | 14px | 14px |
| Section height | 298 → 200 | 620 → 363 |
| Horizontal scroll | none | none |
Screenshots: `test-1366.png`, `test-390.png`, `live-1366.png`, `live-390.png`.

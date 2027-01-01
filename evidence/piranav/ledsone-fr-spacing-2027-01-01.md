# LED Sone FR — homepage section spacing (unwanted space) — 2027-01-01

Piranav: "there all section unwanted space show why".

## Why (measured live, gap between the visible content of one section and the next, 1366)
73 · 106 · 80 · 126 · 90 · 60 · 60 px — uneven. Causes:
1. My 40px top + 40px bottom section padding stacked on the theme's own section spacing (inner `.bls__section` paddings/margins, e.g. "Produits les mieux notés" padding-bottom 20 from the editor; carousel bottom room 10–26px; heading margins).
2. 4 empty divider sections (`divider_dmUx9r`, `divider_DCU8mG`, 2 UUID dividers, plus `divider_tw88MX`) adding thin grey lines + spacing.
3. Found while fixing: theme sections are `overflow: hidden auto` (vertical scroll boxes); "Catégories populaires" content was 10px taller than its box, so the box was scrolled 10px and its heading was cut at the top (visible on phones).

## Fix (`assets/custom-inner-demo.css`)
- New block "ONE spacing rule for all sections": every homepage section wrapper 28px top/bottom (20px phones) → 56px / 40px between every section; inner theme section padding/margins zeroed; empty divider sections hidden (`:has(>.bls__divider)`); carousels keep shadow room with `padding-bottom:10px; margin-bottom:-10px`; dots sit in flow (28px / 14px above); section titles 24px (16px phones) above content.
- Sections clip sideways only (`overflow-x:clip; overflow-y:visible`) → no scroll box, headings never cut.
- Cleanup (no duplicate truth): 8 older per-section padding rules deleted from the earlier blocks (grey block, bento, banner-with-text, blog); a temporary phone workaround removed again after the real cause was fixed.
Commits 286cb37 and 69ee722, pushed `--only` (fresh pull before each).

## Verified live
| Width | Gaps between the 10 sections |
|---|---|
| 1366 | 56 ×9 |
| 1920 | 56 ×9 |
| 390 | 40 ×9 |
Scrolled (cut) sections: 0 at 1366 and 390 (was 1: collection_list scrollTop 10). No horizontal scroll.
Screenshots: `evidence/piranav/ledsone-fr-spacing-2027-01-01/test-a-1366.png`, `test-b-1366.png`, `test-clipfix-390.png`, `live-a-1366.png`, `live-390.png`.

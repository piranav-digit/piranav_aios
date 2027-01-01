# LED Sone FR — homepage bento grid ("Notre convertisseur de puissance") — desktop + mobile — 2027-01-01

Piranav: "ok and mobile view also fix".

## Before
Custom section `sections/bento-grid.liquid` (`bento_grid_79HydQ`, 6 feature cards: sizes medium/small mixed, styles default + image-bg dark overlay). Desktop 971px tall, wider than the other sections (20–1346 at 1366, 0–1905 at 1920). Phone: one column, 1957px tall. Only the small arrow was a link. IP67 and IP45 cards have empty `link` → no arrow, not clickable. Screenshots `evidence/piranav/ledsone-fr-bento-2027-01-01/before-1366.png`, `before-390.png`.

## Change (`assets/custom-inner-demo.css`, block "bento grid … uniform cards like product cards")
- Every card the same size and style as the product cards (white, faint border, .04 shadow, 14px, grey hover lift); image-bg overlay removed; photo 16:10 (1:1 phones), `object-fit:contain` on white so product packshots are not cropped.
- Grid 3×2 desktop, 2 columns phones, 12/10px gaps; width = other sections (30px / 15px gutters, 248–1658 at 1920; `main#MainContent` prefix to beat the section's ID-scoped rules).
- Whole card clickable (arrow link stretched over the card); arrow white circle, black on hover; on phones the arrow sits on the photo so titles use the full width (no truncation). Heading 28px / 22px.
Commit 4a5209e, pushed `--only` (fresh pull first, no live changes).

## Verified live
| Check | 1366 | 390 | 1920 |
|---|---|---|---|
| Grid edges | 30–1321 | 15–375 | 248–1658 |
| Card heights equal | 322 ×6 | 222–223 ×6 | 347 ×6 |
| Section height | 971 → 799 | 1957 → 790 | 849 |
| Horizontal scroll | none | none | none |
Screenshots: `test-1366.png`, `test-390.png`, `live-1366.png`, `live-390.png`.

## Open (content — needs yes)
Admin lookup (jedsz8-km): `ip67-transformateur-led` (IP67 Transformateur LED, 19 products), `ip45transformateur-led` (IP45 Transformateur LED, 2 products) → set as links of the 2 unlinked cards.

## Follow-up — card image change (Piranav: "at bento grid the 24W_LED_Driver_30-40V_DC_Power_Supplies change this to Konstantspannungs-LED-Treiber_100W_1")
- File looked up in Admin (jedsz8-km, not guessed): `Konstantspannungs-LED-Treiber_100W_1.webp`, MediaImage 46632306245707, 800×800, READY.
- `templates/index.json`: block `feature_card_Jyhkyd` ("Constant current transformer") image `24W_LED_Driver_30-40V_DC_Power_Supplies.webp` → `Konstantspannungs-LED-Treiber_100W_1.webp`. JSON compare: only this one setting changed.
- Commit d876ad2, pushed `--only templates/index.json` (fresh pull first). Live 1366 + 390: card 2 shows the new image. Screenshots `live-newimg-1366.png`, `live-newimg-390.png`.
- Flag for Piranav: the new photo's box reads "CONSTANT VOLTAGE" (12V 100W), the card title is "Constant current transformer" and links to `transformateur-de-courant-constant` — image and title/link describe different product types.

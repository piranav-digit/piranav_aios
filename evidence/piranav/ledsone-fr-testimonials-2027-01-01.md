# LED Sone FR — homepage testimonials ("Ce que disent les gens") — 2027-01-01

Piranav: "Testimonials now". (Bento IP67/IP45 link question not answered → links NOT changed.)

## Before
Section `testimonial_nqTGnx` (testimonial design_1, 8 reviews, 4 per view, autoplay, arrows, dots, content width 78%). Centered floating text, no cards; customer photos at mixed sizes (100px wide, 3:4 / landscape); uneven heights; on phones the arrows cover the review text. Screenshots `evidence/piranav/ledsone-fr-testimonials-2027-01-01/before-1366.png`, `before-390.png`.

## Change (`assets/custom-inner-demo.css`, block "testimonials … white review cards")
White card per review (Homingmbh card values), full slide width (overrides the 78% content width), equal heights; customer photo on top 4:3 (16:10 on phones), cover, rounded 10px; order stars → quote (14.5px, max 5 lines) → name (bold, hairline above, pinned to the bottom); left-aligned; arrows white circles (black on hover), hidden on phones; dots: active = black pill.
Commit bebed3d, pushed `--only` (fresh pull first, no live changes).

## Verified live
| Check | 1366 | 390 |
|---|---|---|
| Card sizes (all equal) | 290×441 | 348×437 |
| Arrows | shown | hidden |
| Horizontal scroll | none | none |
Screenshots: `test-1366.png`, `test-390.png`, `live-1366.png`, `live-390.png`.

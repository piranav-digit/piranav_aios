# LED Sone FR — homepage banner-with-text + blog posts — 2027-01-01

Piranav: "ok" (last two homepage sections).

## Before
- `banner_with_text_UDjkER` (banner-with-text, text_column): image and a separate white text box with a gap between them; text centered with large empty space; on phones a 32px-ish heading and big gaps (744px tall). Body copy contains the link text "lumiere-araignée" (typed like a handle — content, not changed).
- `blog_posts_icKbyp` (blog "news", 3 posts): no cards, 24px titles up to 4 lines, uneven heights, plain meta row; on phones the carousel arrow sits on the photo.
Screenshots `evidence/piranav/ledsone-fr-banner-blog-2027-01-01/before-*.png`.

## Change (`assets/custom-inner-demo.css`, block "banner with text … as one white card + blog … as article cards")
- Banner: image + text inside ONE white card (Homingmbh card values, 10px inner padding, image radius 10px), text left-aligned, heading 26px (21px phones), body 15px/1.7 grey, links with hairline underline; theme column margins removed (phone gaps gone).
- Blog: white article cards, equal heights, image radius 10px, category as small grey pill, title 18px bold 2-line clamp, excerpt 3-line clamp, meta row with hairline above, "En savoir plus →" bold; arrows white circles, hidden on phones.
Commit 1d2ea3c, pushed `--only` (fresh pull first, no live changes). No content changed.

## Verified live
| Check | 1366 | 390 |
|---|---|---|
| Banner card radius | 14px | 14px |
| Banner section height | 478 → ~533 incl. padding (card 473) | 744 → ~646 |
| Blog cards equal | 467 ×3 | 461 ×3 |
| Horizontal scroll | none | none |
Screenshots: `test-*.png`, `live-1366.png`, `live-390.png`.

## Homepage status after this task
All active homepage sections restyled: hero, Catégories populaires, Tendances, category grid, Produits les mieux notés, bento, testimonials, banner-with-text, trust icons, blog — one grey background. Open: bento IP67/IP45 links (waiting for yes); banner text "lumiere-araignée" → "lumières araignée" (content, suggest).

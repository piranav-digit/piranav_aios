# LED Sone FR — homepage "Produits les mieux notés" carousel — shared card design — 2027-01-01

Piranav listed the homepage sections ("now next home page section list it"), then "ok" to the recommended first step: give "Produits les mieux notés" the same cards as the Tendances carousel.

## Homepage section map (fresh `templates/index.json`, 2027-01-01)
15 active: hero banner ✅ · 2 dividers · collection-list "Catégories populaires" · product-super-deal "Tendances pour 2026" ✅ · category-grid "Découvrez notre meilleure catégorie" · products-carousel "Produits les mieux notés" ✅ (this task) · bento-grid "Notre convertisseur de puissance" · 2 dividers · testimonial "Ce que disent les gens" · banner-with-text · icon-box "Livrairson rapide" (typo) · blog-posts "Nos conseils produits" · divider. Off: 5 responsive banners, daily-promotion, collection-packery.

## Before
Section `5727c44b-73b9-41f4-8157-2e2f82c0f9f8` (products-carousel, collection lumiere-daraignee, 5/row, bullets, grey colour scheme, container-fluid). Stock theme card: no border, 15px radius, photo inset 20px, thin prices; plain "Tout afficher" link. Screenshots `evidence/piranav/ledsone-fr-toprated-2027-01-01/before-1366.png`, `before-390.png`.

## Change
`assets/custom-inner-demo.css` shared product card block: every card rule (not the collection-grid `.bls__grid` gap rules) plus the swiper/bullet rules now also target `.template-index [id$="__5727c44b-73b9-41f4-8157-2e2f82c0f9f8"]` (41 selectors). Added: "Tout afficher" outlined pill (black on hover); phone header keeps heading and pill on one row. Block replaced in place; checked the live block equalled the last pushed version before replacing. Commit 8e0baeb, pushed `--only` (success).

## Verified live
| Check | Result |
|---|---|
| 1366 | radius 14, image padding 0, equal heights (398 ×5), pill 999px |
| 390 | radius 14, image padding 0, no horizontal scroll |
| Tendances deal + /collections/plafonniers | still 14px (unchanged) |
Screenshots: `test-1366.png`, `test-390.png`, `live-1366.png`, `live-390.png`.
Note: section id is a UUID (no type in id) → selector tied to this section; if it is deleted/re-added in the editor the id changes.

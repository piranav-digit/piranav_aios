# LED Sone FR — main menu dropdowns + phone menu, glass style (2027-01-01)

Store `jedsz8-km.myshopify.com` · live theme `mega-store 1.0` #129671528523 (Umino 2.4.0) · file `assets/custom-inner-demo.css`

## Audit (before) — screenshots `ledsone-fr-menu-2027-01-01/menu-1..5.png`, `mobile-menu-open.png`, `mobile-menu-sub.png`
- 7 top items, 5 with dropdowns. Panel widths uneven: Lumières 1351px edge-to-edge (~700px empty), Transformateurs 1200, Ajustement 800 off-centre, Câbles 1100, Ampoule 250.
- Square corners, faint shadow, no link hover state.
- Phone: orange-red `.menu-mobile-title` bar (grey on sub levels), extra "Lumières → Lumières" tap, large submenu photo, 5 currency flags all "EUR".

## Process
1. Preview by injecting CSS into a headless test browser only (nothing published): solid white version → `preview/`, glass version → `glass/`.
2. Piranav chose glass ("this ok").
3. Commits: 562b0c7 (menu block + prompt step 10), 89c186b (selector repair), 18ed2ae (phone sub levels solid).

## Incident found + fixed (89c186b)
After push the menu didn't change. The browser's parsed sheet ended at rule 278. Cause: in cc2a768 the selector-clone script split `:is(h2,.title)` → `:is(h2{` (2×) and `:is(.swiper-button-next,…)` → `:is(.swiper-button-next{` (1×). An unclosed `(` makes browsers drop every following rule. Effects since cc2a768: recommendations heading size, phone compare padding and phone swiper-arrow hiding never applied. Repaired; whole-file check: parentheses 0, braces 0, 0 unbalanced lines.

## Live result (after) — `live/`
| Menu | x | width | bg | radius |
|---|---|---|---|---|
| Lumières | 403 | 546 | rgba(255,255,255,.62) | 0 0 16 16 |
| Transformateurs LED | 306 | 740 | same | same |
| Ampoule LED | 615 | 250 | same | same |
| Ajustement facile | 386 | 580 | same | same |
| Câbles | 126 | 1100 | same | same |
- Phone: glass drawer, white bar, dark ✕; sub levels solid white (nested glass showed the main list through → fixed 18ed2ae).
- Product page (newly active rules): phone recommendations h2 22px, visible arrows 0, `.pcp-section` padding 32/15/40.
- Buy flow `/products/plafonnier-semi-encastre-style-ancien` at 1366 and 390: Rouge / Oui €21,69, qty 2, cart "2x Rouge / Oui = 43.38 EUR", express area 74px, cart cleared.

## Not changed (content, needs approval — Shopify admin navigation)
Repeated levels (Lumières→Lumières), "12 V Transformateur" naming, "Ajustement Facile" capital, 5 EUR currency flags.

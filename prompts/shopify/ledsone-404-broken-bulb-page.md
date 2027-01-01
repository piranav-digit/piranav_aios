# Prompt — LEDSone 404 page: broken-bulb effect + ways back to shopping

**Register id:** `ledsone-404-light-premium-2026` (first built on LEDSone UK 2026-06-24; this prompt added 2027-01-01 for LED Sone FR)
**Category:** shopify / theme design · **Stores:** any LEDSone group store on Umino (FR, UK, DE, US, electricalsone)

## Prompt (reusable)
Design and then implement the 404 page of the [STORE] Shopify theme (Umino 2.4.x, `templates/404.json` → `sections/page-404.liquid`, `snippets/icon-404.liquid`).

Step 1 — audit (read only): status code of a missing URL (must stay 404), screenshot the current page at 1366 + 390, note language errors (e.g. English text on a French store) and what the visitor can do from the page.

Step 2 — standalone demo HTML first (nothing in the theme), saved to `evidence/piranav/[store]-404-[date]/demo-404.html`, screenshots at 1366 + 390. Content:
- Hero "4 [bulb] 4": an inline-SVG hanging bulb that glows, flickers, pops (sparks + glass crack + snapped filament), then stays dark with a thin smoke wisp; gentle swing. Click/tap the bulb to relight and replay. Pure CSS/SVG, no external assets; `prefers-reduced-motion` shows the broken bulb without motion; SVG `aria-hidden`.
- Store-language headline + one line of help, search box (GET `/search`), primary "back to home" + secondary "new arrivals".
- Category tiles with real photos and product counts (real collection handles from the store's menu).
- Best-sellers row in the site's product card style.
- Help strip (phone, email, delivery/returns) using the store's real contact details from the footer.
- Match the store's design rules (LED Sone FR: one light-grey background, subtle white cards radius 14, no blue glow, accent = primary button colour).

Step 3 — after approval only: implement as theme code — rewrite `sections/page-404.liquid` with editor settings (texts, collection blocks with collection picker, best-sellers collection, show/hide), bulb SVG in `snippets/icon-404.liquid`, live prices/photos from Liquid. Pull fresh → commit → push `--only` the changed files → verify: status 404, page renders desktop + phone, search + links work, reduced motion.

## Expected output
Demo HTML + screenshots + plan for approval; then theme files, evidence, validation, closure.

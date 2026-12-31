# Playbook — redesign a store homepage + clean up filters, collections and menus

Created: 2026-12-31, from the Homingmbh work (HOMING-HOME-2026-12-31-001, HOMING-COLL-2026-12-31-002).
Use for: LEDSone UK / FR / DE / US, electricalsone, Vintagelite, DC VOL or any other Shopify store.
Detailed prompts: `prompts/shopify/homingmbh-homepage-umino-redesign.md` (homepage) and `prompts/shopify/homingmbh-collection-subcategory-audit.md` (collections).

---

## 0. Before you start (once per store)

| Check | Why |
|---|---|
| Which theme is **live** (MAIN) and its ID | Changes go straight to customers; on Homingmbh the theme was live, so every push used `--allow-live` |
| Local theme folder exists and is git-tracked (`source-map/README.md`) | Rule 2: commit before every push |
| Theme architecture note in `docs/shopify/<store>-theme-architecture.md` | Each theme is different (Umino ≠ LEDSone UK theme ≠ electricalsone); CSS class names differ |
| Who else edits the theme editor | Team edits land in `templates/*.json`; always pull first |
| Connected Shopify store in the MCP | Admin GraphQL changes (tags, collections, menus) go to the connected store |

---

## 1. Homepage — step by step

1. **Design sample first.** Ask for an HTML sample of the whole homepage; every block must map to a section the theme already has. Approve it before any live change.
2. **One block per step.** You pick the block; Claude builds it, pushes, checks it live (desktop 1366 + mobile 390, large screen 1920), takes screenshots, records evidence.
3. **Each step, always in this order:**
   1. `shopify theme pull --only templates/index.json --only assets/<custom>.css` (catch editor changes)
   2. If the pull shows editor changes → commit them first as a snapshot
   3. Change settings in `templates/index.json` and/or CSS in one custom CSS file (marked blocks, scoped to the homepage section ID)
   4. Commit → `shopify theme push --only <files> [--allow-live] --nodelete` → check output says "successfully"
   5. Live check + screenshot → evidence + validation row → commit AIOS records
4. **Look at your screenshots and say what looks wrong.** Most fixes today came from your screenshots (white band, too much space, cut photos, footer on the left at 1920).

### Lessons from Homingmbh (avoid these again)

| Problem seen | Rule for next store |
|---|---|
| Section showed white between grey sections | Set the section's colour scheme; empty scheme = white |
| Glow colour followed the wrong scheme | Use a `:root` variable from the Default scheme for brand colours |
| Glass header trapped the mini-cart / mobile menu | Put `backdrop-filter` on `::before`, never on the header itself |
| Glass footer card off-screen | Theme container had `width:100%`; use `width:auto` + `max-width` + `margin:auto` |
| Footer card left-aligned on large screens | Always check 1920 px, not only 1366 |
| Photos cut on mobile | Square photos need square tiles (`aspect-ratio:1`) |
| Slider/number settings rejected on push | Theme range settings only accept their step (e.g. column gap in 5s) |
| Wrong promise in a text block (e.g. "Konstantstrom") | Check the shop really has those products before writing copy |

---

## 2. Filters

1. Filters come from the **Search & Discovery** app, not the theme. The theme only shows what the app gives it.
2. Quick wins: **Produkttyp / Product type** filter (works at once), translate English sidebar headings.
3. **Colour filter** from the variant option (e.g. "Farbe" / "Colour"): first ask Claude for the value list + grouping table (same colour, different spellings), then group in the app.
4. Values that are not colours (e.g. "1-Fach", "Typ 1") → rename that product's option (e.g. to "Ausführung") so they leave the colour filter. Do not rename an option that also holds real colours.
5. **Watt / voltage / IP** filters need product metafields; option data is usually too messy. Plan these separately.

---

## 3. Collections and menus

1. **In-stock rule audit:** ask "verify all collections have the inventory > 0 rule". Never add that rule to a collection set to match **ANY** condition (it would add every in-stock product).
2. **Sub-collection audit per parent** (e.g. cables): every product should carry the tag of its sub-collection; decide from title + description; flag products in the wrong category and name the existing collection they belong in.
3. **Wrong-category product:** first check whether a matching collection already exists and what product type its products use; only create a new collection if enough products would fill it.
4. **Menus:** check all three — top menu, "all categories" menu, mobile menu. Sub-collections can be missing in one of them.
5. Every change: Claude reads first, tells you how many and which, waits for your "ok", then verifies on the live shop (smart collections update a few seconds later).

---

## 4. What to say to Claude (copy and adapt)

| Goal | Message |
|---|---|
| Start homepage | "<store>: make a futuristic homepage HTML sample using only sections this theme already has. Then we go step by step." |
| Next homepage step | "<section name>" (pick from the remaining list) |
| Fix from screenshot | Paste the screenshot + "why …" / "too much space" / "at large screen it happens" |
| Filters | "How do filters work in this theme?" then "Make the colour grouping list" |
| Collection audit | "<collection> check this collection with its sub-collections and products — organised or not" |
| In-stock rules | "Verify all collections have the inventory > 0 rule" |
| Menus | "Are the <x> sub-categories in the menu?" |
| End of day | "ok done today" then "is everything updated in my AIOS?" |

---

## 5. What changes per store

- **Theme:** selectors, section names and settings differ — Claude reads the theme first (architecture doc) and maps each sample block to that theme's sections.
- **Language:** German labels for Homingmbh / LEDSone DE; French for LEDSone FR; English for UK/US.
- **Store data:** tags, product types and option names differ — every audit starts from that store's live data.
- **GitHub:** AIOS records always push from `piranav_aios/` with **piranav-digit**; Shopify theme files go live through Shopify CLI only.

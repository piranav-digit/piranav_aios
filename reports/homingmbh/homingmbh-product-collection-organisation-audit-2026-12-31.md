# Homingmbh: Product → Collection Organisation Audit (Phase 1, read-only)

**Date:** 2026-12-31
**Store:** Homingmbh (homingmbh.de, `1vwdeh-v6.myshopify.com`), Basic plan, EUR
**Live theme (MAIN):** `mega-store-fixed-umino-2-4-0` (ID 214393061713), last updated 2026-12-31 03:38 UTC
**Method:** Admin GraphQL reads through the claude.ai Shopify connector. **No writes.**
**Prompt:** `prompts/shopify/homingmbh-product-collection-organisation-audit.md`
**Status:** waiting for Piranav's approval. Nothing is changed until rows are approved.

> **Note on the counts:** product and collection totals are exact Shopify counts. Sub-group sizes (for example "Hanfseil pendants") are **estimates from title keywords** (`title:*keyword*`). Before Phase 2 tags anything, I'll list the exact products for each approved row so you can check them.

---

## 1. Store at a glance

| Item | Value |
|---|---|
| Products | **1,092** (1,004 ACTIVE, 88 DRAFT, 0 archived). It was 435 on 2026-11-26. |
| Active products out of stock | 96 |
| Collections | **44**: 17 by product type, 4 Kabel sub-collections (tag), 22 other tag-based sub-collections, 1 Home page |
| Tag-based collections that are **empty** | **22 of 26**. Only the 4 Kabel collections have products. |
| Products in no collection at all | 7 (4 ACTIVE, 3 DRAFT). See section 4. |

### Products by type (exact)

| Product type | Active | Draft | Collection that uses it |
|---|---|---|---|
| Pendelleuchten | 296 | 8 | Pendelleuchten (304) |
| Lampenschirme | 161 | 0 | Lampenschirme (161) |
| Wandleuchten | 94 | **52** | Wandleuchten (120: rule is type AND stock > 0) |
| Deckenleuchten & Spinnenlampen | 127 | 0 | Deckenleuchten & Spinnenlampen (127) |
| Netzteile & LED-Treiber | 88 | 0 | Netzteile & LED-Treiber (88) |
| Baldachine & Deckenrosetten | 78 | 0 | Baldachine & Deckenrosetten (78) |
| Textilkabel & Kabelzubehör | 60 | 0 | Textilkabel & Kabelzubehör (60) |
| Lampenfassungen | 40 | 1 | Lampenfassungen (41) |
| Leuchtmittel | 13 | **23** | Leuchtmittel (36) |
| Abzweigdosen & Verbinder | 21 | 0 | Abzweigdosen & Verbinder (21) |
| Rohr- & Steampunk-Leuchten | 16 | 0 | Rohr- & Steampunk-Leuchten (16) |
| Außenleuchten | 4 | 1 | Außenleuchten (5) |
| Tisch- & Stehleuchten | 2 | 0 | Tisch- & Stehleuchten (2) |
| **Transformatoren & Netzteile** | **4** | 0 | **none** (type mismatch) |
| Ceiling and Pendant Lights | 0 | 1 | none (English type) |
| Lighting Parts | 0 | 1 | none (English type) |
| Switching Mode Power Supplies | 0 | 1 | none (English type) |
| **Total** | **1,004** | **88** | |

The group collections are **Leuchten** (600), **Lampenzubehör** (376) and **Elektro** (109). They are productType OR rules and their totals add up correctly.

---

## 2. What the live theme shows

Read from the theme config (`config/settings_data.json`, local copy synced 2026-12-22) and from the live menus.

| Place in the theme | Menu or links | Contains |
|---|---|---|
| Top menu (horizontal) | Leuchten ▸ `menu-leuchten`, Lampenschirme, Lampenzubehör ▸ `menu-lampenzubehoer`, Leuchtmittel, Steampunk | |
| `menu-leuchten` | Wandleuchten, Außenleuchten, Tisch- & Stehleuchten | **No Pendelleuchten, no Deckenleuchten** |
| Side menu "Alle Kategorien" (vertical) | 13 links plus the `menu-leuchten`, `menu-lampenzubehoer` and `menu-kabel` dropdowns | Also has no Pendelleuchten or Deckenleuchten link |
| `hauptnavigation` (31 links, built 2026-11-26) | Transformatoren, Wandleuchten, Lampenschirme and Kabel sub-collections | **Not used by the live theme** |

### Finding 1 (HIGH): the 2 biggest lighting collections are not in the live menus
- **Pendelleuchten has 304 products** and **Deckenleuchten & Spinnenlampen has 127**. Together that's 40% of the catalogue.
- Neither one is linked in the top menu or the side menu. Customers can only reach them through "Leuchten", search, or homepage tiles.

### Finding 2 (HIGH): 22 sub-collections are empty and also not linked
- The 12 Transformatoren, 6 Wandleuchten and 4 Lampenschirme sub-collections were created on 2026-11-26 with tag rules.
- **No product has any of those tags.** I checked `cat-transformatoren`, `trafo-*`, `wand-*` and `shade-*`: 0 products.
- They are linked only from `hauptnavigation`, which the live theme does not use.

---

## 3. Analysis of the empty sub-collections

### 3a. Transformatoren (12 collections, all 0)
Classified from all 92 active power-supply titles (88 Netzteile & LED-Treiber plus 4 Transformatoren & Netzteile). This list is complete, not an estimate.

| Collection | Tag rule | Products that would match | Note |
|---|---|---|---|
| Transformatoren | `cat-transformatoren` | 74 constant-voltage power supplies | Parent |
| Normale Transformatoren | `trafo-normal` | 54 (IP20, 5V/12V/24V) | |
| 5V Transformatoren | `trafo-normal-5v` | 11 + 1 multi-voltage (~1005) | |
| 12V Transformatoren | `trafo-normal-12v` | 30 + 1 multi-voltage | |
| 24V Transformatoren | `trafo-normal-24v` | 12 + 1 multi-voltage | |
| IP67-wasserdichte Transformatoren | `trafo-ip67` | 20 | |
| IP67 12V | `trafo-ip67-12v` | 8 | |
| IP67 24V | `trafo-ip67-24v` | 12 | |
| Slim-Transformatoren | `trafo-slim` | 7 | |
| Mini-Transformatoren | `trafo-mini` | **1** | Too few. Merge into Slim or hide. |
| Blau-Orange / Blau-Weiß / Schwarz-Weiß Gehäuse | `trafo-case-*` | **Unknown** | Case colour is not in titles or tags. Needs images or your input. |

These would stay outside the Transformatoren set:
- **17 constant-current LED-Treiber** ("Konstantstrom", mA ratings). No collection fits them. See new collection N1.
- **1 DC connector**: "DC-Stromanschluss 2,1 × 5,5mm". It's filed as a power supply but is a connector. See D3.

### 3b. Wandleuchten sub-collections (6, all 0). Estimates from 94 active wall lights.

| Collection | Tag | Est. active products | Recommendation |
|---|---|---|---|
| Schwanenhals-Wandleuchten | `wand-schwanenhals` | ~14 | Keep and fill |
| Käfig-Wandleuchten | `wand-kafig` | ~6 | Keep and fill |
| Hanfseil-Wandleuchten | `wand-hanfseil` | ~2 | Too thin. Hide from menu. |
| Außen-Wandleuchten | `wand-aussen` | ~1 | Too thin. Overlaps the Außenleuchten collection. Hide. |
| Holz-Wandleuchten | `wand-holz` | ~1 | Too thin. Hide. |
| Glas-Wandleuchten | `wand-glas` | 0 | No products. Hide. |
| *(new)* Verstellbare Wandleuchten | `wand-verstellbar` | ~25–30 | **New collection N4.** Adjustable or swing-arm is the largest wall-light group. |

### 3c. Lampenschirme sub-collections (4, all 0). Estimates from 161 shades.

| Collection | Tag | Est. products | Recommendation |
|---|---|---|---|
| Metall-Lampenschirme | `shade-metall` | ~100 | Keep and fill |
| Käfig-Lampenschirme **and** Drahtkäfig-Lampenschirme | `shade-kafig` / `shade-drahtkafig` | ~34 together | **Duplicates.** Fill Drahtkäfig only and hide Käfig from the menu. |
| Glas-Lampenschirme | `shade-glas` | ~2 | Too thin. Hide. |
| *(new)* Stoff-Lampenschirme | `shade-stoff` | ~13 (linen, fabric, coolie, rattan) | **New collection N5** |
| *(new)* Lampenschirm-Zubehör | `shade-zubehoer` | ~10 (reduction plates, rings, holders) | **New collection N6.** These are accessories, not shades. |

---

## 4. Products in the wrong place or in no collection

| # | Problem | Products | Fix |
|---|---|---|---|
| D1 | Type "Transformatoren & Netzteile" matches no rule, so the products are **in no collection**. They have high stock (2,069 / 890 / 973 / 3,932). | 4 ACTIVE: LED Netzteil 5V ~1006, 12V ~1007, 24V ~1008, 5V/12V/24V ~1005 | Change type to "Netzteile & LED-Treiber" |
| D2 | English product types, in no collection | 3 DRAFT: Konstantstrom-LED-Treiber-Transformator (SMPS), 1 × Ceiling and Pendant Lights, 1 × Lighting Parts | Fix the type when they're published |
| D3 | DC connector filed as a power supply | DC-Stromanschluss 2,1 × 5,5mm (Netzteile) | Change type to "Abzweigdosen & Verbinder" |
| D4 | Pendant filed as a wall light | "3-flammige Pendelleuchte 21cm Wandleuchte …" (Wandleuchten) | Check. Probably type "Pendelleuchten". |
| D5 | Shade filed as a wall light | "Industrie-Lampenschirm Silber für Decke, Wand & Pendel" (Wandleuchten) | Change type to "Lampenschirme" |
| D6 | Floor lamp filed as a shade | "Elegante Wohnzimmer Stehlampe im Ballon-Drahtkäfig-Design" (Lampenschirme, 0 stock) | Check. Possibly "Tisch- & Stehleuchten". |
| D7 | 88 DRAFT products | 52 Wandleuchten, 23 Leuchtmittel, 8 Pendelleuchten, 5 other | Your decision: publish or leave. The Leuchtmittel tile shows 13 of 36 because of this. |

---

## 5. Proposed new collections (approval needed)

All of these would be smart collections using a tag rule plus stock > 0, the same pattern as the Kabel collections, and published to the Online Store.

| # | New collection | Handle | Tag | Est. products | Parent / menu |
|---|---|---|---|---|---|
| N1 | Konstantstrom LED-Treiber | `konstantstrom-led-treiber` | `treiber-konstantstrom` | 17 (exact) | Netzteile & LED-Treiber |
| N2 | Hanfseil-Pendelleuchten | `pendelleuchten-hanfseil` | `pendel-hanfseil` | ~46 | Pendelleuchten |
| N3 | Mehrflammige Pendelleuchten | `pendelleuchten-mehrflammig` | `pendel-mehrflammig` | ~41 | Pendelleuchten |
| N3b | Käfig-Pendelleuchten | `pendelleuchten-kafig` | `pendel-kafig` | ~27 | Pendelleuchten |
| N3c | Spinnenlampen | `spinnenlampen` | `decke-spinne` | ~18 | Deckenleuchten |
| N4 | Verstellbare Wandleuchten | `wandleuchten-verstellbar` | `wand-verstellbar` | ~25–30 | Wandleuchten |
| N5 | Stoff-Lampenschirme | `lampenschirme-stoff` | `shade-stoff` | ~13 | Lampenschirme |
| N6 | Lampenschirm-Zubehör | `lampenschirm-zubehoer` | `shade-zubehoer` | ~10 | Lampenzubehör |

---

## 6. Proposed live-theme linking (menus only, no theme code)

The top menu and the side menu both use the `menu-leuchten` and `menu-lampenzubehoer` dropdowns. Editing those 2 menus updates both places in the live theme without changing any theme file.

| # | Menu | Change |
|---|---|---|
| L1 | `menu-leuchten` | **Add Pendelleuchten and Deckenleuchten & Spinnenlampen first** (Finding 1). Add sub-links: Pendelleuchten ▸ Hanfseil / Mehrflammig / Käfig, Wandleuchten ▸ Schwanenhals / Käfig / Verstellbar, Deckenleuchten ▸ Spinnenlampen. |
| L2 | `menu-lampenzubehoer` | Add sub-links: Netzteile & LED-Treiber ▸ 5V / 12V / 24V / IP67 / Slim / Konstantstrom. Add a new link "Lampenschirme" with sub-links Metall / Drahtkäfig / Stoff / Zubehör. |
| L3 | `hauptnavigation` | Leave it. It's unused. Your choice whether to delete it later. |

The theme's dropdowns need checking for 2-level support. The Umino `dropdown` block renders the chosen menu. I'll check how many levels it shows before L1 and L2. If it only shows 1 level, the sub-links go on the collection pages as tiles instead.

---

## 7. Recommended order (you choose the rows)

1. **L1, Pendelleuchten + Deckenleuchten in `menu-leuchten`.** Biggest win, no product changes.
2. **D1**: move the 4 high-stock power supplies into a collection.
3. **3a**: tag the 92 power supplies, which fills 9 Transformatoren collections and N1.
4. **3b and 3c**: tag the wall lights and shades (Schwanenhals, Käfig, Metall, Drahtkäfig).
5. **N2–N6**: new collections, then menu sub-links L1/L2.
6. **D3–D6** type fixes, and the D7 drafts decision.

**Questions for you:**
- **Q1:** Hide, merge or delete the thin or duplicate collections (Mini, Glas, Holz, Außen-Wand, Hanfseil-Wand, Käfig-Lampenschirme, the 3 case-colour collections)?
- **Q2:** Which power supplies have the blue-orange, blue-white or black-white case? Or should those 3 collections be dropped?
- **Q3:** Approve which rows: N1–N6, L1–L2, D1–D6?

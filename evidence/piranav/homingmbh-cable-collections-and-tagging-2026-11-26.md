# Evidence: Homingmbh DE — Cable Sub-Collections Creation + 45-Product Tagging
**Task ID:** HOMING-2026-11-26-006
**Date:** 2026-11-26
**Requirement:** REQ-1 — Navigation Restructure — Kabel sub-collections

---

## 1. Collections Created

| Title | Handle | Shopify ID | Tag condition | Inventory condition | Published |
|---|---|---|---|---|---|
| 2-adrige gedrehte Kabel | `2-adrige-gedrehte-kabel` | `gid://shopify/Collection/699937522001` | `cable-2t` TAGGED_WITH | GREATER_THAN 0 | ✓ Online Store |
| 2-adrige Rundkabel | `2-adrige-rundkabel` | `gid://shopify/Collection/699937554769` | `cable-2r` TAGGED_WITH | GREATER_THAN 0 | ✓ Online Store |
| 3-adrige gedrehte Kabel | `3-adrige-gedrehte-kabel` | `gid://shopify/Collection/699937587537` | `cable-3t` TAGGED_WITH | GREATER_THAN 0 | ✓ Online Store |
| 3-adrige Rundkabel | `3-adrige-rundkabel` | `gid://shopify/Collection/699937620305` | `cable-3r` TAGGED_WITH | GREATER_THAN 0 | ✓ Online Store |

Parent collection: `Textilkabel & Kabelzubehör` (`textilkabel-und-kabelzubehoer`, ID `gid://shopify/Collection/692770210129`)

---

## 2. Product Tagging — 45 Products, 3 Batches, 0 Errors

| Batch | Tag | Products | Errors |
|---|---|---|---|
| 1 | `cable-2t` | 10 | 0 |
| 1 | `cable-2r` | 5 | 0 |
| 2 | `cable-3t` (1–15) | 15 | 0 |
| 3 | `cable-3t` (16–19) | 4 | 0 |
| 3 | `cable-3r` | 11 | 0 |
| **Total** | | **45** | **0** |

Non-cable accessories (3 products with CGMLAG/SPSDP2YB/SPUSBM SKUs) correctly skipped.

Tags were ADDED to existing tag set — no existing tags removed. All products preserved: `["agent-work","batch:H-L57-1","cat:textilkabel-und-kabelzubehoer","dept:Lampenzubehör","src:shopify:108","verified"]`

---

## 3. Final Collection Counts (Shopify confirmed)

| Collection | Tagged products | In-stock (inventory > 0) | Collection count | Expected | Match |
|---|---|---|---|---|---|
| 2-adrige gedrehte Kabel | 10 | 10 | **10** | 10 | ✓ |
| 2-adrige Rundkabel | 5 | 4 (CL2RLG = 0 stock) | **4** | 4 | ✓ |
| 3-adrige gedrehte Kabel | 19 | 18 (CL3TLB = 0 stock) | **18** | 18 | ✓ |
| 3-adrige Rundkabel | 11 | 7 (4 zero-stock excluded) | **7** | 7 | ✓ |

Zero-stock products correctly excluded by inventory condition. They remain tagged and will auto-enter their collection when stock is added.

---

## 4. API Method

- `collectionCreate` mutation (aliased batch, single API call) — both conditions (tag + inventory) set at creation
- `publishablePublish` mutation (aliased batch) — publication ID `gid://shopify/Publication/362678681937`
- `productUpdate` mutation (3 batches of 15) — tags array passed in full preserving existing tags
- All zero `userErrors` on all mutations


## Follow-up audit + tag fix (2026-12-31)

Piranav: "check Textilkabel & Kabelzubehör with sub-category collections and products, organised or not" → approved "ok" to tag.

Audit: the parent `textilkabel-und-kabelzubehoer` (product type = Textilkabel & Kabelzubehör, match ALL, no in-stock rule) has 60 products. Sub-collections are tag-based plus inventory > 0. 12 products had no sub-collection tag (titles and descriptions checked; "3-Kern-Rundkabel" / "verdrillt" used to decide round or twisted). Menu "Kabel" → 4 sub-collections present in Hauptnavigation and on the live site.

Tags added (Admin GraphQL `tagsAdd`, add only):

| Product ID | Product | Stock | Tag |
|---|---|---|---|
| 15637656207697 | 3 adrige textilkabel weiß … Rund | 260 | cable-3r |
| 15637655126353 | Pendelleuchte Kabel-Rund 3-adriges Blau | 56 | cable-3r |
| 15637654143313 | Stoffkabel 3-adriges rund Grau | 41 | cable-3r |
| 15637654700369 | Hanf Textilkabel 3-adrig Natur | 689 | cable-3r |
| 15637652865361 | 2-adrig verdrilltes Stoffkabel | 18 | cable-2t |
| 15637650899281 | Vintage 2-adriges gedrehtes Seidenstoff kabel | 855 | cable-2t |
| 15637648408913 | 1m,5m,10m Rundes 2-Adriges Geflochtenes Kabel | 1213 | cable-2r |
| 15637658403153 | 3-adriges Kabel Gedrehtes Stoffkabel Deckenleuchte | 0 | cable-3t |
| 15637657616721 | Textilummanteltes Kabel-gelb 3-adriges Rund | 0 | cable-3r |
| 15637655421265 | Stromkabel-Farben Rosa 3-adriges rundes | 0 | cable-3r |
| 15637649555793 | 1m LED Wandleuchte Kabel 2-adrig Rosa | 0 | cable-2r |
| 15637658829137 | 2m Textilkabel Schwarz mit Schalter (actually a plug-in E27 pendant) | 0 | pendel-kabelset |

Live storefront counts after the change: 2-adrige gedrehte 10 → 12; 2-adrige Rundkabel 4 → 5; 3-adrige gedrehte 18 → 18 (new one sold out); 3-adrige Rundkabel 7 → 11. Pendel-Kabelsets unchanged at 30 (new one sold out). All 4 changes match the expected counts.

Open: product type of "2m Textilkabel Schwarz mit Schalter" still "Textilkabel & Kabelzubehör" (should be Pendelleuchten; needs a separate yes). Optional 5th sub-collection "Kabelzubehör" for the 3 accessories. Parent collection has no in-stock rule (11 sold out shown).

Same session, product options: Farbe → Ausführung / Lichtfarbe renamed on 3 products, see `docs/homingmbh/farbe-filter-grouping-2026-12-31.md`.

Follow-up (Piranav "ok"): product 15637658829137 "2m Textilkabel Schwarz mit Schalter" product type changed "Textilkabel & Kabelzubehör" → "Pendelleuchten" (`productUpdate`). Collections now: pendelleuchten, leuchten (was textilkabel-und-kabelzubehoer, lampenzubehoer). Storefront cable collection 60 → 59. Pendel-Kabelsets will show it once in stock (tag present, sold out). Its internal tags `cat:textilkabel-und-kabelzubehoer` / `dept:Lampenzubehör` are unchanged (not used by any collection rule).

Follow-up (Piranav "ok"): Pendelleuchten (gid Collection/692770079057, source 47930016081) got an exclusion "product tag = pendel-kabelset" (`collectionUpdate` → exclusion.conditionsToCreate), so the 33 cable/socket sets show only in Pendel-Kabelsets, not among complete lamps. Reason: all 33 sets share product type Pendelleuchten; no separate plug-in pendant collection made (only 2 such products: the 2m Schalter set and "Vintage schwarz Pendelleuchte mit Kabelschalter", both pendel-kabelset). Live: Pendelleuchten 306 → 273 (0 sets left); Pendel-Kabelsets still shows its in-stock sets.

Follow-up (Piranav "ok"): the top menu Lampenzubehör did not show the cable sub-collections ("Alle Kategorien" and mobile already did, from Hauptnavigation). Menu "Lampenzubehör (Top-Menü)" (gid Menu/357353881937) updated with `menuUpdate`: 4 children added under "Textilkabel & Kabelzubehör" (2-adrige gedrehte, 2-adrige Rund, 3-adrige gedrehte, 3-adrige Rund); the other 5 entries were sent with their existing IDs and are unchanged. Live real-mouse hover Lampenzubehör → Textilkabel: flyout visible (250×178) with the 4 links. Screenshot `evidence/piranav/homingmbh-homepage-2026-12-31/menu-lampenzubehoer-kabel-flyout-1366.png`.

# Validation: Homingmbh product → collection organisation audit (Phase 1)

**Requirement ID:** HOMING-ORG-AUDIT-2026-12-31-001 · **Date:** 2026-12-31

| # | Check | Result |
|---|---|---|
| 1 | Connected store is Homingmbh (`1vwdeh-v6`) | PASS |
| 2 | Collections read completely (44 of 44, no next page) | PASS |
| 3 | Type × status counts add up to productsCount (1,092) | PASS |
| 4 | Group collection Leuchten (600) = sum of its 6 types (304+127+146+16+2+5) | PASS |
| 5 | Tag check: 0 products with `wand-*` / `shade-*` / `trafo-*` / `cat-transformatoren` | PASS (confirms empty cause) |
| 6 | Power-supply classification: 74 CV + 17 CC + 1 connector = 92 active | PASS |
| 7 | No mutation called (read-only) | PASS |
| 8 | Live theme menu usage checked on a **fresh** pull | PENDING. Used the local copy from 2026-12-22; live updated 2026-12-31. |
| 9 | Sub-group sizes exact | PENDING. Title-keyword estimates; exact list per approved row in Phase 2. |
| 10 | Piranav approval of proposal rows | PARTIAL — L1 approved and done; others pending |
| 11 | L1 menuUpdate userErrors empty; re-read shows 5 items, 3 original IDs kept | PASS |
| 12 | Live storefront (cache-busted) shows the Pendel + Decken links 2× each (top + side menu) | PASS |

| 13 | Step 2: 31 tagsAdd userErrors empty; tag count 31 | PASS |
| 14 | Step 2: Spinnenlampen created + published; 29 products (in stock) | PASS |
| 15 | Step 2: Deckenleuchten renamed, exclusion active, count 100 | PASS |
| 16 | Step 2: old URL 301 → /collections/deckenleuchten; 0 old-handle refs on live pages | PASS |
| 17 | Step 2: menu-leuchten shows Pendel / Decken / Spinnen links live | PASS |

| 18 | Step 3 (D1): 4 productUpdate userErrors empty; type count 92; old type gone | PASS |
| 19 | Step 3 (D1): live Netzteile 92 + Elektro 113, all 4 present | PASS |

| 20 | Step 4: 91 tagsAdd userErrors empty; 7 tag counts equal SKU plan | PASS |
| 21 | Step 4: Konstantstrom LED-Treiber created + published (Collection/704619446609) | PASS |
| 22 | Step 4: 14 Transformatoren/Konstantstrom live feed counts equal plan (67/52/12/30/12/16/6/10/5/1/5/0/7/16) | PASS |

| 23 | Step 5: menu-transformatoren created, 2 levels, userErrors empty | PASS |
| 24 | Step 5: settings_data committed (13aab16) before push; only that file pushed to live | PASS |
| 25 | Step 5: live page shows 14 Transformatoren links ×2, Blau-Weiß 0×, order Leuchten → Transformatoren | PASS |

| 26 | Step 6: 336 tagsAdd userErrors empty; 6 tag counts equal SKU plan (47/51/10/65/201/33) | PASS |
| 27 | Step 6: 5 collections created + published, userErrors empty | PASS |
| 28 | Step 6: live counts equal plan (45/49/10/58/185/30); Deckenleuchten 88 as expected | PASS |
| 29 | Step 6: menu-leuchten Pendelleuchten has 5 sub-links, each live 2× | PASS |

| 30 | Step 7: flyout rule in live CSS; first version ineffective (unclosed 576px media block), fixed in step 7b | PASS (after 7b) |
| 30b | Step 7b: real-hover CDP test on live site, flyouts visible at 1440/1366/1100 px (both menus) | PASS |
| 31 | Step 8: 6 Kronleuchter tags + 10 type changes + 10 tagsAdd, userErrors empty | PASS |
| 32 | Step 8: Kronleuchter collection published; live 6; Deckenleuchten 72; Einzel 191; Mehrflammig 61 | PASS |
| 33 | Step 8: Kronleuchter menu link live 2× | PASS |

| 34 | D3: CODCCR type → Abzweigdosen & Verbinder, userErrors empty | PASS |
| 35 | D4–D6: SKU check, type already correct, titles misleading | PASS |
| 36 | D4–D6: 3 titles + 2 SEO titles updated, userErrors empty, handles unchanged, live page titles show new SEO title | PASS |

| 37 | Step 11: top nav one line on live at 1100/1280/1366/1440/1920 px | PASS |
| 38 | Step 11: dropdown arrow no longer overlaps long labels; flyouts still open at 1280/1440 | PASS |

| 39 | Step 12: 226 tagsAdd userErrors empty; 10 tag counts equal plan | PASS |
| 40 | Step 12: 3 collections created + published; linked existing collections published | PASS |
| 41 | Step 12: live counts equal plan (22/39/10/1/1/67/63/13/5/1) | PASS |
| 42 | Step 12: 7 new menu links live 2×; Wandleuchten flyout + Lampenschirme dropdown open on real hover; header one line at 4 widths | PASS |

**Result:** 40 PASS / 2 PENDING / 1 PARTIAL. Phase 2 steps 1–12 done.

# Validation: Homingmbh homepage rework (2026-12-31)

| # | Check | Result |
|---|---|---|
| 1 | Live index.json pulled; drift found and committed as baseline (af8cb21) before edits | PASS |
| 2 | 5 collectionUpdate image calls, userErrors empty, images were null before | PASS |
| 3 | Re-pull before edit: no new drift; diff limited to collection_list_D8AnCE | PASS |
| 4 | Commit 727f203 made before theme push (Rule 2) | PASS |
| 5 | Live desktop 1366 px: 5 tiles (Wand, Pendel, Decke, Spinne, Kronleuchter) with images | PASS |
| 6 | Live mobile 390 px: tiles render (2-column grid, 5th alone on row 3) | PASS (layout note) |

**Result:** 6 PASS. Further homepage sections await approval.


## Step 2: HTML sample
| # | Check | Result |
|---|---|---|
| 7 | Sample built from real storefront data (in-stock items only; LED panel left out of Deckenleuchten) | PASS |
| 8 | Every block labelled with an existing Umino section | PASS (10 of 10) |
| 9 | Desktop 1366 px render: no overflow, tab rows complete, bento with photos | PASS |
| 10 | Mobile 390 px render: tiles swipe row, 2-column cards, bento titles fit, labels do not wrap | PASS (after fix) |
| 11 | Reduced-motion rule and visible focus outline present | PASS |
| 12 | Live theme untouched | PASS |

**Result:** 12 PASS. Theme work waits for Piranav's approval.


## Step 3: trust bar
| # | Check | Result |
|---|---|---|
| 13 | Live drift pulled and snapshotted before editing (02f86ff) | PASS |
| 14 | Commit before push (c5a0d6f, e863e49) | PASS |
| 15 | First push rejected (`column_gap` step); fixed and re-pushed without errors | PASS (after fix) |
| 16 | Live HTML contains the 4 trust headings | PASS |
| 17 | Desktop 1366 px: 4 cards in one row under the hero, icons visible | PASS |
| 18 | Mobile 390 px: 2×2 cards, text fits | PASS |

**Result:** 18 PASS.


## Step 5: product tabs
| # | Check | Result |
|---|---|---|
| 19 | Deckenleuchten stock rule added; existing rules kept; userErrors empty | PASS |
| 20 | Live Deckenleuchten 66 products, 0 sold out | PASS |
| 21 | Commit before push (d666550, 91de7dc); pushes without errors | PASS |
| 22 | Real tab clicks: 8 / 8 / 8 / 6 visible products | PASS |
| 23 | Desktop 1366: pill tabs, 2 rows of 4, white cards on grey, "Alle ansehen" | PASS |
| 24 | Mobile 390: 2-column cards; tab bar scrolls sideways | PASS |
| 25 | Wandleuchten carousel switched off, not deleted | PASS |

**Result:** 25 PASS.
| 26 | Tabs header matches sample (heading left, pill tabs right, normal case); tab clicks still 8/8/8/6 | PASS |


## Step 6: style grid
| # | Check | Result |
|---|---|---|
| 27 | Drift check before edit; commit before push (b806f69, 5f8fdaa) | PASS |
| 28 | Images taken from existing Files (no upload, no product/collection image change) | PASS |
| 29 | Desktop 1366: bento 610×540 + 4×305×260, correct photos and captions | PASS |
| 30 | Mobile 390: 1 big tile + 2×2, captions fit | PASS |
| 31 | 5 tile links go to the right collections, all HTTP 200 | PASS |
| 32 | No white gap between tabs and style grid; counts without brackets | PASS (after fix) |

**Result:** 32 PASS.


## Step 7: Transformatoren banner
| # | Check | Result |
|---|---|---|
| 33 | Chip claims checked against the collection; false "Konstantstrom" replaced | PASS |
| 34 | Commit before push (fb8de2a, 1b28ac0, bb1db77) | PASS |
| 35 | Columns and button inside the box (desktop and mobile) | PASS (after fix) |
| 36 | Product image visible inside its card | PASS (after fix) |
| 37 | Button links to /collections/transformatoren | PASS |
| 38 | Image reused from Files, no upload | PASS |

**Result:** 38 PASS.
| 39 | Banner chips link to the 6 collections; all HTTP 200, counts 12/30/12/16/5/67 | PASS |


## Step 9: SEO text
| # | Check | Result |
|---|---|---|
| 40 | Heading is H2 (no second H1); title and meta description present | PASS |
| 41 | All service claims match verified store facts | PASS |
| 42 | 10 internal links render and point to live collections (HTTP 200) | PASS |
| 43 | Desktop 2 columns in white card; mobile 1 column, text fits | PASS |
| 44 | Commit before push (e904676) | PASS |

**Result:** 44 PASS. Open (optional): no text H1 on the homepage (logo image is the H1).


## Product cards edge-to-edge
| # | Check | Result |
|---|---|---|
| 45 | Photos fill the card width with no inner frame (tabs + Lampenschirme row) | PASS |
| 46 | Card corners still rounded (15 px, overflow hidden); text padding unchanged | PASS |
| 47 | Mobile cards correct | PASS |
| 48 | Trust bar on the grey scheme (no white band), no divider lines; desktop + mobile | PASS |
| 49 | Hover glow = Default scheme primary button colour (#0d53bb) on 4 element types, real mouse hover | PASS |
| 50 | No colour scheme changed (product.layout-2 unaffected) | PASS |


## Frosted-glass sticky header
| # | Check | Result |
|---|---|---|
| 51 | Glass effect only while stuck; page top unchanged | PASS |
| 52 | Homepage + collection page, desktop + mobile | PASS |
| 53 | Mini-cart and mobile menu still full-screen with the effect on | PASS |
| 54 | Commit before push (154723d) | PASS |
| 55 | Editor drift snapshotted before the change (0fafdbf) | PASS |
| 56 | Tabs → style grid gap reduced (~97 → 58 px), desktop + mobile | PASS |
| 57 | Transformatoren banner glass panel, desktop + mobile, text readable | PASS |
| 58 | Glass footer on homepage + collection page, desktop + mobile; card inside the screen | PASS |
| 59 | Commit before push (51550ae) | PASS |
| 60 | Footer card centred and aligned with bottom row at 1920 / 1366 / 390 | PASS |
| 61 | No white band between SEO section and footer | PASS |
| 62 | Glass header at top of page (1920/1366/390) and while stuck; switches back correctly | PASS |
| 63 | Mobile menu and mini-cart full-screen with top-state glass | PASS |
| 64 | Style grid mobile tiles square, whole photo visible (390/360); desktop unchanged | PASS |


## Collections, filters, menu (HOMING-COLL-2026-12-31-002)
| # | Check | Result |
|---|---|---|
| 65 | 3 product options renamed (Farbe → Ausführung ×2, Lichtfarbe ×1); variants unchanged on storefront (5/4/2) | PASS |
| 66 | 12 cable products tagged; live sub-collection counts 12 / 5 / 18 / 11 as expected | PASS |
| 67 | Plug-in pendant type → Pendelleuchten; collections pendelleuchten + leuchten; cable collection 60 → 59 | PASS |
| 68 | Pendelleuchten excludes pendel-kabelset: live 306 → 273, 0 sets left; Pendel-Kabelsets still 30 | PASS |
| 69 | Lampenzubehör top menu shows 4 cable sub-collections on real hover; other 5 items unchanged | PASS |
| 70 | Audit of in-stock rule: 40/55 have it, 15 listed (3 ANY collections flagged) — no change made | PASS (report) |

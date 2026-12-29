# Validation — LEDSone UK `all-product-cat` size trim + `?ref=wholesale_trendy` removal (2026-12-29)

## SEO-REF-PARAM-2026-12-29-001

| # | Check | Method | Result |
|---|---|---|---|
| 1 | Source of `?ref=wholesale_trendy` found | grep in theme: `sections/wholesale-trendy-discovery.liquid:388` | PASS |
| 2 | Live homepage had the param | live fetch: 3 links (ceiling-lights-for-flash-lights, led-bulbs, led-panels) | PASS |
| 3 | Attribution impact checked and decided | referralCode seen in sales data; homepage-tracker.js covers clicks; Piranav chose to remove | PASS |
| 4 | Live fix applied | Piranav edited the live theme and confirmed it works | PASS (owner-confirmed) |
| 5 | Local copy matches live | local line 388 changed to `{{ col.url }}` | PASS |
| 6 | Live homepage has 0 `?ref=wholesale_trendy` (Claude fetch) | not re-fetched: Piranav stopped the check and confirmed it works | NOT RUN |

## SEO-CAT-SIZE-2026-12-29-001

| # | Check | Method | Result |
|---|---|---|---|
| 1 | Card attributes used by JS identified | read live inline script: `data-collection`, `data-title`, `data-color/size/bulb/watt/volt/type` | PASS |
| 2 | Tag search not used | Piranav confirmed | PASS |
| 3 | Liquid tags balanced after edit | for 21/21, if 28/28, unless 1/1, paginate 2/2, comment 7/7, case 1/1 | PASS |
| 4 | Live HTML size reduced | 9.45 MB → 4.73 MB | PASS |
| 5 | Card count unchanged | 4,110 → 4,110 | PASS |
| 6 | `data-collection` only catalogue handles | 86,714 non-catalogue handles → 0; 0 empty | PASS |
| 7 | Internal tags removed from public HTML | 1,134 cards → 0 | PASS |
| 8 | Compare-at prices unchanged | 2,011 → 2,011 | PASS |
| 9 | Filter JS still present | `applyFilters` found | PASS |
| 10 | Browser test: search, 7 filters, category links, Clear All, card look | Piranav | PENDING |
| 11 | Page under Google's 2 MB limit | 4.73 MB | FAIL (expected: Phase B needed) |

**Totals:** REF 5 PASS / 1 NOT RUN. CAT-SIZE 9 PASS / 1 PENDING / 1 FAIL (expected, Phase B).

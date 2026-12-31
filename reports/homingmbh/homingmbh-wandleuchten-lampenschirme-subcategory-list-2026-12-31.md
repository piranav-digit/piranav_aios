# Homingmbh: Wandleuchten + Lampenschirme sub-collections, SKU-based list (for Piranav review)

**Date:** 2026-12-31 · **Status:** DONE 2026-12-31 (step 12, approved "ok": curve-arm not in Schwanenhals; Zubehör under Lampenschirme). See evidence §Step 12.

**Source:**
- Live storefront feeds: `/collections/wandleuchten` (76 live products) and `/collections/lampenschirme` (161).
- Combo SKUs split on `+`; pack suffix removed (KB SKU rule 1); ENC codes resolved via `sku_original` (rule 4).
- Each part's meaning comes from `inventory.products.title` (ledsone-db-mcp).
- Classifier: `reports/homingmbh/classify_wall_shade_sku-2026-12-31.py`.

**Collections:** all sub-collections use rule = tag AND stock > 0. Counts below are "live / in stock".

## SKU decoding

| Part prefix | Inventory title (example) | Tag |
|---|---|---|
| `WSHR`, `WSNW`, `WSTR` | "Wall Light Sconce **Swan Neck** Mount" | `wand-schwanenhals` |
| `WSWH`, `WSCH` | "Sconce Style **Curve Arm**", "Curvey wall scone" | decision 1 |
| `WSLS`, `WSST` + titles with verstellbar/schwenk… | "Wall Light Sconce **Adjustable** Light Holder Mount" | `wand-verstellbar` (new) |
| `WC…` (not `WCCYSP`, `WCRT`) | "Wire cage", "Lamp Cage", "Balloon Shape" | `wand-kafig` / `shade-drahtkafig` |
| `LS…` (not `LSFC`, `LSGLULSG`) | metal shades: "Metal Lampshade", "Brushed Copper" … | `shade-metall` |
| `LSFC`, `TPFC`, `WCRT` | "fabric ceiling lamp", "fabric table lamp", "rattan barrel cage" | `shade-stoff` (new) |
| `LSGLULSG`, `WCCYSP` | "glass shade", "Glass Lamp Cage" | `shade-glas` |
| only `SCRN` / `RPM` / `RPR` / `HRE` | "Shade ring", "Reducer Ring" | `shade-zubehoer` (new) |
| `WSFS`, `WSHL`, `WL…` | plain sconce / full set / LED wall light | no sub-tag (stays in Wandleuchten only) |

## Summary and recommendation

| Collection | Tag | Live / in stock | Recommendation |
|---|---|---|---|
| Schwanenhals-Wandleuchten | `wand-schwanenhals` | 22 / 22 | Fill + menu link |
| Verstellbare Wandleuchten (NEW) | `wand-verstellbar` | 39 / 39 | Create + menu link |
| Käfig-Wandleuchten | `wand-kafig` | 10 / 10 | Fill + menu link |
| Außen-Wandleuchten | `wand-aussen` | 1 / 1 | 1 product: tag, but no menu link (overlaps Außenleuchten) |
| Holz-Wandleuchten | `wand-holz` | 1 / 1 | 1 product: tag, but no menu link |
| Hanfseil-Wandleuchten | `wand-hanfseil` | 0 / 0 | 0: no menu link |
| Glas-Wandleuchten | `wand-glas` | 0 / 0 | 0: no menu link |
| Metall-Lampenschirme | `shade-metall` | 69 / 67 | Fill + menu link |
| Drahtkäfig-Lampenschirme | `shade-drahtkafig` | 71 / 63 | Fill + menu link |
| Stoff-Lampenschirme (NEW) | `shade-stoff` | 14 / 13 | Create + menu link |
| Lampenschirm-Zubehör (NEW) | `shade-zubehoer` | 5 / 5 | Create + menu link |
| Glas-Lampenschirme | `shade-glas` | 2 / 1 | 2 (1 in stock): tag, no menu link |
| Käfig-Lampenschirme | `shade-kafig` | 0 / 0 | Duplicate of Drahtkäfig: leave empty, no menu link |

- Wall lights with 2 tags: 6 cage + adjustable, 2 cage + swan neck.
- **11 wall lights** get no sub-tag. They are plain sconces (`WSFS`, `WSHL`, `WL…`) or curve-arm, and stay in Wandleuchten only.

## Menu plan (live theme)

- **Leuchten › Wandleuchten** gets children: Schwanenhals, Verstellbar, Käfig. Done with `menuUpdate` on menu-leuchten, the same way as Pendelleuchten.
- **Lampenschirme** in the header is a plain link today. Make it a dropdown:
  - create menu `menu-lampenschirme` with Metall, Drahtkäfig, Stoff, Zubehör;
  - change that header block from `single_link` to `dropdown` in `settings_data.json` (theme push, committed first);
  - the hover flyout fix from step 7b already covers it.
- The near-empty / duplicate collections stay unlinked. They are linked only in the unused `hauptnavigation` menu.

## Decision points

1. **Curve-arm wall lights (7)** — `WSWH`/`WSCH` "Curve Arm". Visually close to swan neck, but the inventory does not call them that. Add them to Schwanenhals (it would then have 29)? Default: **no**, strict SKU.
2. **Lampenschirm-Zubehör (5 rings / plates)**: put it in the Lampenschirme dropdown (proposed), or under Lampenzubehör?
3. **Lampenschirme header dropdown**: OK to change the header block (theme change)?

## Lists

### Schwanenhals-Wandleuchten (22)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 11346050548049 | Vintage Scheunenlampe – Industrie Schwanenhals Wandleuchte | `CRSF100SN + LSHH240BS + LSLC180BS + LSOL180BS` | yes |
| 2 | 11346050285905 | Wandlampe Satin Nickel Metal Lampenhalterung | `CRSF100SN + LSDM220SN + WSNW170SN` | yes |
| 3 | 11346049106257 | Retro Wandleuchte Schwanenhals Farbige Wandlampe | `CRSF100GS + LSHQ150GY + LSHQ150OR + LSHQ150PI` | yes |
| 4 | 11346048188753 | Wandlampe mit Schwanenhals Satinnikel Schlafzimmerlampen | `CRSF100SN + LSFT220SN + SCRN70SN + WSNW170SN` | yes |
| 5 | 11346047238481 | Vintage Wandleuchte Industrie gewellt Wandlampe | `CRSF100CO + CRSF100SN + LSUL220BS + LSUL220RR` | yes |
| 6 | 11346046648657 | Vintage Wandlampe Ø22cm Metall Industrie | `CRSF100CH + CRSF100SN + LSTF40CH + LSTF40SN` | yes |
| 7 | 11346046484817 | Modern Chrome farbe wandleuchte treppenhaus innen lampe | `CRSF100CH + LSDM220CH + WSNW170CH` | yes |
| 8 | 11346045698385 | Industrielle Wandleuchten Trommelkäfig Lampenschirm | `CRSF100BM + WCB4BM + WSTR135BM` | yes |
| 9 | 11346045600081 | Retro Wandleuchte aus Eisen / Gebürstetes Silber / E27 | `CRSF100BM + LSUL220BS + WSTR135BM` | yes |
| 10 | 11346045534545 | Vintage Wandleuchte mit Schalterhalter Metall Wandlampen | `CRSF100BM + LSUL220BC + LSUL220BM + LSUL220RR` | yes |
| 11 | 11346045403473 | Schwanenhals Wandleuchte mit Schalter – Vintage Industrie E27 / Ø 22cm / E27 | `CRSF100BM + LSFT220GR + WSTR135BM` | yes |
| 12 | 11346045305169 | Vintage Schwanenhals Wandleuchte E27 Silber – Ø 21 cm Kuppelschirm | `CRSF100BM + LSCY210BS + WSTR135BM` | yes |
| 13 | 11346045010257 | Vintage Schwanenhals Wandleuchte E27 Schwarz Gold – Ø 21 cm Kuppelschirm | `CRSF100BM + LSCY210BG + WSTR135BM` | yes |
| 14 | 11346039701841 | Wandleuchte Schlafzimmer für Festinstallation | `CRSF100BM + LSUL220BM + LSUL220BS + LSUL220RR` | yes |
| 15 | 11326149493073 | Wandlampe Wandleuchte Retro Vintage Industrial E27 Metallwandleuchte Für Den Inn | `CRSF100BM + LSTF40BC + LSTF40CH + LSTF40SN` | yes |
| 16 | 11326148280657 | Vintage Schwanenhals Wandleuchte Innen | `CRSF100BM + LSFT220GI + WSHR135BM` | yes |
| 17 | 11326146740561 | Vintage Schwanenhals Wandleuchte Innen | `CRSF100BM + LSFT220RO + WSHR135BM` | yes |
| 18 | 11326145397073 | Industrial-Stil Retro schwanenhals Wandleuchte | `CRSF100BM + LSFT220PI + WSHR135BM` | yes |
| 19 | 11326143889745 | Wandleuchte im Vintage-Stil 22 cm Lampenschirm mit Arm | `CRSF100BM + LSFT220FG + WSHR135BM` | yes |
| 20 | 11326142021969 | Retro Wandlampe im Industrie-Stil Schwanenhals | `CRSF100BM + LSDM220CH + WSHR135BM` | yes |
| 21 | 11326132289873 | Vintage Industrie Schwanenhals E27 Wandleuchten | `CRFF140GL + ICT130E2760 + WCBLBM + WSWH135BM` | yes |
| 22 | 11326110040401 | Vintage Industrie Wandlampe – Retro Wandleuchte Metall | `CRFF108BM + LDMST64E274 + LSOL180BB + LSOL180BG` | yes |

### Verstellbare Wandleuchten (new) (39)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 11346059657553 | Retro Schwenkarm Wandleuchte – Industrie Leseleuchte Bett Loft / Ø 32cm / E27 | `LSMS320BG + LSMS320BI + LSMS320BT + LSMS320CB` | yes |
| 2 | 11346059395409 | Vintage Wandleuchte E27 Wandlampe verstellbarem Arm | `WSFS1YBYB` | yes |
| 3 | 11346058838353 | Vintage Wandleuchte Verstellbar Ø21cm Industrial | `LSDO210BM + LSDO210RE + LSDO210WH + WSFS1BMYB` | yes |
| 4 | 11346052383057 | LED Wandleuchte Innen E27 Schwarz Metall Up Down Wandlampe Flur Treppe Modern | `CRFF100BM + LDMST64E274 + LSTF40BM + SCRN70BM` | yes |
| 5 | 11346052153681 | Vintage Wandleuchte Innen Paar Fassung Retro schwarz Wandleuchter Lampe | `CRSF100BM + LSFT220BG + SCRN70BM + WSLS155YB` | yes |
| 6 | 11346051989841 | wandlampe vintage innen 180° schwenkbare Wandleuchte | `CRSF120CO + LSDO210BC + LSDO210BG + LSDO210BI` | yes |
| 7 | 11346051400017 | Wandlampe Vintage 180° verstellbar / E27 Wandleuchte | `CRSF120BM + LSDO210BI + LSDO210RR + WSLS155CO` | yes |
| 8 | 11346051203409 | Wandlampe Vintage E27 Industrie Innen Verstellbare | `CRSF108GB + CRSF108RO + CRSF108YB + WSST70GB` | yes |
| 9 | 11346050777425 | Vintage Wandleuchte, Metall, E27-Wandlampe, 180° Verstellbar Edison Wandspot | `CRSF108FG + WSST70FG` | yes |
| 10 | 11346049859921 | Vintage Wandleuchte verstellbar Industrie-Stil | `CRSF100RO + LSFT220BI + LSFT220BM + LSFT220GR` | yes |
| 11 | 11346049433937 | Schwarze Innengold Wandleuchte / Verstellbare | `CRSF100HBM + LSCY210BG + WSLS155YB` | yes |
| 12 | 11346048909649 | Wandleuchte Schwarz Gold – Vintage Verstellbare Wandlampe / Ø 22cm / E27 | `CRSF100GS + LSFT220GS + SCRN70BM + WSLS155YB` | yes |
| 13 | 11346048581969 | Retro Vintage Wandleuchte E27 Wandspot Metall Design Lampenschirm 24cm Industrie | `CRSF100GB + LSHH240BB + WSLS155GB` | yes |
| 14 | 11346046124369 | Moderne Wandleuchte Retro Wandlampe E27 Lampenfassung | `CRSF100CH + CRSF100SN + LSTF40CH + LSTF40SN` | yes |
| 15 | 11346046058833 | Chrom Retro Industrie Wandleuchte verstellbar E27 Leuchte | `CRSF100CH + LSDM220CH + WSLS155CH` | yes |
| 16 | 11346045993297 | Vintage Wandleuchte Innen Verstellbar Wandlampe Metall E27 | `CRSF100CH + CRSF100CO + CRSF100GB + CRSF100RO` | yes |
| 17 | 11346044649809 | Vintage Wandleuchte E27 Schwarzer Drahtkafig Lampenschirm Verstellbarer ArmLampe | `CRSF100BM + WCWDBM + WSLS155YB` | yes |
| 18 | 11346044354897 | Industrie Nachttisch Wandleuchte mit Metallkäfig Design | `CRSF100BM + WCBLBM + WSLS155YB` | yes |
| 19 | 11346044158289 | Vintage Wandleuchte Industrial Metall E27 Innen | `CRSF100BM + LSLC180BM + LSOL180BM + LSOL220YB` | yes |
| 20 | 11346043306321 | Industrial Wandleuchten Metall-Design Wandlampe | `CRSF100BM + LSTL260BC + LSTL260RR + SCRN70BM` | yes |
| 21 | 11346042487121 | E27 Wandleuchte Innen Vintage Dimmbar Wandlampe Metall Industrial Retro Lampe | `CRSF100BM + LSOL180BM + SCRN70BM + WSLS155YB` | yes |
| 22 | 11346042224977 | Retro Wandleuchte Industrie-Design E27 Metall | `CRSF100CO + LSOL180RR + SCRN70CO + WSLS155CO` | yes |
| 23 | 11346041995601 | Vintage Wandleuchte Schwarz Industrial E27 Wandlampe | `CRSF100BM + LSLC180BM + LSOL180BG + LSUL220BM` | yes |
| 24 | 11346041700689 | Retro Wandlampe Vintage Innen wandleuchten industrieller Wandspot Lampe 240V | `CRSF100BM + LSLC180BC + WSLS155YB` | yes |
| 25 | 11346041504081 | Industrie Wandleuchte aus Metall mit Kegelförmiger Schirm | `CRSF100BM + LSFT220BG + LSFT220BI + LSFT220BM` | yes |
| 26 | 11346041340241 | Wandleuchte Retro Wandstrahler Vintage Wandspot E27 verstellbare flur | `CRSF100BM + LSDO210BM + LSDO210GY + LSDO210NB` | yes |
| 27 | 11346041307473 | Retro Wandleuchte Deckenpendelleuchte Metall E27 Fassung Verstellbarer Arm 180° | `CRSF100BM + LSDO210BC + WSLS155YB` | yes |
| 28 | 11346040783185 | Retro Wandleuchte Konisch Messing Verstellbar E27 | `CRSF100BM + LSCP150OR + LSCP150PI + LSCP150YE` | yes |
| 29 | 11346040553809 | Wandleuchte Vintage Industrial Metallkafig Lampenschirm Leuchte Wandlampe E27 | `CRSF100BM + CRSF100CO + WCB5BM + WCB5RR` | yes |
| 30 | 11346040389969 | Vintage bunte Halbkugel Wandleuchte mit Industrial 180° verstellbarem/ Ø 29cm | `CRSF100BM + LSCY290BL + LSCY290BS + LSCY290GY` | yes |
| 31 | 11346039931217 | Rustikale rote Wandleuchte & Deckenleuchten Wandlampe | `CRSF100BM + LSDO210RR + WSLS155CO` | yes |
| 32 | 11326113022289 | Vintage Wandleuchte mit Metallkorb – Retro Käfigdesign, E27 | `CRFF108BM + LDMST64E274 + WCBLBM + WCBNBM` | yes |
| 33 | 11326107517265 | Industrial Wandleuchte 180°verstellbarer Arm Vintage Wandlampe Deckenleuchte E27 | `CRFF100BM + CRSF100BM + LSDO210BG + LSDO210BI` | yes |
| 34 | 11326105878865 | Verstellbar wandleuchten innen bunte lampen Ø 22cm | `CRSF100BM + LSFT220BI + LSFT220GR + SCRN70BM` | yes |
| 35 | 11326104306001 | Vintage Wandleuchte Innen schwarz Industrial Wandlampe | `CRFF100BM + LSFT220BM + LSLC180BM + LSOL180BG` | yes |
| 36 | 11326101422417 | Wandleuchte schwarz innen gold & verstellbarer Arm | `CRFF100BM + LSDO210BG + WSLS155YB` | yes |
| 37 | 11326100046161 | Vintage Wandleuchte Industriestil Retro Lampe | `CRFF100BM + WSLS155YB` | yes |
| 38 | 11326096310609 | E27 Wandleuchte innen Wandlampe Vintage Verstellbare Industrie Antik Retro | `CRFF100BM + WCDCBM + WSLS155GB` | yes |
| 39 | 11326093721937 | Vintage Deckenabhänger,Wandleuchte Diamant Drahtkäfig | `CRFF100BM + WCDCBC + WSLS155GB` | yes |

### Käfig-Wandleuchten (10)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 11346055889233 | Wandleuchte Industrial Drahtkäfig E27 Vintage Wandlampe | `HRE2738BM + WCBNBC + WSDM240BC` | yes |
| 2 | 11346045698385 | Industrielle Wandleuchten Trommelkäfig Lampenschirm | `CRSF100BM + WCB4BM + WSTR135BM` | yes |
| 3 | 11346044649809 | Vintage Wandleuchte E27 Schwarzer Drahtkafig Lampenschirm Verstellbarer ArmLampe | `CRSF100BM + WCWDBM + WSLS155YB` | yes |
| 4 | 11346044354897 | Industrie Nachttisch Wandleuchte mit Metallkäfig Design | `CRSF100BM + WCBLBM + WSLS155YB` | yes |
| 5 | 11346040553809 | Wandleuchte Vintage Industrial Metallkafig Lampenschirm Leuchte Wandlampe E27 | `CRSF100BM + CRSF100CO + WCB5BM + WCB5RR` | yes |
| 6 | 11326132289873 | Vintage Industrie Schwanenhals E27 Wandleuchten | `CRFF140GL + ICT130E2760 + WCBLBM + WSWH135BM` | yes |
| 7 | 11326130487633 | Vintage wandlampe Wandspot Wandleuchte wandlampe innen Wand Lampe Licht 240V | `CRFF140GL + WCBLBM + WSWH135BM` | yes |
| 8 | 11326113022289 | Vintage Wandleuchte mit Metallkorb – Retro Käfigdesign, E27 | `CRFF108BM + LDMST64E274 + WCBLBM + WCBNBM` | yes |
| 9 | 11326096310609 | E27 Wandleuchte innen Wandlampe Vintage Verstellbare Industrie Antik Retro | `CRFF100BM + WCDCBM + WSLS155GB` | yes |
| 10 | 11326093721937 | Vintage Deckenabhänger,Wandleuchte Diamant Drahtkäfig | `CRFF100BM + WCDCBC + WSLS155GB` | yes |

### Außen-Wandleuchten (1)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 11346054152529 | 3W LED Wandlampe IP54 Warmweiß für Innen & Außen | `WLRO1TBM` | yes |

### Holz-Wandleuchten (1)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 11346053136721 | Moderne LED Holz Wandleuchte-Innen Up & Down /GU10 | `WLBB225 + WLOB200` | yes |

### Decision 1: curve-arm wall lights (not tagged Schwanenhals by default) (7)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 11346048680273 | Vintage Retro Industrial Wandleuchte | `CRSF100GR + LSFT220GR + WSCH135GR` | yes |
| 2 | 11326133829969 | Industrielle Wandleuchte Eisen Lampenschirm E27 Deckenleuchte Wandlampe | `CRFF140GL + LSDO210BG + WSWH135BM` | yes |
| 3 | 11326130487633 | Vintage wandlampe Wandspot Wandleuchte wandlampe innen Wand Lampe Licht 240V | `CRFF140GL + WCBLBM + WSWH135BM` | yes |
| 4 | 11326127636817 | Wandleuchte Schwarz Industrial innen weiße Lampe | `CRFF140GL + LSFT220BI + WSWH135BM` | yes |
| 5 | 11326126588241 | Retro-Kuppel-Wandleuchte, Industrie-Wandleuchte aus Metall | `CRFF140GL + LSDO210NB + LSDO210OR + LSDO210RE` | yes |
| 6 | 11326123147601 | Vintage Farmhouse Wandleuchte – Industrie Wandlampe Bett / Ø 21cm / E27 | `CRFF140GL + LSDO210BC + LSDO210BG + LSDO210BM` | yes |
| 7 | 11326120132945 | Vintage Wand Leuchten Flur Dielen Strahler Wandleuchte | `CRFF140BM + LSDO210BC + LSDO210BG + LSDO210BI` | yes |

### Wall lights with no sub-tag (11)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 11346059821393 | Industrielle E27 Wandleuchte - Vintage Wandlampe Innen | `WSHLBM` | yes |
| 2 | 11346060214609 | Industrial Wandlampe Galgen Schwarz Weiß / Retro Wandleuchte 1/2/3er Set E27 | `LDMST64E274 + WSHLBM` | yes |
| 3 | 11346059198801 | Vintage Wandleuchte Industrial - Schwarz & Messing | `LSFT220BG + SCRN70BM + WSFS1BMYB` | yes |
| 4 | 11346057724241 | Vintage Wandlampe E27 Wandspot Retro Wandleuchte matt Industrie Wohnzimmer Flur | `LSOL180BM + SCRN70BA + WSFS1BMBM` | yes |
| 5 | 11346056839505 | Antik Wandleuchte Shabby Chic – Vintage Industrie Wandlampe / Ø 24cm / E27 | `LSHH240BS + WSFS1BMBM` | yes |
| 6 | 11346048680273 | Vintage Retro Industrial Wandleuchte | `CRSF100GR + LSFT220GR + WSCH135GR` | yes |
| 7 | 11326133829969 | Industrielle Wandleuchte Eisen Lampenschirm E27 Deckenleuchte Wandlampe | `CRFF140GL + LSDO210BG + WSWH135BM` | yes |
| 8 | 11326127636817 | Wandleuchte Schwarz Industrial innen weiße Lampe | `CRFF140GL + LSFT220BI + WSWH135BM` | yes |
| 9 | 11326126588241 | Retro-Kuppel-Wandleuchte, Industrie-Wandleuchte aus Metall | `CRFF140GL + LSDO210NB + LSDO210OR + LSDO210RE` | yes |
| 10 | 11326123147601 | Vintage Farmhouse Wandleuchte – Industrie Wandlampe Bett / Ø 21cm / E27 | `CRFF140GL + LSDO210BC + LSDO210BG + LSDO210BM` | yes |
| 11 | 11326120132945 | Vintage Wand Leuchten Flur Dielen Strahler Wandleuchte | `CRFF140BM + LSDO210BC + LSDO210BG + LSDO210BI` | yes |

### Metall-Lampenschirme (69)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 15637492269393 | Retro Lampenchirm Fur Pendelleuchte & Hängelampe / Ø 26cm | `LSTL260BC + LSTL260BI + LSTL260RR + RPR44WH` | yes |
| 2 | 15637492138321 | Metall-Lampenschirm Schwarz 30cm Easy Fit | `LSSS300BM + RPR44WH` | yes |
| 3 | 15637491810641 | Modern Metall Decke Lampenschirme für Schlafzimmer Küche Antike Lampenschirm | `LSSS300SN + RPR44WH` | yes |
| 4 | 15637491745105 | Moderne rote Deckenlampenschirme | `LSSS300RE + RPR44WH` | yes |
| 5 | 15637491679569 | Moderner Industrie-Deckenlampenschirm aus Metall – gebürstetes Silber | `LSSS300BS + RPR44WH` | yes |
| 6 | 15637491646801 | Vintage Harbour Lampenschirm – Easy Fit Industrie Lampenschirm / Ø30cm / E27 | `LSSS300BI + LSSS300BL + LSSS300GB + LSSS300GR` | yes |
| 7 | 15637491351889 | Einfache Montage Industrial Lampenschirm Metall Schwarz Gold | `LSSS300BG + RPR44WH` | yes |
| 8 | 15637491286353 | Vintage Moderner kleiner Lampenschirm / Ø22cm Gelbmessing | `LSOL220YB` | yes |
| 9 | 15637491155281 | Vintage-Industrie-Retro-Hängelampenschirme | `LSOL220CO + RPR44WH` | yes |
| 10 | 15637491220817 | Retro Hängelampenschirm Metall Ø22cm Einfach Montage | `LSOL220SN + RPR44WH` | yes |
| 11 | 15637491089745 | Vintage Pendelschirm Metall Lampenschirm Schlafzimmer Lichtkegelschirme | `LSFT220BU` | no |
| 12 | 15637490958673 | Lampenschirm schwarz gold 29cm Fur Hangelampen | `LSDO210BG + RPR44WH` | yes |
| 13 | 15637490827601 | Metall Lampenschirm Französisches Gold Ø 22cm | `LSDM220FG` | yes |
| 14 | 15637490794833 | Industrielampe Pendelleuchte Retro Decke Lampenschirme | `LSDM220CH + LSDM220FG + LSDM220GB + LSDM220GS` | yes |
| 15 | 15637490663761 | Metall Lampenschirm Einfache Montage Ø 12.7 cm Höhe 13 cm | `LSCP150BA + LSCP150BU + LSCP150GR + LSCP150GY` | yes |
| 16 | 15637490598225 | Modern Teardrop Lampenschirm Fur Schlafzimmer,Wohnzimmer | `LSBS160BM + LSBS160GY + LSBS160OR + LSBS160RE` | yes |
| 17 | 15637490565457 | Lampenschirm für Hängelampe E27 modern deko lampe | `LSBS160BL + LSCY290BL + LSFT220BL + LSSS300BL` | yes |
| 18 | 11437271875921 | Retro Kuppel Lampenschirm Metall 29cm E27 Vintage ~1019 | `LSCY290BB + LSCY290BC + LSCY290BG + LSCY290BI` | yes |
| 19 | 11437159055697 | Großer Vintage Lampenschirm Metall 36cm E27 ~1018 | `LSWD360BC + LSWD360BM + LSWD360BS + LSWD360RR` | yes |
| 20 | 11437142868305 | Vintage Kegel Lampenschirm Metall 18cm E27 ~1017 | `LSLC180BC + LSLC180BM + LSLC180BS + LSLC180RR` | yes |
| 21 | 11437108822353 | Moderner Kuppel Lampenschirm Metall 21cm E27 ~1016 | `LSDO210BB + LSDO210BC + LSDO210BG + LSDO210BI` | yes |
| 22 | 11402319003985 | Retro Coolie Lampenschirm Metall 22cm E27 Kegel ~1015 | `LSFT220BB + LSFT220BL + LSFT220BM + LSFT220CO` | yes |
| 23 | 11402268016977 | Moderner Lampenschirm Metall 30cm E27 Kuppel ~1014 | `LSDO300BI + LSDO300BM + LSDO300BT + LSDO300BU` | yes |
| 24 | 11402245472593 | Vintage Lampenschirm Metall 32cm E27 Industrie ~1013 | `LSMS320BG + LSMS320BI + LSMS320BM + LSMS320BT` | yes |
| 25 | 11325547839825 | Lampenschirm Metall Halbkugel Ø 41cm – Retro Industrie Design | `LSYG410BI + RPR44WH` | yes |
| 26 | 11325547020625 | Vintage Zwiebel Lampenschirm – Industrie Schirm Hängelampe / Ø 31,5cm | `LSWE315BM + LSWE315GY + LSWE315YE` | yes |
| 27 | 11325545644369 | Gebürstete silberne Metall Pendelleuchten Moderner Deckenleuchten Lampenschirm | `LSUL220BS + RPR44WH` | yes |
| 28 | 11325544989009 | Vintage Metall Lampenschirm in Schirmform 22 cm Schirm Deckenleuchte Pendellampe | `LSUL220BM + LSUL220BS + LSUL220RR + RPR44WH` | yes |
| 29 | 11325543940433 | Retro Lampenschirm Metall Gewellt E27 / Ø22 cm | `LSUL220BM + LSUL220RR + RPR44WH` | yes |
| 30 | 11325541548369 | Metall Lampenschirme Pendelleuchte Hängelampe E27 Deckenlampe Retro Loft | `LSUL220BM + LSUL220BS + LSUL220RR` | yes |
| 31 | 11325540335953 | Lampenschirm E27 Deckenleuchte Metall Hängelampenschirm Einfache Montage | `LSTL260BI + RPR44WH` | yes |
| 32 | 11325539254609 | Runder flacher Metall Lampenschirm mit Reduzierplatte für Pendel und Deckenleuc | `LSTF40CH + RPR44WH` | yes |
| 33 | 11325537419601 | Vintage Lampenschirm für Pendelleuchten Metall 22cm | `LSTF40BC + LSTF40CH + LSTF40GB + LSTF40SN` | yes |
| 34 | 11325535617361 | Vintage Retro Lampenschirm Industrielampe Deckenlampe Easy Fit Schwarz | `LSTF40BC + LSTF40CH + LSTF40GB + LSTF40SN` | yes |
| 35 | 11325534077265 | Lampenschirm Messing Gebürstet Ø 29cm Flach 29 cm | `LSTF290BB + RPR44WH` | yes |
| 36 | 11325533356369 | E27 Retro Metall 26 cm Lampenschirm mit Reduzierplatte fur Pendel und Deckenleu | `LSRP260SN + RPR44WH` | yes |
| 37 | 11325532176721 | Lampenschirm Industrial – Gehämmertes Metall, 26cm, 5 Farben | `LSRP260SN + RPR44WH` | yes |
| 38 | 11325530800465 | Lampenschirm 22cm Kegelschirm Metall Ersatzschirm für Tischlampe Lichtlampe | `LSOL220CO + LSOL220SN` | yes |
| 39 | 11325529194833 | 3 Stück Vintage-Lampenschirme aus Metall einfach zu montieren schwarz E27/B22 | `LSOL180BG + RPR44WH` | yes |
| 40 | 11325527687505 | Vintage Lampenschirm Deckenlampe Hängelampe Retro Schwarz schirm Metall E27 B22 | `LSOL180BG + RPR44WH` | yes |
| 41 | 11325526409553 | Vintage Retro Deckenleuchte Schirm Metall Hängender Anhänger Lampenschirm E27 | `LSOL180BB + LSOL180BM + LSOL180BS + RPR44WH` | yes |
| 42 | 11325524672849 | Vintage Lampenschirm E27 Industrial Design Metall Ø18cm | `LSOL180BB + LSOL180BG + LSOL180BM + LSOL180BS` | yes |
| 43 | 11325522837841 | Metall-Pendellampenschirm, Lampenschirm für Decken, Wand- und Stehlampen | `LSOL180BB + LSOL180BS` | yes |
| 44 | 11325521428817 | Metall Lampenschirm E27 Industrial Stil für Pendelleuchte | `LSMS320BT + LSMS320BU + RPR44WH` | yes |
| 45 | 11325519790417 | Lampenschirme Deckenleuchten Retro Stil gebogen 36cm Metall | `LSLT360BC + LSLT360BS + LSLT360BT + LSLT360NB` | yes |
| 46 | 11325517857105 | Vintage Easy Fit Metall Lampenschirm Ø 18cm | `LSLC180BM + LSLC180BS + LSLC180RR + RPR44WH` | yes |
| 47 | 11325516022097 | Vintage Metall Lampenschirme Einfach zu Montieren | `LSHQ150OR + RPR44WH` | yes |
| 48 | 11325513892177 | Vintage Lampenschirm Metall Ø24cm Mehrfarbig | `LSHH240BB + LSHH240BC + LSHH240BS + LSHH240RR` | yes |
| 49 | 11325511958865 | Lampenschirm E27 Kegel Pendelleuchte 22cm Metall Deckenleuchte 2erSet Hängelampe | `LSFT220PI + RPR44WH` | yes |
| 50 | 11325509992785 | Vintage Metall Lampenschirm Pendelleuchte Industrial Retro Einfache Montage Neu | `LSFT220PI` | yes |
| 51 | 11325508550993 | Vintage Lampenschirm Metall 22cm E27 Bunter Deckenleuchte | `LSFT220GI + RPR44WH` | yes |
| 52 | 11325507273041 | Lampenschirm Retro Industrie Deckenlampe Pendelleuchte Metall Schwarz E27 | `LSFT220GI` | yes |
| 53 | 11325504094545 | 2er Set Lampenschirm Industrie Vintage E27 Metall Ø 22cm | `LSFT220FG + LSFT220RO + RPR44WH` | yes |
| 54 | 11325501866321 | Metall E27 Pendelleuchte Retro Rustikal Deckenlampe Hängeleuchte Vintage Schwarz | `LSFT220FG` | yes |
| 55 | 11325488529745 | Lampenschirm aus Metall für E27, Ø 30 cm | `LSDO300BU + RPR44WH` | yes |
| 56 | 11325487448401 | Metall Lampenschirm 30cm Industrial 2er Pack Schirm fur Decken Pendelleuchten | `LSDO300BT + LSDO300BU + LSDO300NB + RPR44WH` | yes |
| 57 | 11325486235985 | Lampenschirm Metall 30cm Modernes Halbkugel-Design | `LSDO300BT + LSDO300BU + LSDO300NB + RPR44WH` | yes |
| 58 | 11325485285713 | Lampenschirm E27 B22 Metall Retro Industrie Deckenlampe Hängeleuchte | `LSDO210BI + LSDO210RR + RPR44WH` | yes |
| 59 | 11325484630353 | Retro Easy Fit Lampenschirm Metall / Ø 21cm | `LSDO210BI + LSDO210RR + RPR44WH` | yes |
| 60 | 11325483680081 | E27 B22 Metall Lampenschirm 22cm 2er Pack Vintage Pendelleuchte mit Zubehor | `LSDM220CH + RPR44WH` | yes |
| 61 | 11325482860881 | Vintage Metall Lampenschirm E27 aus für Pendelleuchte | `LSCY290CB + LSCY290SN + RPR44WH` | yes |
| 62 | 11325481910609 | Vintage Lampenschirm Esszimmer Pendelleuchte Schirm Ø 29cm | `LSCY290CB + LSCY290SN + RPR44WH` | yes |
| 63 | 11325480730961 | Metall Lampenschirm E27 Vintage Leuchte Deckenlampe Lampenschirm Hängelampe | `LSCY210BM + RPR44WH` | yes |
| 64 | 11325477585233 | Vintage Lampenschirm Deckenlampe Hängelampe Retro Lampenschirm Metall E27 B22 | `LSCY210BM + RPR44WH` | yes |
| 65 | 11325475455313 | Metall Vintage Lampenschirm 21cm 2er Pack Schirm fur Pendelleuchte Deckenlampe | `LSCY210BM + RPR44WH` | yes |
| 66 | 11325474570577 | Lampenschirm Metall Kurvig Vintage Retro E27 B22 Reduzierplatte 21 cm Deckenlamp | `LSCY210BC + RPR44WH` | yes |
| 67 | 11325473456465 | Ø 21cm Metall Lampenschirm für Hängelampe | `LSCY210BC + LSCY210BM + RPR44WH` | yes |
| 68 | 11325472276817 | Lampenschirm E27 Ersatz Deckenlampe 13cm Metall Pendelleuchte Esszimmer Küche | `LSCP150BL` | yes |
| 69 | 11325471228241 | Metall Lochgröße E27 Sockel mehrfarbiger Lampenschirm | `LSBT150PI + RPR44WH` | no |

### Drahtkäfig-Lampenschirme (71)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 15637496856913 | Seerosen lampenschirm metall led deckenleuchte | `WCWYBB` | no |
| 2 | 15637496791377 | Draht-Lampenschirm Schwarz - Diamant Käfig 20cm | `RPR44WH + WCWDBM` | yes |
| 3 | 15637496725841 | Rechteckiger pendelleuchte höhenverstellbar Hängelampe | `WCTCBM` | yes |
| 4 | 15637496594769 | Geometrischer Hängelampenschirm montierender hängender Metalldrahtkäfig | `RPR44WH + WCSLBM` | yes |
| 5 | 15637496430929 | Retro lampenschirm schwarz gestreift Langer Drahtkäfig | `RPR44WH + WCLCBM` | no |
| 6 | 15637495873873 | Moderner geometrischer Käfig Lampenschirm | `RPR44WH + WCDTBM` | yes |
| 7 | 15637495447889 | Rustikaler Zustand Ballon Design Metall Lichtkäfig Gold | `RPR44WH + WCBNGD` | no |
| 8 | 15637495415121 | Ballon Drahtkäfig Lampenschirm Metall Schwarz | `RPR44WH + WCBNBM` | no |
| 9 | 15637495349585 | Industrie Pendelleuchte Lampenschirm Schwarz – Metallkäfig | `RPR44WH + WCBLBM` | yes |
| 10 | 15637495251281 | Metall Lampenschirm Für Pendelleuchte & Hangelampen | `WCBCBB` | yes |
| 11 | 15637495185745 | Industrieller Retro Hängelampenschirm, tonnenförmiger Metall Deckenlampenschirm | `RPR44WH + WCB7WH` | no |
| 12 | 15637495087441 | Stilvolle Moderne Lampenschirme - Schlichtes und Elegantes Design | `RPR44WH + WCB6BS` | yes |
| 13 | 15637494726993 | Easy Fit Drum Lampenschirm Pendelleuchte Shade Brushed Silver Farbe | `RPR44WH + WCB5BS` | yes |
| 14 | 15637494169937 | Marokkanischer Ornament Lampenschirm – Weiß Easy Fit / Ø 9,5cm / E27 , B22 | `RPR44WH + WCB4WH` | yes |
| 15 | 15637493580113 | Schwarze Lampenschirm Vintage Metall pendelleuchte | `RPR44WH + WCB7BM` | yes |
| 16 | 15637493547345 | Easy Fit Drum Lampenschirm Pendelleuchte Shade Rustikale Rote Farbe | `RPR44WH + WCB5RR` | yes |
| 17 | 15637493514577 | Retro Tischlampe mit Lampenschirm Für Pendelleuchte | `RPR44WH + WCB4BB` | yes |
| 18 | 15637493416273 | Elegante Retro Lichtschirme Industriedecke in Schwarz Metall Lampenkäfig | `RPR44WH + WCB3BM` | no |
| 19 | 15637493317969 | Weiß metall Drahtrahmen Drahtkäfig Lampenlicht | `RPR44WH + WCB5WH` | yes |
| 20 | 15637493252433 | Gebürstetes Kupfer Farbe neuen Stil Drahtkäfig Lampenschirm fassförmig | `RPR44WH + WCB3BC` | yes |
| 21 | 15637493186897 | Pendelleuchte esszimmer design Rustikal Rot Käfigschirm | `RPR44WH + WCB2RR` | yes |
| 22 | 11325634871633 | Industrieller Lampenschirm Drahtkäfig Lampenfassung Lampenabdeckung | `WCWYRE` | yes |
| 23 | 11325633921361 | Retro Drahtkäfig Lampenschirm Metall Hängelampe Vintage Industrie Stil | `WCWYBC` | yes |
| 24 | 11325631856977 | Retro-Hängelampenkäfig E27 – Schwarz mit Hanfdetail | `WCWODVBM` | yes |
| 25 | 11325629989201 | Lampenschirm Rostrot Hängelampenschirm Drahtkäfig | `RPR44WH + WCVCRR` | yes |
| 26 | 11325628186961 | Metall-Drahtkäfig Lampenschirm / Ø 16cm / E27 Fur Wandleuchte | `WCVCBS` | yes |
| 27 | 11325626843473 | Vintage Industrial Metall Kafig Lampenschirm E27 fur Deckenleuchte Pendellampe | `RPR44WH + WCVCBC + WCVCBM + WCVCBS` | yes |
| 28 | 11325623664977 | Vintage Metall Industrial Stil Käfig Lampenschirm | `RPR44WH + WCLNBM` | yes |
| 29 | 11325622747473 | Gold Rustic State Long Metalldraht Lichtkäfig | `RPR44WH + WCLCGD` | no |
| 30 | 11325621961041 | Langem Drahtkäfig-Lampenschirm für E27 Led wandleuchte | `RPR44WH + WCLCFG` | no |
| 31 | 11325620683089 | Moderner Drahtkafig Lampenschirm fur Industrial Deckenleuchte PendellampeE27 B22 | `RPR44WH + WCDTBL + WCDTRE + WCDTWH` | yes |
| 32 | 11325619437905 | Diamond Cage Hanf Lampenschirm aus Metall | `WCDRBM` | yes |
| 33 | 11325618028881 | Industrie Retro Lampenschirm Drahtkäfig | `RPR44WH + WCDCRO` | yes |
| 34 | 11325616357713 | Moderner Lampenkäfig aus Metall – Drahtdesign für Pendelleuchten | `WCDCRO` | yes |
| 35 | 11325615571281 | Industrial Drahtkafig Lampenschirm Pendelleuchte Deckenleuchte Metall20cm Schirm | `RPR44WH + WCDCBM + WCDCRO` | yes |
| 36 | 11325614424401 | Industrieller Drahtkäfig-Lampenschirm mit einfacher Montage | `WCDCBM` | yes |
| 37 | 11325613506897 | Vintage Geometrischer Käfig gebürstetes Kupfer Metall Lampenschirm | `RPR44WH + WCDCBC` | yes |
| 38 | 11325611213137 | Rustikaler roter Lampenschirm Ballonform Metalldrahtkäfig | `RPR44WH + WCBNRR` | yes |
| 39 | 11325609673041 | Chrom Vintage Lampenschirm Ballon Industrial Light Metal Cage | `WCBNCH` | yes |
| 40 | 11325609017681 | Einfach anzubringender Lampenschirm Hängelampen Drahtkäfig | `WCBNBS` | yes |
| 41 | 11325608067409 | Vintage Industrie Hängeleuchte Metallkäfig Deckenlampe Retro E27 Lampenschirm | `WCBNBC + WCDCBC` | yes |
| 42 | 11325606429009 | Vintage Metallkäfig-Lampenschirm Schwarz, 2er-Pack | `RPR44WH + WCBLBM` | yes |
| 43 | 11325605380433 | Lampenschirme Vintage DrahtKäfig Schirm Pendelleuchten Retro Deckenlampenschirm | `RPR44WH + WCVCBC + WCVCBM + WCVCBS` | yes |
| 44 | 11325603610961 | Retro Lampenschirm Drahtkorb Birne E27 , B22 | `RPR44WH + WCVCBC + WCVCBM` | yes |
| 45 | 11325601710417 | Vintage Lampenschirm Käfig aus Metall – Industrial Drahtkorb | `RPR44WH + WCMSBM` | yes |
| 46 | 11325599514961 | Metall lampenschirm Pendelleuchten Käfig Draht Schirm | `RPR44WH + WCLNBM + WCVCBC + WCVCBM` | yes |
| 47 | 11325597679953 | Geometrischer schwarzer Metall Draht Käfig Lampenschirm | `RPR44WH + WCFWROBM` | yes |
| 48 | 11325596008785 | Minimalistische Draht Lampenschirme Pendelleuchten käfig | `RPR44WH + WCDCBM` | yes |
| 49 | 11325594566993 | Draht Ballon Käfig Metall Lampenschirm Kupfer | `RPR44WH + WCBNBC` | yes |
| 50 | 11325592895825 | Lampe Vintage Industrial Draht Lampenschirm | `WCBCBC + WCBCBM + WCBCRR` | yes |
| 51 | 11325591519569 | Lampenschirm Metall Vintage E27 Hängelampe Pendelleuchte Ersatzschirm 2er Set | `RPR44WH + WCB7BC` | yes |
| 52 | 11325589029201 | Einfach zu montierender Lampenschirm aus Metall im antiken Stil zum Aufhängen | `RPR44WH + WCB7BC` | yes |
| 53 | 11325588111697 | Moderner Trommel Metallkafig Lampenschirm Weiß 2er Pack Schirm fur Pendelleuchte | `RPR44WH + WCB5WH` | yes |
| 54 | 11325585490257 | Lampenschirm aus Metalldrahtkäfig, leicht anzubringende Lampenschirme | `RPR44WH + WCB5BM` | yes |
| 55 | 11325584245073 | Drahtkäfig-Lampenschirm, offener Stil – Kupfer gebürstet, 2er-Pack | `RPR44WH + WCB5BC` | yes |
| 56 | 11325582344529 | 4er Set Schwarze Metall Lampenschirme im Drahtkäfig-Design | `RPR44WH + WCB4BM + WCB5BM + WCB6BM` | yes |
| 57 | 11325580280145 | Ersatz Lampenschirm Stehlampe | `RPR44WH + WCB3WH` | yes |
| 58 | 11325578215761 | Rustikal-roter Drahtkäfig-Lampenschirm | `RPR44WH + WCB3RR` | yes |
| 59 | 11325576872273 | Moderner Trommel Kafig Lampenschirm Metall Weiß Schirm Deckenlampe Pendelleuchte | `RPR44WH + WCB2WH + WCB3WH + WCB5WH` | yes |
| 60 | 11325575168337 | Easy Fit Drum Lampenschirm Pendelleuchte Shade Brushed Copper Color | `RPR44WH + WCB5BC` | yes |
| 61 | 11325573923153 | Retro Lampenschirm einfach zu montierender Metallkäfig Vintage | `RPR44WH + WCB3BB` | yes |
| 62 | 11325572874577 | Vintage Lampenschirm Ersatzschirm – Zylinder Vintage Wählbar / E27 , B22 | `RPR44WH + WCB2BS` | yes |
| 63 | 11325570842961 | Moderne Trommel Lampenschirm Rustikale Rote Farbe Retro-Stil | `RPR44WH + WCB7RR` | yes |
| 64 | 11325570122065 | Moderne Trommel Lampenschirm Gebürstet Messing Farbe Retro-Stil | `RPR44WH + WCB7BB` | yes |
| 65 | 11325568778577 | Easy Fit Black Color Drum Lampenschirm Moderner Metallschirm Retro Style | `RPR44WH + WCB6BM` | yes |
| 66 | 11325567762769 | Drum Lampenschirm mit Reduzierplatte für Pendelleuchten | `RPR44WH + WCB5BM` | yes |
| 67 | 11325566976337 | Marokkanischer Ornament Lampenschirm – Schwarz Easy Fit / Ø 9,5cm / E27 , B22 | `RPR44WH + WCB4BM` | yes |
| 68 | 11325565632849 | Lampenschirm für Stehlampe und Hängelampe aus Metall | `RPR44WH + WCB2BM` | yes |
| 69 | 11325564682577 | Neuer Stil Brushed Silver Vintage Metalldrahtkäfig Lampenschirm | `RPR44WH + WCB3BS` | yes |
| 70 | 11325563797841 | Exklusiver Designer Lampenschirm – Modern & Stilvoll | `RPR44WH + WCB1BC + WCB1BM + WCB1BS` | yes |
| 71 | 11325561241937 | E27 Käfig Retro Lampenschirm Industrieller Hängelampe Deckenleuchte Deckenlampe | `WCB1BC + WCB1BM + WCB1BS + WCB1RR` | yes |

### Stoff-Lampenschirme (new) (14)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 15637496562001 | Deckenpendelleuchte Lampenschirm Stoffdesign braunes Rattan | `RPR44WH + WCRTBR` | yes |
| 2 | 15637493023057 | Moderner Coolie Lampenschirm aus weißem Leinen | `RPR44WH + TPFC300OW` | no |
| 3 | 15637492793681 | Konischer Stoff-Lampenschirm E14 E27 – Ø 16 cm | `RPR44WH + TPFC160BT` | yes |
| 4 | 15637491056977 | Plissee Lampenschirm Ø280mm Satin-Optik Deckenleuchte | `LSFC280AS + LSFC280BT + LSFC280GT + LSFC280WH` | yes |
| 5 | 11325625401681 | Rattan Lampenschirm fur Pendelund Deckenleuchten Industrial brauner Lampenschirm | `RPR44WH + WCRTBR` | yes |
| 6 | 11325559177553 | Lampenschirm Coolie-Form Stoff /E27/ Reduzierring | `TPFC280SL` | yes |
| 7 | 11325557965137 | Moderner Stoff Coolie Light Tischlampenschirm | `TPFC280BT` | yes |
| 8 | 11325499736401 | Lampenschirm 30cm Leinen Tischlampe E27 Stehlampe Stoff Ersatzschirm | `LSFC300OW + LSFC300YP + RPR44WH` | yes |
| 9 | 11325496951121 | Vintage Stoff-Lampenschirm E27 Rund | `LSFC300OW + LSFC300YP` | yes |
| 10 | 11325494395217 | Moderner Coolie Stofflampenschirm – weiß – E27 inkl. Reduzierring | `LSFC280WH` | yes |
| 11 | 11325493117265 | Lampenschirme für CooliePendelleuchten Deckenlampenschirme Tischlampenschirme | `LSFC280AS + LSFC280BT + LSFC280GT` | yes |
| 12 | 11325491347793 | Moderner goldener Stoff Lampenschirm fur Steh Decken und Pendelleuchten E27 E14 | `LSFC220GD + RPR44WH` | yes |
| 13 | 11325490397521 | Beiger Leinen Stoff Trommel Lampenschirm Rund 22cm für Tisch& Stehlampen | `LSFC220GD` | yes |
| 14 | 11325489414481 | Lampenschirm Rot Hängelampenschirme Deckenlampenschirme | `LSFC160BU + RPR44WH` | yes |

### Lampenschirm-Zubehör (new) (5)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 11325555966289 | Metallringe für Lampenschirme Chrom Lampenschirmkappe | `SCRN70CH` | yes |
| 2 | 11325554688337 | Vintage Lampenschirmkappe Fur Moderne Pendelleuchte | `SCRN70BW` | yes |
| 3 | 11325553279313 | Vintage E27 Lampenschirm-Halterung Metall Zubehör | `SCRN70BC + SCRN70CH + SCRN70RO + SCRN70SN` | yes |
| 4 | 11325551182161 | E27 Lampenschirm Halterung 70mm Metall Galerie | `SCRN70BC + SCRN70RO + SCRN70SN + SCRN70WH` | yes |
| 5 | 11325549543761 | Metall Reduzierplatte für Lampenschirm Adapter Ring | `RPM40BM` | yes |

### Glas-Lampenschirme (2)

| # | Product ID | Title | SKU parts | In stock |
|---|---|---|---|---|
| 1 | 15637491122513 | Riffle Glas Lampenschirm Getöntem, Ersatz-zylindrischer Schirm E27 | `LSGLULSG + RPR44WH` | no |
| 2 | 11325613080913 | Moderner Kristall Glas Lampenschirm Metallkäfig / Ø 16 cm / E27 | `WCCYSP160BM + WCCYSP160GD` | yes |

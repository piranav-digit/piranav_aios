# Homingmbh: Deckenleuchten clean-up, Kronleuchter + cable products (for Piranav review)

**Date:** 2026-12-31 · **Status:** DONE 2026-12-31 (step 8, approved "ok"). Live: Kronleuchter 6, Deckenleuchten 72 (all 10 cable products left, in stock or not), Einzel 191, Mehrflammig 61.
**Request (Piranav):**
- Separate the chandeliers from Deckenleuchten, the same way as Spinnenlampen.
- Move the "wire" products in Deckenleuchten to their correct collection.

**Source:**
- The 88 products left in Deckenleuchten (ceiling feed minus `pendel-spinne`), with SKUs decoded via `enc_map.txt`.
- `inventory.products` titles (ledsone-db-mcp).

## How the SKU separates them

| SKU parts | Meaning (inventory title) | Belongs in |
|---|---|---|
| `CR…` rose + `LH…` lamp holder / `WS…` swivel fitting, no cable | "Bulb Socket Lamp Holder", "Wall Sconce Light Fitting" mounted straight on the rose | **Deckenleuchten** (flush / semi-flush) |
| `PH…` pendant holder **with cable** | "2 m … Short holder pendant", "Full set … pendant" | **Pendelleuchten**: these are the "wire" products |
| `LSCA…` | "chrome chandelier light", "Crystal Glass Chandelier" | **Kronleuchter** (new) |

## A. Kronleuchter (new collection, tag `decke-kronleuchter`, rule tag + stock > 0; excluded from Deckenleuchten like Spinnenlampen)

| # | Product ID | Title | SKU | In stock |
|---|---|---|---|---|
| 1 | 15632984506705 | Moderner Kronleuchter 6-flammig E14 mit Kristalltropfen | LSCASN9CH6 | yes |
| 2 | 15632983327057 | Kristall Kronleuchter Hängeleuchte Esszimmer 40–80 cm | LSCAGC400/500/600CH | yes |
| 3 | 15632982278481 | Kristall Kronleuchter Hängeleuchte Esszimmer 40–60 cm | LSCAEC400/500CH | yes |
| 4 | 15632981131601 | Moderner Kristall Kronleuchter Deckenleuchte 30cm | LSCACU300CH / LSCAOV300CH | yes |
| 5 | 15632979951953 | Vintage Moderner K9 Kristall Kronleuchter Schwarz/Gold | LSCA400BF | yes |
| 6 | 15632978936145 | Moderner Kristall Kronleuchter Pendelleuchte E14 30-60cm | LSCA300CH | yes |

Not included: "Moderne Kristall Deckenlampe … Kronleuchter" (15632900063569). Its SKU `WCCYSP160` is a "Glass Lamp Cage" on a flush holder, so it stays in Deckenleuchten.

## B. Cable products (`PH…`) typed Deckenleuchten → change type to **Pendelleuchten** + pendant tags

| # | Product ID | Title | Key SKU | Stock | Pendant tags |
|---|---|---|---|---|---|
| 1 | 15632985358673 | Moderne Tropfen Pendelleuchte aus Metall E27 Verstellbar | PHSF1PWR40WH | yes | einzel |
| 2 | 15632977297745 | Vintage Flaschenzug Pendelleuchte E27 Industrial Hängelampe | PHSH2PBRYB + SPWR | yes | einzel (flaschenzug already) |
| 3 | 15632975888721 | Industrielle Pendelleuchte Kronleuchter | PHCH1BMRBM | yes | einzel |
| 4 | 15632968745297 | Einzelkopf Deckenleuchte mit Spinnenmotiv | PHSH2PBRYB | yes | einzel |
| 5 | 15632962748753 | 2-flammige Hängelampe Kupfer Deckenlampe | CRSF1202 + PHFMSH2 ×2 | yes | mehrflammig |
| 6 | 15632955933009 | Französische kronleuchter antik 2 kopf | CRSF1202 + PHFMSH2 ×2 | yes | mehrflammig |
| 7 | 15632942399825 | Industrielle Vintage-Deckenleuchte | CRSF2003 + PHNW ×3 | no | mehrflammig |
| 8 | 15632941547857 | Moderner Kronleuchter aus Metall mit kurvigen Schirmen | CRSF2003 + PHCH ×3 | yes | mehrflammig |
| 9 | 15632930636113 | moderner Loft-Kronleuchter-Vogelkäfig-Lampenschirm | PHSH1PBRYB | yes | einzel |
| 10 | 15632930144593 | Industrielle Pendelleuchte Retro Kronleuchter Deckenleuchte | PHSH1PBRYB | yes | einzel |

Effect on live in-stock counts:

| Collection | Now | After |
|---|---|---|
| Deckenleuchten | 88 | about 73 (−6 Kronleuchter, −9 cable products) |
| Pendelleuchten | — | +10 |
| Einzel | 185 | 191 |
| Mehrflammig | 58 | 61 |
| Kronleuchter | new | 6 |

Also left as it is: the LED panel `LLRO10W` ("Ultraflaches Deckenpanel Einbau") is a recessed ceiling light, so it stays in Deckenleuchten.

# Homingmbh — "Farbe" filter grouping list (Search & Discovery)

Date: 2026-12-31
Source data: public `homingmbh.de/products.json`, 1,046 published products, 250 with a variant option named exactly "Farbe", **136 distinct values**.
Where: Shopify admin → Apps → Search & Discovery → Filters → Farbe → Values. Tick the values of one group → **Group** → enter the group name → repeat.

Rule used: group by the **outside colour** (e.g. "Schwarz innen Gold" = black lamp with gold inside → Schwarz).

| Group name (customer sees) | Tick these values |
|---|---|
| **Schwarz** | All Black · Alles schwarz · Black Gold Line · Glnzendes Schwarz · Glänzend Schwarz · Glänzendes Schwarz · Innen schwarz weiß · Innen schwarzgolden · Matt Schwarz · Schwarz · Schwarz 2 · Schwarz 3 · Schwarz glänzend · Schwarz Gold Innenseite · Schwarz Innen Gold · Schwarz innen Gold · Schwarz innen gold · Schwarz Innen Grün Gold · Schwarz innen weiß · Schwarz innen Weiß · schwarz innen weiß · schwarz mit gelbem Messing · Schwarz und Gold · Schwarz- Weiß innen · Schwarze Goldlinie · Schwarze inner Weiß · Schwarzes Innen Gold · Schwarzes Innengold · Schwarzes Innenweiß · Schwarzes inneres Gold · Schwarzes inneres Weiß · Schwarzes Interieur Weiß · Schwarzweiß |
| **Weiß** | Gebrochenes Weiß · Sahne · Vollweiß · Wei · Weiss · Weiß · weiß · Weiß 3er · Weiß innen schwarz |
| **Grau** | Grau · Grigio |
| **Silber, Chrom & Nickel** | Brushed Silver · Chrom · Gebrstetes Silber · Gebürstetes Silber · Gebürstetes Silber Stil 2 · Silber gebürstet · Nickel satiniert · Satin Nikel · Satin-Nickel · Satin-Nickels · Satiniertes Nickel · satiniertes Nickel · Satinnickel |
| **Kupfer** | Brushed Copper · Gebrstetes Kupfer · Gebürstet Kupfer · Gebürstetes Kupfer · Kupfer · Kupfer gebürstet |
| **Messing** | Gebrstetes Messing · Gebürstetes Messing · Messing gebürstet · Gelber Messing · Gelbes Messing · Gelbes Messing 2 · Gelbmessing · Grnes Messing · Grün Messing · Grüner Messing · Grünes Messing · Grünmessing |
| **Gold** | Französisch Gold · Französisches Gold · Gold · Grünliches Gold · Hell Gold · Metallisches Gold |
| **Roségold & Rosa** | Rosa · Rose · Rosegold · Rosgold · Roségold |
| **Rot** | Burgand · Burgund · Burgunderrot · Rot · rot · Rot 3er · Rustic Red · Rustikal rot · Rustikal Rot · Rustikales Rot · Rustikalrot |
| **Blau** | Blau · blau · Blau 3er · Cyan-Blau · Cyanblau · Dunkelblau · Hellblau · Marineblau · Navy blau · Navy Blau |
| **Grün** | Armeegrün · Grn · Grun · Grün · grün · Grüner Satin · Hellgrün |
| **Gelb** | Gelb |
| **Orange** | Orange · Aprikosensatin |
| **Braun** | Braun · Dunkelbraun · Turmetrisches Sackleinen |
| **Lila** | Lila (single value, leave as is) |

## Not colours — leave ungrouped, fix the product data instead (5 products)

These products use the option name "Farbe" for something else. Grouping can't hide them; renaming the option on the product (e.g. to "Ausführung") removes them from the Farbe filter.

| Product handle | Values in "Farbe" | Suggested option name |
|---|---|---|
| industrielle-vintage-led-pendelleuchte | 1-Fach … 5-Fach | Ausführung |
| industrial-deckenleuchte-flush-mount-metall-vintage | Typ 1 … Typ 4 | Ausführung |
| lampenschirme-fuer-cooliependelleuchten-deckenlampenschirme-tischlampenschirme | Typ 2 Blau · Typ 2 Grün · Typ 2 Sandstein | Ausführung |
| vintage-retro-lampenschirm-industrielampe-deckenlampe-easy-fit-schwarz | Standard | Ausführung |
| 200-led-modul-dc-12v-ac-220v-wasserdicht-15w-fuer-lichtwerbung | Kaltweiß (Typ 3) - AC · Warmweiß - AC | Lichtfarbe |

## Known limits

- Only products with an option named exactly "Farbe" appear. Options like "Halterfarbe", "Lampenfarbe", "Lampenschirmfarbe", "Materialfarbe" (≈ 16 products) are separate and not included.
- ~500 single-colour lamps have no colour option at all (only "Default Title"), so they do not appear under any colour. Full coverage needs a colour metafield on every product.
- The admin list can show extra values from draft/archived products; customers only see values of published products.

## Done 2026-12-31 (Piranav: "yes rename those 5 products")

Renamed via Admin GraphQL `productOptionUpdate` (option name only; values, variants, prices, stock unchanged):

| Product | Option ID | Farbe → | Storefront check |
|---|---|---|---|
| Industrielle Vintage-LED-Pendelleuchte (15633241375057) | 18136155881809 | Ausführung | 5 values, 5 variants |
| Industrial Deckenleuchte Flush Mount Metall Vintage (15632909074769) | 18135800021329 | Ausführung | 4 values, 4 variants |
| 200 * LED Modul DC 12V / AC 220V … (15637724627281) | 18141136486737 | Lichtfarbe | 2 values, 2 variants |

Not renamed (renaming would remove real colours from the filter):
- Vintage Retro Lampenschirm … Easy Fit Schwarz (11325535617361): Farbe = Gebürstetes Kupfer, Grünes Messing, Satiniertes Nickel, **Standard**. Only "Standard" is unclear. Leave ungrouped, or rename that one value once Piranav confirms what colour it is.
- Lampenschirme für CooliePendelleuchten … (11325493117265): Farbe = Typ 2 Blau / Typ 2 Grün / Typ 2 Sandstein. These are colours: group "Typ 2 Blau" → Blau, "Typ 2 Grün" → Grün, "Typ 2 Sandstein" → Braun.

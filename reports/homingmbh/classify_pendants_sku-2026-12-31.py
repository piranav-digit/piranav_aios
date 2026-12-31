"""SKU-based pendant sub-category classification for Homingmbh (read-only).

Rules confirmed against LEDSone inventory.products + KB sku-format-rules.md (2026-12-31):
- ENC codes -> inventory.products.sku_original (KB Rule 4); combos split on '+' (Rule 2);
  <char>PK pack suffix gives the component quantity (Rule 1; A = 10).
- Ceiling rose outlets: CRSF120N / CRSF200N / CRFF200N / CRFF500N = N outlets ("N Outlet", "N Way");
  CRFF500 (no digit) = square plate, outlets = holder quantity. Single roses (CRSF100/120, CRFF100/108/140).
- Multi-light (Mehrflammig; also when it is a bare-bulb Kabelset; never when Spinne): ONE rose with >= 2 outlets/holders, or a double-head holder (PHDH).
- Pack of singles (Set): rose itself carries a PK (e.g. CRSF120BM3PK = 3 separate roses).
- Spider: title says Spinne/Spider/Oktopus (already live), OR multi-light AND spider hook part (SPUP/SPUW/SPWR/SPSD). On a single lamp the hook is an offset
  ("dezentral") single pendant, not a spider.
- Hemp: hemp holder (PHHR, PHDH, ...HET..., ...HER..) or hemp shade (LS...HE) - inventory text says "Hemp".
- Kabelset: has a holder (PH/LH/PS) but no shade/cage/full-set (LS, WC, BL, PL; holders with built-in cage/cup PHNW/PHCGF/PHHCF count as shaded). Chains (CNT) are not shades.
- Pulley: NOT decodable from SKU (SPUP/SPUW/SPWR share one inventory title) -> title keywords kept.
Usage: python -I classify_pendants_sku.py <scratchpad_dir> <out_md>
"""
import json, re, sys, collections

d, out = sys.argv[1], sys.argv[2]
enc = dict(x.split("=", 1) for x in open(f"{d}/enc_map.txt").read().split())
HEMP = set("LSF1HT300HE LSF1HT400HE LSF1HU400HE LSH3325HE LSHB310HE LSHI410HE LSHJ380HE LSHM300HE LSHM400HE "
           "PHDH1HETHE PHHR1BMTBM PHHR1BRTBR PHHR1BRTRE PHHR1DSTHE PHHR1HETHE PHHR1ORTOR PHHR1YETYE PHHR2HETHE "
           "PHHR3DSTHE PHHRE1HETHE PHHRE2HETHE PHHRE2HETX1HE PHHRE2HETX2HE PHMH1HERCO PHMH1HERYB PHPV1HERBM "
           "PHSH1HETYB PHSW2HETBM PHUH0.5HETBM PHUH1HETBM PHUH2HETBM "
           "LSFS5001BBM LSFS5001BYB LSGL10522PF PLWPHEBM WCDRBM WCFRBM WCFRHE WCHEBM WCRN3CBM WCRNBM WCSQBW WCWODV1BM".split())
SPIDER_T = re.compile(r"spinne|spider|oktopus|octopus|deckenspinne", re.I)
SPIDER_X = re.compile(r"spinnenmotiv", re.I)
PULLEY_T = re.compile(r"flaschenzug|seilzug|riemenscheibe|pulley|gegengewicht", re.I)
PK = {str(i): i for i in range(2, 10)} | {"A": 10}

def parts(sku):
    sku = enc.get(sku, sku)
    for c in sku.split("+"):
        c = c.strip(); m = re.match(r"^(.*?)([2-9A])PK$", c)
        yield (m.group(1), PK[m.group(2)]) if m else (c, 1)

def variant(sku):
    f = set(); ps = list(parts(sku))
    roses = [(c, q) for c, q in ps if c.startswith("CR")]
    holders = [(c, q) for c, q in ps if re.match(r"^(PH|LH|PS)", c)]
    shade = any(re.match(r"^(LS|WC|BL|PL|PHNW|PHCGF|PHHCF)", c) for c, _ in ps)
    hq = sum(q for _, q in holders)
    out_n = 0
    for c, q in roses:
        m = re.match(r"^CR(SF120|SF200|FF200|FF500)(\d)", c)
        out_n = max(out_n, int(m.group(2)) if m else (max([q2 for c2, q2 in ps if not c2.startswith(("CR", "LD", "IC", "SCRN"))] or [1]) if c.startswith("CRFF500") else 1))
        if q > 1: f.add("pack")
    if any(c.startswith("PHDH") or re.match(r"^PHHR\d+DST", c) for c, _ in holders) or any(c.startswith("PLAD") for c, _ in ps): out_n = max(out_n, 2)
    if not roses and hq > 1: f.add("pack")
    multi = out_n >= 2 and "pack" not in f
    f.add("multi" if multi else "single")
    if multi and any(c.startswith("SP") for c, _ in ps): f.add("spider")
    if any(c in HEMP for c, _ in ps): f.add("hemp")
    if holders and not shade: f.add("kabelset")
    return f

rows = []
for fn in ["pendelleuchten-1.json", "pendelleuchten-2.json", "deckenleuchten-und-spinnenlampen-1.json"]:
    for p in json.load(open(f"{d}/{fn}", encoding="utf-8"))["products"]:
        if any(r[0] == p["id"] for r in rows): continue
        f = set()
        for v in p["variants"]: f |= variant(v["sku"])
        typ = "Pendel" if p["product_type"] == "Pendelleuchten" else "Decke"
        tags = set()
        if "spider" in f or (SPIDER_T.search(p["title"]) and not SPIDER_X.search(p["title"])): tags.add("pendel-spinne")
        if "hemp" in f: tags.add("pendel-hanfseil")
        if PULLEY_T.search(p["title"]): tags.add("pendel-flaschenzug")
        if typ == "Pendel":
            if "kabelset" in f: tags.add("pendel-kabelset")
            if "multi" in f and "pendel-spinne" not in tags: tags.add("pendel-mehrflammig")
            if "single" in f and "kabelset" not in f: tags.add("pendel-einzel")
        av = any(v.get("available") for v in p["variants"])
        rows.append((p["id"], typ, p["title"], av, tags, "pack" in f, p["variants"][0]["sku"]))

G = [("pendel-spinne", "Spinnenlampen"), ("pendel-hanfseil", "Hanfseil-Pendelleuchten"),
     ("pendel-flaschenzug", "Flaschenzug-Pendelleuchten"), ("pendel-mehrflammig", "Mehrflammige Pendelleuchten"),
     ("pendel-einzel", "Einzel-Pendelleuchten"), ("pendel-kabelset", "Pendel-Kabelsets")]
json.dump({str(r[0]): sorted(r[4]) for r in rows}, open(f"{d}/pendant_sku_tags.json", "w"))
with open(out, "w", encoding="utf-8") as o:
    o.write(f"<!-- generated by classify_pendants_sku.py: {len(rows)} products -->\n\n### Summary (SKU-based)\n\n"
            "| Sub-category | Tag | Products | In stock (will show) |\n|---|---|---|---|\n")
    for t, n in G:
        rs = [r for r in rows if t in r[4]]
        o.write(f"| {n} | `{t}` | {len(rs)} | {sum(r[3] for r in rs)} |\n")
    for t, n in G:
        rs = sorted([r for r in rows if t in r[4]], key=lambda r: (r[1], r[2]))
        o.write(f"\n### {n} (`{t}`): {len(rs)} products\n\n| # | Type | Product ID | Title | SKU (1st variant) | In stock | Set/Pack |\n|---|---|---|---|---|---|---|\n")
        for i, r in enumerate(rs, 1):
            o.write(f"| {i} | {r[1]} | {r[0]} | {r[2].replace('|', '/')} | `{r[6][:40]}` | {'yes' if r[3] else 'no'} | {'Set' if r[5] else ''} |\n")
for t, n in G:
    rs = [r for r in rows if t in r[4]]
    print(f"{n:30s} {len(rs):4d} in stock {sum(r[3] for r in rs)}")
print("pendants without group:", sum(1 for r in rows if r[1] == "Pendel" and not r[4] - {"pendel-hanfseil", "pendel-flaschenzug"}))

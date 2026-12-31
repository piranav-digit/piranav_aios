"""SKU-based classification of Homingmbh power supplies (read-only).

SKU meaning confirmed against LEDSone inventory.products (title/description), 2026-12-31.
Pack suffix <char>PK is stripped first (KB rule business/rules/sku-format-rules.md, Rule 1).

Usage: python -I classify_trafo_sku.py <feed.json> <out_md>
"""
import json, re, sys, collections

# product id -> variant SKUs (Admin GraphQL, 2026-12-31)
SKUS = {
 11293233185105: "5IP2028 5IP2050 5IP20100 5IP20150 5IP20200 5IP20300 12IP2024 12IP2030 12IP2040 12IP2060 12IP20100 12IP20120 12IP20150 12IP20180 12IP20200 12IP20240 12IP20300 12IP20360 12IP20400 12IP20480 12IP20600 12IP20720 24IP2048 24IP2072 24IP20120 24IP20180 24IP20200 24IP20240 24IP20360 24IP20400",
 11293315432785: "5IP2028 5IP2050 5IP20100 5IP20150 5IP20200 5IP20300 5IP2010 5IP2025 5IP2030 5IP2020",
 11293596713297: "12IP2024 12IP2030 12IP2040 12IP2060 12IP2080 12IP20100 12IP20120 12IP20150 12IP20180 12IP20200 12IP20240 12IP20300 12IP20360 12IP20400 12IP20480 12IP20600 12IP20720",
 11293674176849: "24IP2048 24IP2072 24IP20120 24IP20180 24IP20200 24IP20240 24IP20360 24IP20400 24IP2024 24IP20300",
 11319778050385: "12ASIP20150", 11319778148689: "12ASIP20200", 11319778279761: "12ASIP20300",
 11319779459409: "12BO100", 11319779524945: "12DE2P2A 12DE2P2A5PK 12DE2P5A 12DE2P10A 12DE2P10A2PK",
 11319779656017: "12IP2015", 11319779721553: "12IP2072 12IP20200 12IP20240 12IP20480 12IP6720 12IP6736 12IP6750",
 11319779787089: "12IP2080", 11319779852625: "12IP20250", 11319779950929: "12IP2036",
 11319780213073: "12IP67100 12IP67200 12IP67300", 11319780278609: "24IP6710",
 11319780311377: "12MIP2015 12MIP2080 12MIP20100 12MIP20150 12MIP20180 12MIP20200 12MIP20240 12MIP20250 12MIP20360",
 11319780344145: "12SAN15", 11319780376913: "12SAN35", 11319780475217: "12SAN60", 11319781589329: "12SAN7",
 11319781687633: "24IP2024", 11319781818705: "24IP20300", 11319781884241: "24IP20480",
 11319781982545: "24IP6745", 11319782015313: "24IP6760", 11319782080849: "5IP20300",
 11319782113617: "CCBC12", 11319782146385: "CCBC18", 11319782179153: "CCBC24", 11319782211921: "CCBC3",
 11319782277457: "CCBC36", 11319782342993: "CCBC5", 11319784407377: "CCBC9",
 11319785914705: "CCBKNWE40 CCBKNWE48", 11319787258193: "CCBKNWE5", 11319787749713: "CCGNNSWE24",
 11319788077393: "CCGNNSWE48", 11319788405073: "CCGNNWE24", 11319788732753: "CCGNNWE36",
 11319789420881: "CCGNNWE48", 11319790043473: "CCORNWH24", 11319790436689: "CCRDNWE50",
 15637456060753: "12ASIP20100", 15637456650577: "12ASIP2060", 15637456781649: "12BO18", 15637457600849: "12BO28",
 15637457994065: "12BO48 12BO72", 15637458092369: "12BO482PK", 15637458649425: "12IP20100",
 15637459108177: "12IP2012", 15637459304785: "12IP20120", 15637459468625: "12IP20150",
 15637459534161: "12IP67150", 15637460255057: "12IP67250", 15637460549969: "12IP20300",
 15637460681041: "12IP2040", 15637460746577: "12IP20500", 15637460910417: "12IP2060",
 15637461303633: "12IP20600", 15637461729617: "12IP67120OL2", 15637462221137: "12SIP67100",
 15637462778193: "12SIP67150", 15637463368017: "12SIP67200", 15637463794001: "24IP20120",
 15637464351057: "24IP20180", 15637466022225: "24IP20200", 15637466448209: "24IP20240",
 15637467431249: "24IP20360", 15637468447057: "24IP20400", 15637469299025: "24IP2048",
 15637469331793: "24IP2072", 15637469397329: "24IP67100", 15637469430097: "24IP67120",
 15637469462865: "24IP6750", 15637469495633: "24IP6720", 15637469954385: "24IP67200",
 15637470314833: "24IP6724", 15637470413137: "24IP6730", 15637470445905: "24IP6736",
 15637470478673: "24IP6780", 15637470511441: "5IP2010", 15637470544209: "5IP20100",
 15637471297873: "5IP20200", 15637471723857: "5IP2030", 15637471953233: "5IP2050",
 15637472051537: "5IP20150", 15637472641361: "5IP2020", 15637473001809: "5IP2025",
 15637473296721: "5IP2028", 15637473362257: "CCBC7 CCBC73PK", 15637473427793: "CODCCR CODCCR5PK CODCCRAPK",
}

def base(s):
    return re.sub(r"[0-9A-Z]PK$", "", s)

def sku_tags(s):
    """Tags for one base SKU, plus a reason string."""
    s = base(s)
    if s.startswith("CODC"):
        return set(), "connector"
    if s.startswith("CC"):
        t = {"treiber-konstantstrom"}
        if s.startswith(("CCBK", "CCGN")): t.add("trafo-case-black-white")
        return t, "constant current"
    m = re.match(r"^(5|12|24)(SAN|DE2P|AS|BO|S|M)?(IP(20|67))?", s)
    if not m:
        return set(), "unknown"
    v, kind, ip = m.group(1), m.group(2) or "", m.group(4) or "20"  # BO/SAN/DE2P are indoor = IP20
    t = {"cat-transformatoren"}
    if ip == "67":
        t |= {"trafo-ip67"} | ({f"trafo-ip67-{v}v"} if v in ("12", "24") else set())
    else:
        t |= {"trafo-normal", f"trafo-normal-{v}v"}
    if kind in ("AS", "S"): t.add("trafo-slim")
    if kind == "M": t.add("trafo-mini")
    if kind == "BO": t.add("trafo-case-blue-orange")
    return t, kind or "standard"

NAMES = [
 ("cat-transformatoren", "Transformatoren"), ("trafo-normal", "Normale Transformatoren"),
 ("trafo-normal-5v", "5V Transformatoren"), ("trafo-normal-12v", "12V Transformatoren"),
 ("trafo-normal-24v", "24V Transformatoren"), ("trafo-ip67", "IP67-wasserdichte Transformatoren"),
 ("trafo-ip67-12v", "IP67 12V Transformatoren"), ("trafo-ip67-24v", "IP67 24V Transformatoren"),
 ("trafo-slim", "Slim-Transformatoren"), ("trafo-mini", "Mini-Transformatoren"),
 ("trafo-case-blue-orange", "Transformatoren mit blau-orangenem Gehäuse"),
 ("trafo-case-blue-white", "Transformatoren mit blau-weißem Gehäuse"),
 ("trafo-case-black-white", "Transformatoren mit schwarz-weißem Gehäuse"),
 ("treiber-konstantstrom", "Konstantstrom LED-Treiber (NEU)"),
]

feed, out = sys.argv[1], sys.argv[2]
ps = {p["id"]: p for p in json.load(open(feed, encoding="utf-8"))["products"]}
assert set(ps) == set(SKUS), (set(ps) ^ set(SKUS))

rows = []
for pid, skus in SKUS.items():
    p = ps[pid]
    tags = set()
    for s in skus.split():
        tags |= sku_tags(s)[0]
    av = any(v.get("available") for v in p["variants"])
    rows.append((pid, p["title"], skus, av, tags))

with open(out, "w", encoding="utf-8") as f:
    f.write(f"<!-- generated by classify_trafo_sku.py: {len(rows)} products -->\n\n")
    f.write("### Summary per collection (SKU-based)\n\n| Collection | Tag | Products | In stock (will show) |\n|---|---|---|---|\n")
    for tg, nm in NAMES:
        rs = [r for r in rows if tg in r[4]]
        f.write(f"| {nm} | `{tg}` | {len(rs)} | {sum(1 for r in rs if r[3])} |\n")
    f.write(f"| No tag (connector) | — | {sum(1 for r in rows if not r[4])} | — |\n")
    f.write("\n### Per product\n\n| # | Product ID | Title | SKU(s) | In stock | Tags |\n|---|---|---|---|---|---|\n")
    key = lambda r: ("treiber-konstantstrom" in r[4], not r[4], r[2].split()[0])
    for i, r in enumerate(sorted(rows, key=key), 1):
        sk = r[2].split()
        sk_s = " ".join(sk[:4]) + (f" … (+{len(sk)-4})" if len(sk) > 4 else "")
        f.write(f"| {i} | {r[0]} | {r[1].replace('|', '/')} | `{sk_s}` | {'yes' if r[3] else 'no'} | "
                f"{', '.join('`'+t+'`' for t in sorted(r[4])) or '—'} |\n")
for tg, nm in NAMES:
    rs = [r for r in rows if tg in r[4]]
    print(f"{nm:45s} {len(rs):3d} in stock {sum(1 for r in rs if r[3])}")

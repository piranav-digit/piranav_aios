# Homingmbh 2026-12-31 — SKU-based tags for Wandleuchten + Lampenschirme sub-collections.
# usage: python -I classify_wall_shade.py <scratch_dir> <feed_dir>
import json, glob, sys, re, collections
d, fd = sys.argv[1], sys.argv[2]
enc = dict(x.split('=', 1) for x in open(d + '/enc_map.txt').read().split())
enc.update({'ENC10160': 'CRFF108BM+WSHR135BM+SCRN70BM+LSOL180BS+LDMST64E274',
            'ENC7473': 'CRSF100BM2PK+WSLS155YB2PK+SCRN70BM2PK+LSFT220BG2PK',
            'ENC9013': 'CRFF100BM+WSLS155YB+SCRN70BM+LSTF40BM+LDMST64E274'})
def parts(sku):
    s = enc.get(sku, sku or '')
    out = []
    for c in s.split('+'):
        out.append(re.sub(r'([0-9A])PK$', '', c) if re.search(r'\d[0-9A]PK$|[A-Z]{2}[0-9A]PK$', c) else c)
    return out
# fitting families (inventory titles)
SWAN = ('WSHR', 'WSNW', 'WSTR')            # "Swan Neck Mount"
CURVE = ('WSWH', 'WSCH')                    # "Curve Arm" / "Curvey wall scone"
ADJ = ('WSLS', 'WSST')                      # "Adjustable Light Holder Mount" / swivel fitting
GLASS = ('LSGLULSG', 'WCCYSP')              # "glass shade" / "Glass Lamp Cage"
FABRIC = ('LSFC', 'TPFC')                   # "fabric ceiling/table lamp"
RATTAN = ('WCRT',)                          # "rattan barrel Cage"
ACC = ('RPR', 'RPM', 'SCRN', 'HRE')         # reducer rings, shade ring, collar adaptor
T_ADJ = re.compile(r'verstellbar|schwenk|adjustable|beweglich|dreh', re.I)
T_HEMP = re.compile(r'hanf|hemp', re.I)
T_WOOD = re.compile(r'\bholz|wood', re.I)
T_OUT = re.compile(r'au(ß|ss)en|outdoor|ip44|ip54|ip65', re.I)
T_SWAN = re.compile(r'schwanenhals|swan', re.I)
rows = []
for h in ['wandleuchten', 'lampenschirme']:
    for f in sorted(glob.glob(fd + '/' + h + '-*.json')):
        for p in json.load(open(f, encoding='utf-8'))['products']:
            P = set(); 
            for v in p['variants']: P |= set(parts(v['sku']))
            pre = lambda t: any(x.startswith(t) for x in P)
            av = any(v['available'] for v in p['variants'])
            tags = set(); note = ''
            if h == 'wandleuchten':
                if pre(SWAN) or T_SWAN.search(p['title']): tags.add('wand-schwanenhals')
                if pre(CURVE) and 'wand-schwanenhals' not in tags: note = 'curve-arm (WSWH/WSCH)'
                if pre(ADJ) or T_ADJ.search(p['title']): tags.add('wand-verstellbar')
                if any(x.startswith('WC') and not x.startswith(GLASS) for x in P): tags.add('wand-kafig')
                if pre(GLASS) or re.search(r'\bglas', p['title'], re.I): tags.add('wand-glas')
                if T_HEMP.search(p['title']): tags.add('wand-hanfseil')
                if T_WOOD.search(p['title']): tags.add('wand-holz')
                if T_OUT.search(p['title']): tags.add('wand-aussen')
            else:
                shade = [x for x in P if not x.startswith(ACC)]
                if not shade: tags.add('shade-zubehoer')
                if pre(FABRIC) or pre(RATTAN) or re.search(r'stoff|leinen|rattan|fabric', p['title'], re.I): tags.add('shade-stoff')
                if pre(GLASS): tags.add('shade-glas')
                if any(x.startswith('WC') and not x.startswith(GLASS + RATTAN) for x in P): tags.add('shade-drahtkafig')
                if any(x.startswith('LS') and not x.startswith(FABRIC + GLASS) for x in P) and 'shade-stoff' not in tags: tags.add('shade-metall')
                if not tags: note = 'UNCLASSIFIED'
            rows.append(dict(id=p['id'], h=h, title=p['title'], av=av, parts=sorted(P), tags=sorted(tags), note=note))
json.dump({str(r['id']): r['tags'] for r in rows}, open(fd + '/wall_shade_tags.json', 'w'))
json.dump(rows, open(fd + '/wall_shade_rows.json', 'w', encoding='utf-8'), ensure_ascii=False)
c = collections.Counter(); ci = collections.Counter()
for r in rows:
    for t in r['tags']: c[t] += 1; ci[t] += r['av']
for t in sorted(c): print(f'{t:22} all {c[t]:3}  in-stock {ci[t]:3}')
print('untagged:', [(r['h'][0], r['title'][:50], r['parts'][:3]) for r in rows if not r['tags']])
print('notes:', [(r['title'][:50], r['note']) for r in rows if r['note']])

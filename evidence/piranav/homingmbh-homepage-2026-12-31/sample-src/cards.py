# Homepage product cards: photo edge to edge (no 20px frame) in tabs + Lampenschirme row
import sys
C = sys.argv[1] + '/assets/custom-inner-demo.css'
css = open(C, encoding='utf-8').read()
MARK = '/* === Homingmbh homepage: product cards edge-to-edge photo — 2026-12-31 === */'
if MARK in css:
    i = css.index(MARK); j = css.find('\n\n', i)
    css = css[:i].rstrip() + ('\n\n' + css[j:].lstrip() if j != -1 else '')
S = '.template-index :is([id$="__collection_tab_hm"],[id$="__c1fdb0ad-db54-433c-b92b-3c7ffe1b276b"])'
rules = [MARK,
 f'{S} .bls__product-item{{border-radius:20px;overflow:hidden}}',
 f'{S} .bls__product-img{{padding:0!important;border-radius:0!important}}',
 f'{S} .bls__product-img .bls__img-url,{S} .bls__product-img .bls__responsive-image{{border-radius:0!important}}']
css = css.rstrip() + '\n\n' + '\n'.join(rules) + '\n'
open(C, 'w', encoding='utf-8').write(css); print('css ok')

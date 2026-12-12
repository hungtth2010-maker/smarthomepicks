#!/usr/bin/env python3
"""Regenerate data/index.json from data/categories.json + data/<category>.json shards.
Adding products = append to a category shard + add images/<id>.svg + run this script.
No index.html edit needed; counts are computed here and rendered dynamically."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
meta = json.load(open(os.path.join(DATA, 'categories.json')))
STOP = set('the a an and or of to in for with on your you it is are be this that from by at as'.split())
search, total, direct = [], 0, 0
for cat in meta['categories']:
    path = os.path.join(DATA, cat['id'] + '.json')
    products = json.load(open(path))['products'] if os.path.exists(path) else []
    cat['count'] = len(products)
    for p in products:
        total += 1
        direct += 1 if p.get('url') else 0
        words = []
        for w in re.findall(r'[a-z0-9]+', (p['name']+' '+p.get('q','')+' '+p['id'].replace('-',' ')+' '+p.get('solve','')+' '+p.get('why','')).lower()):
            if w not in STOP and w not in words:
                words.append(w)
        e = {'id': p['id'], 'name': p['name'], 'cat': p['cat'], 'k': ' '.join(words),
             'img': p['img'], 'q': p['q']}
        if p.get('url'): e['url'] = p['url']
        if p.get('featured'): e['featured'] = True
        search.append(e)
index = {'categories': meta['categories'], 'collections': meta['collections'],
         'counts': {'total': total, 'direct': direct, 'search': total-direct},
         'search': search}
json.dump(index, open(os.path.join(DATA, 'index.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(total, 'products,', direct, 'direct,', total-direct, 'search')

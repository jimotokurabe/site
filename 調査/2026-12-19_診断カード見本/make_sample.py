#!/usr/bin/env python3
"""診断カード見本を作る（非公開）。data/*.json の文をそのまま埋め込む。"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
out = pathlib.Path(__file__).resolve().parent

def bus(pref, slug):
    return next(x for x in json.load(open(root/f'data/{pref}-bus.json'))['cities'] if x['slug']==slug)

# 年代・状況の条件（既存の「対象条件」の文から読み取った区分）。文そのものは変えない。
# min/max: 年代の下限・上限(歳)、henno: 'done'=返納済みが条件
RULES = {
 'シティバス高齢者割引': dict(min=75),
 '北部オンデマンドバス高齢者割引': dict(min=75),
 'シティバス正式返納者割引': dict(max=74, henno=True),
 '北部オンデマンドバス正式返納者割引': dict(max=74, henno=True),
 '交通共通利用助成券（75歳以上・2026年度）': dict(min=75),
 'こまくる高齢者無料乗車': dict(min=65),
}
cities = {}
for slug, pref in (('kasugai','aichi'),('komaki','aichi')):
    b = bus(pref, slug)
    rows = []
    for p in b['programs']:
        src = p['sources'][0]
        rows.append(dict(name=p['name'], cond=p['eligibility'], body=p['benefit'],
            src=src['label'], url=src['url'], checked=p.get('checked') or src['checked'],
            confirm=(p.get('current')=='needs_confirmation'), **RULES[p['name']]))
    cities[slug] = dict(name=b['name'], rows=rows, extra=[])
# 小牧市のタクシー助成：対象は要介護1以上で、入力3つでは判定できないため別枠に出す
t = json.load(open(root/'data/aichi-taxi.json'))['cities']['komaki']
cities['komaki']['extra'].append(dict(name=t['name'], cond=t['age'], body=t['what'], src=t['src'], url=t['url'], checked=t['checked']))
cities['komaki']['name']='小牧市'
html = (out/'template.html.txt').read_text()
html = html.replace('/*DATA*/', json.dumps(cities, ensure_ascii=False))
(out/'index.html.txt').write_text(html)
print({k:(len(v['rows']),len(v['extra'])) for k,v in cities.items()})

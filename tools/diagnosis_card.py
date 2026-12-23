"""春日井市・小牧市の診断データ（公開テスト）。ページの組み立ては diagnosis_multi.py。

制度名・条件・内容・出典・確認日は、data/aichi-bus.json と data/aichi-taxi.json の記載をそのまま使う。
金額を取り出したり計算したりしない。年代・状況の区分（RULES）は、各制度の「対象条件」の文から読み取ったもの。
"""
import json
from pathlib import Path

PREF = 'aichi'
CITIES = (('kasugai', '春日井市'), ('komaki', '小牧市'))

# 対象条件の文から読み取った区分。min/max は年代の下限・上限（歳）、henno は返納済みであることが条件。
RULES = {
    'シティバス高齢者割引': dict(min=75),
    '北部オンデマンドバス高齢者割引': dict(min=75),
    'シティバス正式返納者割引': dict(max=74, henno=True),
    '北部オンデマンドバス正式返納者割引': dict(max=74, henno=True),
    '交通共通利用助成券（75歳以上・2026年度）': dict(min=75),
    'こまくる高齢者無料乗車': dict(min=65),
}


def build_data(root):
    root = Path(root)
    bus = {c['slug']: c for c in json.loads((root / f'data/{PREF}-bus.json').read_text(encoding='utf-8'))['cities']}
    taxi = json.loads((root / f'data/{PREF}-taxi.json').read_text(encoding='utf-8'))['cities']
    data = {}
    for slug, name in CITIES:
        rows = []
        for p in bus[slug]['programs']:
            src = p['sources'][0]
            rows.append(dict(name=p['name'], cond=p['eligibility'], body=p['benefit'], src=src['label'], url=src['url'],
                             checked=p.get('checked') or src['checked'], confirm=p.get('current') == 'needs_confirmation',
                             **RULES[p['name']]))
        data[slug] = dict(name=name, page=f'{PREF}-menkyo-henno/{slug}.html', rows=rows, extra=[])
    t = taxi['komaki']
    # 対象は要介護1以上で、年代・状況の入力では判定できない制度。件数には入れず別枠に出す。
    data['komaki']['extra'].append(dict(name=t['name'], cond=t['age'], body=t['what'], src=t['src'], url=t['url'], checked=t['checked']))
    return data

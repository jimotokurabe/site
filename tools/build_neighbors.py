"""Compute which municipalities border each other, from public boundary data.

Input: 国土数値情報「行政区域データ」(N03, 2025-01-01 version, per prefecture
GeoJSON), downloaded by hand from
https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html
Output: data/municipality-neighbors.json, which the page build only reads.
The site never calls a map or geometry service when a page is opened.

This script is run by hand when the boundary data or the municipality list
changes. It needs `shapely` (pip install shapely); the normal build does not.

    python3 tools/build_neighbors.py --geojson-dir <folder of N03-*.geojson>

Two municipalities are neighbours when their land areas share a boundary of at
least MIN_KM. Corner-only contact and sea gaps do not count. A municipality
with no such neighbour (an island, for example) falls back to the nearest
municipalities in the same prefecture, and is marked mode "near".
"""
import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIN_KM = 0.5          # shorter shared boundaries are treated as touching only
KEEP = 6              # neighbours kept per municipality (the page shows 3)
EPS = 3e-5            # about 3 m, absorbs rounding where two polygons meet
NEAR_COUNT = 3
# Same place, different character form in the boundary data and on the site.
NAME_ALIASES = {'檮原町': '梼原町'}
SOURCE = {
    'name': '国土数値情報（行政区域データ）2025年（令和7年）1月1日時点',
    'publisher': '国土交通省',
    'url': 'https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html',
    'license': 'CC BY 4.0（国土交通省 国土数値情報ダウンロードサイトの利用規約・公共データ利用規約に基づく）',
    'terms_url': 'https://nlftp.mlit.go.jp/ksj/other/agreement.html',
    'original': '国土地理院「数値地図（国土基本情報）」 測量法に基づく国土地理院長承認（複製）R 6JHf 503',
    'processing': '市区町村ごとに区域を結合し、陸地で境界を共有する組み合わせと境界の長さを計算した。政令指定都市は区をまとめて1市として扱う。',
}


def load_cities():
    cities = {}
    for path in sorted((ROOT / 'data').glob('*-menkyo-henno.json')):
        data = json.loads(path.read_text(encoding='utf-8'))
        pid = data['pref']['id']
        names = defaultdict(list)
        for city in data['cities']:
            names[city['n']].append(city['slug'])
        cities[pid] = {'name': data['pref']['name'], 'names': names}
    return cities


def main():
    import shapely
    from shapely.geometry import shape
    from shapely.ops import unary_union
    from shapely.strtree import STRtree

    ap = argparse.ArgumentParser()
    ap.add_argument('--geojson-dir', type=Path, required=True)
    ap.add_argument('--out', type=Path, default=ROOT / 'data/municipality-neighbors.json')
    args = ap.parse_args()

    prefs = load_cities()
    pref_by_name = {v['name']: k for k, v in prefs.items()}
    parts = defaultdict(list)
    for path in sorted(args.geojson_dir.glob('N03-*.geojson')):
        for feature in json.loads(path.read_text(encoding='utf-8'))['features']:
            p = feature['properties']
            if not p['N03_007'] or not p['N03_004']:
                continue                      # areas whose owner is undecided
            pid = pref_by_name[p['N03_001']]
            parts[(pid, p['N03_004'])].append(shape(feature['geometry']))

    keys, geoms, report = [], [], {'unmatched_boundary': [], 'ambiguous': []}
    for (pid, name), shapes in sorted(parts.items()):
        slugs = prefs[pid]['names'].get(NAME_ALIASES.get(name, name))
        if not slugs:
            report['unmatched_boundary'].append(f'{pid}:{name}')
            continue
        if len(slugs) > 1:
            report['ambiguous'].append(f'{pid}:{name}')
            continue
        geoms.append(unary_union(shapes))
        keys.append(f'{pid}:{slugs[0]}')
    wanted = {f'{pid}:{slug}' for pid, v in prefs.items() for slugs in v['names'].values() for slug in slugs}
    report['unmatched_site'] = sorted(wanted - set(keys))
    print(json.dumps({k: v for k, v in report.items()}, ensure_ascii=False), file=sys.stderr)

    def km_length(shared):
        # Length of the shared line(s) in km, scaling longitude by latitude.
        total = 0.0
        for part in shapely.get_parts(shared):
            if part.geom_type != 'LineString':
                continue
            xy = shapely.get_coordinates(part)
            for (x1, y1), (x2, y2) in zip(xy[:-1], xy[1:]):
                scale = math.cos(math.radians((y1 + y2) / 2))
                total += math.hypot((x2 - x1) * scale, y2 - y1) * 111.32
        return total

    tree = STRtree(geoms)
    pairs = defaultdict(dict)
    for i, g in enumerate(geoms):
        buf = g.buffer(EPS)
        for j in tree.query(buf):
            if j == i or j in pairs[i]:
                continue
            length = km_length(buf.intersection(geoms[j].boundary))
            if length >= MIN_KM:
                pairs[i][j] = pairs[j][i] = length
    cities = {}
    for i, key in enumerate(keys):
        pid = key.split(':')[0]
        ranked = sorted(pairs[i].items(), key=lambda item: -item[1])[:KEEP]
        if ranked:
            cities[key] = {'mode': 'adjacent', 'near': [[keys[j], round(length, 1)] for j, length in ranked]}
            continue
        # No land neighbour: nearest municipalities in the same prefecture.
        same = [j for j, other in enumerate(keys) if other.startswith(pid + ':') and j != i]
        same.sort(key=lambda j: geoms[i].distance(geoms[j]))
        cities[key] = {'mode': 'near', 'near': [[keys[j], None] for j in same[:NEAR_COUNT]]}
    missing = sorted(wanted - set(cities))
    result = {'source': SOURCE, 'min_shared_km': MIN_KM,
              'note': 'adjacent の km は共有する境界のおよその長さ。near は近い順で、距離は持たない。',
              'cities': dict(sorted(cities.items()))}
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    modes = defaultdict(int)
    for value in cities.values():
        modes[value['mode']] += 1
    print(json.dumps({'cities': len(cities), 'modes': modes, 'missing': missing}, ensure_ascii=False))


if __name__ == '__main__':
    main()

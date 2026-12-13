"""Neighbour data and the 「お隣の市町村とくらべる」 band on every municipality page."""
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'data/municipality-neighbors.json').read_text(encoding='utf-8'))
CITIES = DATA['cities']


def all_keys():
    keys = set()
    for path in (ROOT / 'data').glob('*-menkyo-henno.json'):
        d = json.loads(path.read_text(encoding='utf-8'))
        keys |= {d['pref']['id'] + ':' + c['slug'] for c in d['cities']}
    return keys


class NeighborData(unittest.TestCase):
    def test_every_municipality_has_entry_and_targets_exist(self):
        keys = all_keys()
        self.assertEqual(len(keys), 1741)
        self.assertEqual(set(CITIES), keys)
        for key, entry in CITIES.items():
            self.assertIn(entry['mode'], {'adjacent', 'near'})
            self.assertTrue(entry['near'], key)
            for other, _ in entry['near']:
                self.assertIn(other, keys)
                self.assertNotEqual(other, key)

    def test_adjacency_is_mutual_unless_truncated(self):
        for key, entry in CITIES.items():
            if entry['mode'] != 'adjacent':
                continue
            for other, km in entry['near']:
                back = CITIES[other]
                self.assertEqual(back['mode'], 'adjacent', (key, other))
                if len(back['near']) < 6:   # only the six longest borders are kept
                    self.assertIn(key, [k for k, _ in back['near']], (key, other))
                self.assertGreaterEqual(km, DATA['min_shared_km'])

    def test_near_mode_stays_in_prefecture_and_has_reason(self):
        near = [k for k, v in CITIES.items() if v['mode'] == 'near']
        self.assertTrue(near)
        for key in near:
            for other, _ in CITIES[key]['near']:
                self.assertEqual(other.split(':')[0], key.split(':')[0])

    def test_cross_prefecture_neighbours_are_kept(self):
        self.assertIn('tokyo:edogawa', [k for k, _ in CITIES['chiba:urayasu']['near']])

    def test_source_and_license_recorded(self):
        s = DATA['source']
        for field in ('name', 'publisher', 'url', 'license', 'terms_url', 'original', 'processing'):
            self.assertTrue(s[field])
        self.assertIn('CC BY 4.0', s['license'])


@unittest.skipUnless((ROOT / 'hyogo-menkyo-henno/akashi.html').exists(), 'pages not built')
class NeighborBand(unittest.TestCase):
    def test_band_on_every_page(self):
        for key, entry in CITIES.items():
            pid, slug = key.split(':')
            html = (ROOT / f'{pid}-menkyo-henno/{slug}.html').read_text(encoding='utf-8')
            self.assertEqual(html.count('id="neighbors"'), 1, key)
            band = html[html.index('id="neighbors"'):]
            band = band[:band.index('</section>\n') if '</section>\n' in band else None]
            links = set(re.findall(r'href="\.\./([a-z-]+-menkyo-henno/[a-z0-9-]+\.html)"', band))
            shown = [k for k, _ in entry['near']][:3]
            self.assertEqual(links, {f"{k.split(':')[0]}-menkyo-henno/{k.split(':')[1]}.html" for k in shown}, key)
            for link in links:
                self.assertTrue((ROOT / link).exists(), (key, link))
            self.assertIn('制度がないと断定するものではありません', html)
            self.assertIn('国土数値情報', html)
            self.assertNotIn('<!--jk-neighbor-band-->', html)

    def test_near_mode_page_says_why(self):
        html = (ROOT / 'okinawa-menkyo-henno/taketomi.html').read_text(encoding='utf-8')
        self.assertIn('近くの市町村とくらべる', html)
        self.assertIn('陸続きのとなりがない', html)

    def test_unresolved_taxi_is_shown_as_check(self):
        from bs4 import BeautifulSoup
        from neighbor_band import summarize
        result = summarize(BeautifulSoup("<main></main>", "html.parser"), {"taxi": {"k": "notfound", "needs_confirmation": True}})
        self.assertEqual(result["taxi"]["state"], "check")

    def test_difference_is_marked_with_text(self):
        html = (ROOT / 'hyogo-menkyo-henno/akashi.html').read_text(encoding='utf-8')
        self.assertIn('is-diff', html)
        self.assertIn('nb-diff-mark', html)


if __name__ == '__main__':
    unittest.main()

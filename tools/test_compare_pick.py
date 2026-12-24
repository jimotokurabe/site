import unittest
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


class ComparePickTests(unittest.TestCase):
    def test_all_prefecture_pages_have_pick(self):
        pages = sorted(ROOT.glob('*-menkyo-henno.html'))
        self.assertEqual(47, len(pages))
        for path in pages:
            page = BeautifulSoup(path.read_text(), 'html.parser')
            self.assertIsNotNone(page.select_one('[data-compare-pick]'), path.name)
            self.assertEqual(3, len(page.select('[data-compare-select]')), path.name)
            self.assertTrue(page.select_one('script[src^="assets/prefecture-compare-pick.js"]'), path.name)
            rows = {r['data-city'] for r in page.select('tr[data-comparison-row]')}
            options = {o['value'] for o in page.select('[data-compare-select]')[0].select('option[value]') if o['value']}
            self.assertEqual(rows, options, path.name)

    def test_no_ranking_words_and_all_cities_selectable(self):
        page = BeautifulSoup((ROOT / 'hokkaido-menkyo-henno.html').read_text(), 'html.parser')
        panel = page.select_one('[data-compare-pick]')
        self.assertIn('順位や点数はつけません', panel.get_text())
        rows = {r['data-city'] for r in page.select('tr[data-comparison-row]')}
        options = {o['value'] for o in panel.select('select')[0].select('option[value]') if o['value']}
        self.assertEqual(rows, options)


if __name__ == '__main__':
    unittest.main()

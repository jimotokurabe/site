import unittest
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


class ComparePickTests(unittest.TestCase):
    def test_hokkaido_has_pick_and_others_do_not_yet(self):
        hokkaido = BeautifulSoup((ROOT / 'hokkaido-menkyo-henno.html').read_text(), 'html.parser')
        self.assertIsNotNone(hokkaido.select_one('[data-compare-pick]'))
        self.assertEqual(3, len(hokkaido.select('[data-compare-select]')))
        self.assertTrue(hokkaido.select_one('script[src^="assets/prefecture-compare-pick.js"]'))
        for other in ('aichi', 'hyogo', 'osaka'):
            page = BeautifulSoup((ROOT / f'{other}-menkyo-henno.html').read_text(), 'html.parser')
            self.assertIsNone(page.select_one('[data-compare-pick]'), other)

    def test_no_ranking_words_and_all_cities_selectable(self):
        page = BeautifulSoup((ROOT / 'hokkaido-menkyo-henno.html').read_text(), 'html.parser')
        panel = page.select_one('[data-compare-pick]')
        self.assertIn('順位や点数はつけません', panel.get_text())
        rows = {r['data-city'] for r in page.select('tr[data-comparison-row]')}
        options = {o['value'] for o in panel.select('select')[0].select('option[value]') if o['value']}
        self.assertEqual(rows, options)


if __name__ == '__main__':
    unittest.main()

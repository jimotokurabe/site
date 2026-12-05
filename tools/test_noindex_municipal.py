"""検索対象から外す市町村ページ（data/noindex-municipal-pages.json）の確認。"""
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
from build import SITE, add_noindex_follow, noindex_pages

ROOT = Path(__file__).resolve().parents[1]
SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


class NoindexMunicipalPagesTests(unittest.TestCase):
    def test_list_is_unique_and_pages_exist(self):
        data = json.loads((ROOT / "data/noindex-municipal-pages.json").read_text(encoding="utf-8"))
        pages = [e["page"] for e in data["entries"]]
        self.assertEqual(len(pages), len(set(pages)))
        self.assertEqual(noindex_pages(), set(pages))
        for entry in data["entries"]:
            self.assertTrue(entry["reason"])
            self.assertTrue(entry["checked_sources"])
            self.assertTrue((ROOT / entry["page"]).is_file(), entry["page"])

    def test_built_pages_have_noindex_follow_and_are_out_of_sitemap(self):
        for page in sorted(noindex_pages()):
            soup = BeautifulSoup((ROOT / page).read_text(encoding="utf-8"), "html.parser")
            robots = soup.select('meta[name="robots"]')
            self.assertEqual([r.get("content") for r in robots], ["noindex, follow"], page)
            canonical = soup.select_one('link[rel="canonical"]')
            self.assertEqual(canonical.get("href"), SITE + page, page)
        tree = ET.parse(ROOT / "sitemap.xml")
        locs = {el.text for el in tree.getroot().iter(SITEMAP_NS + "loc")}
        for page in noindex_pages():
            self.assertNotIn(SITE + page, locs)

    def test_add_noindex_is_idempotent_and_refuses_duplicates(self):
        html = ('<!doctype html><html><head><title>t</title>'
                '<link rel="canonical" href="https://example.test/a.html"></head><body></body></html>')
        once = add_noindex_follow(html)
        self.assertEqual(once.count('name="robots"'), 1)
        self.assertEqual(add_noindex_follow(once), once)
        with self.assertRaises(ValueError):
            add_noindex_follow(once.replace('noindex, follow', 'index, follow'))


if __name__ == "__main__":
    unittest.main()

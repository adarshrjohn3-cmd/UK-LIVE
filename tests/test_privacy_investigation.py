"""Protect an original source-cited UK Live Brief investigation from news refreshes."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts import feature_data_privacy_calls as privacy

class PrivacyInvestigationTests(unittest.TestCase):
    def test_report_contains_verified_figures_attribution_and_source_notes(self):
        page=privacy.story()
        for s in ("194,379","£105,000","4,734","2026","Bluon Energy",
                  "Investigated and written by Adarsh Reni John",
                  "source", "not", "ICO"):
            self.assertIn(s,page)
        for source in ("bluon","penalty","complaints","july",
                       "brokers","leads","pecr","rights","complain"):
            self.assertIn(privacy.SOURCES[source][0],page)
        self.assertIn('"@type":"Person"',page)
        self.assertIn("creativecommons.org/licenses/by-sa/4.0",page)

    def test_publish_creates_story_and_promotes_on_site(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"data").mkdir(parents=True)
            (root/"stories").mkdir()
            (root/"categories").mkdir()
            (root/"data/news.json").write_text('{"items":[]}',encoding="utf-8")
            (root/"index.html").write_text(
               '<section class="container ilr-feature"><h2>Other report</h2></section>',
               encoding="utf-8")
            for cat in ("uk-news","rule-changes"):
                (root/"categories"/(cat+".html")).write_text(
                   '<section class="container category-results"></section>',
                   encoding="utf-8")
            (root/"sitemap.xml").write_text('<urlset></urlset>',encoding="utf-8")
            privacy.publish(root)
            story=(root/privacy.PATH).read_text(encoding="utf-8")
            home=(root/"index.html").read_text(encoding="utf-8")
            feed=json.loads((root/"data/news.json").read_text(encoding="utf-8"))
            self.assertIn("Adarsh Reni John",story)
            self.assertIn("privacy-feature",home)
            self.assertIn(privacy.PATH,home)
            self.assertIn("privacy-feature",(root/"categories/uk-news.html").read_text(encoding="utf-8"))
            self.assertIn("privacy-feature",(root/"categories/rule-changes.html").read_text(encoding="utf-8"))
            self.assertEqual(feed["items"][0]["byline"],privacy.AUTHOR)
            self.assertIn(privacy.URL,(root/"sitemap.xml").read_text(encoding="utf-8"))

if __name__=="__main__":
    unittest.main()

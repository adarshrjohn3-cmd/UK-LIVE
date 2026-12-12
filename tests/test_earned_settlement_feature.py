"""Regression checks: 27 January ILR feature must stay dated, accurate and visible."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts import feature_earned_settlement as feature


class EarnedSettlementFeatureTests(unittest.TestCase):
    def test_ilr_article_separates_future_rule_change_and_worker_reaction(self):
        photo=feature.selected_photo({"items":[]})
        article=feature.make_article(photo)
        for required in (
            "27 January 2027", "10 December 2026",
            "standard qualifying residence period", "five to ten years",
            "28-day application window", "204,667", "202,241",
            "Home Affairs Committee", "Work Rights Centre",
            "Care", "consultation", "five-year",
        ):
            self.assertIn(required, article)
        self.assertIn(feature.STATEMENT,article)
        self.assertIn(feature.RESPONSE,article)
        self.assertIn(feature.COMMONS,article)
        self.assertIn("not already in force",article)
        self.assertIn('class="article-figure"',article)
        self.assertIn("British_biometric_passport.jpg",article)
        self.assertNotIn("../assets/editorial/",article)
        self.assertIn('"NewsArticle"',article)

    def test_promoted_report_on_home_and_immigration_page(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/"data").mkdir()
            (root/"categories").mkdir()
            (root/"stories").mkdir()
            (root/"data/news.json").write_text('{"items":[]}',encoding="utf-8")
            (root/"index.html").write_text(
                '<section class="container coverage" id="latest">',encoding="utf-8")
            for category in ("immigration","rule-changes"):
                (root/"categories"/(category+".html")).write_text(
                    '<section class="container category-results">',encoding="utf-8")
            (root/"sitemap.xml").write_text('<urlset></urlset>',encoding="utf-8")
            feature.publish(site=root)
            home=(root/"index.html").read_text(encoding="utf-8")
            immigration=(root/"categories/immigration.html").read_text(encoding="utf-8")
            report=(root/feature.PATH).read_text(encoding="utf-8")
            feed=json.loads((root/"data/news.json").read_text(encoding="utf-8"))
            self.assertIn('class="container ilr-feature"',home)
            self.assertIn(feature.PATH,home)
            self.assertIn("../"+feature.PATH,immigration)
            self.assertIn("STATEMENT",report.upper())
            self.assertIn("2026-12-12",report)
            self.assertEqual(feed["items"][0]["article_path"],feature.PATH)
            self.assertTrue(feed["items"][0]["editorial_ready"])
            self.assertIn(feature.URL,(root/"sitemap.xml").read_text(encoding="utf-8"))
            self.assertIn("commons.wikimedia.org",feed["items"][0]["image_source"])

    def test_story_has_several_independent_named_sources(self):
        body=feature.article_body(feature.selected_photo({"items":[]}))
        for url in (feature.STATEMENT,feature.RESPONSE,feature.CONSULTATION,
                    feature.COMMITTEE,feature.COMMONS,feature.WORKERS):
            self.assertIn(url,body)
        # Never claim the same 10-year rule applies to all immigration routes.
        self.assertIn("not a blanket five-year guarantee",body)
        self.assertIn("not a representative survey",body)


if __name__=="__main__":
    unittest.main()

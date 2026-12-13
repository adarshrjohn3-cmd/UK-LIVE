"""Regressions for the independently attributed nuisance-call investigation."""
import json
import tempfile
import unittest
from pathlib import Path
from scripts import feature_data_privacy_calls as story

class DataPrivacyPublicationTests(unittest.TestCase):
    def test_publication_has_real_credit_and_regulatory_sources(self):
        html=story.story()
        self.assertIn("Investigated and written by Adarsh Reni John",html)
        self.assertIn("194,379",html)
        self.assertIn("£105,000",html)
        self.assertIn("4,734",html)
        self.assertIn("194,379",html)
        self.assertIn("The ICO",html)
        self.assertIn("This investigation found no verified evidence",html)
        self.assertIn("Wikimedia Commons",html)
        self.assertIn("CC BY-SA 4.0",html)
        self.assertIn('type="application/ld+json"',html)
        self.assertIn('"Adarsh Reni John"',html)
        self.assertIn(story.SOURCES["bluon"][0],html)
        self.assertNotIn("AI-generated editorial illustration",html)

    def test_promote_home_categories_feed_and_sitemap(self):
        with tempfile.TemporaryDirectory() as d:
            site=Path(d)
            (site/"data").mkdir()
            (site/"categories").mkdir()
            (site/"stories").mkdir()
            (site/"data/news.json").write_text('{"items":[]}',encoding="utf8")
            (site/"index.html").write_text('<main><section class="container ilr-feature"</main>',encoding="utf8")
            for cat in ("uk-news","rule-changes"):
                (site/"categories"/(cat+".html")).write_text(
                    '<section class="container category-results"',encoding="utf8")
            (site/"sitemap.xml").write_text("<urlset></urlset>",encoding="utf8")
            story.publish(site)
            body=(site/story.PATH).read_text(encoding="utf8")
            home=(site/"index.html").read_text(encoding="utf8")
            self.assertIn('class="container ilr-feature privacy-feature"',home)
            self.assertIn("Adarsh Reni John",body)
            self.assertIn(story.PATH,home)
            for cat in ("uk-news","rule-changes"):
                self.assertIn("../"+story.PATH,(site/"categories"/(cat+".html")).read_text(encoding="utf8"))
            feed=json.loads((site/"data/news.json").read_text(encoding="utf8"))
            self.assertEqual(feed["items"][0]["byline"],"Adarsh Reni John")
            self.assertEqual(feed["items"][0]["article_path"],story.PATH)
            self.assertIn(story.URL,(site/"sitemap.xml").read_text(encoding="utf8"))

if __name__=="__main__":
    unittest.main()

"""World clocks and transparent original editorial illustrations."""
from pathlib import Path
import unittest
from scripts import build_articles as news

ROOT=Path(__file__).resolve().parents[1]


class WorldClockAiImagesTests(unittest.TestCase):
    def test_four_time_zones_refresh_each_second(self):
        js=(ROOT/"site/assets/uk-clock.js").read_text(encoding="utf-8")
        for zone in ("Europe/London","Asia/Dubai","Asia/Kolkata","America/New_York"):
            self.assertIn(zone,js)
        self.assertIn("setInterval(update, 1000)",js)
        self.assertIn("updateWorld(now)",js)
        self.assertIn("world-clock-strip",js)

    def test_six_artworks_are_original_svg(self):
        for kind in ("uk-news","immigration","business","rule-changes","traffic","entertainment"):
            path=ROOT/"site/assets/editorial"/(kind+".svg")
            self.assertTrue(path.exists(),str(path))
            art=path.read_text(encoding="utf-8")
            self.assertIn("<svg",art)
            self.assertIn("AI-created conceptual illustration",art)
            self.assertNotIn("http://upload.wikimedia.org",art)

    def test_topic_related_image_and_prominent_ai_label(self):
        cases=(
            ("UK News","Railway station upgrade","traffic"),
            ("UK News","Fraud trial court verdict","rule-changes"),
            ("UK News","Visa settlement update","immigration"),
            ("Business","Startup investment update","business"),
            ("Entertainment","Film premiere","entertainment"),
        )
        for category,title,expected in cases:
            with self.subTest(category=category,title=title):
                item={"category":category,"title":title,"source":"GOV.UK",
                      "url":"https://www.gov.uk/government/news/sample",
                      "published_at":"2026-12-12T06:00:00Z"}
                self.assertEqual(news.editorial_illustration(item),expected)
                html=news.article(item)
                self.assertIn("../assets/editorial/"+expected+".svg",html)
                self.assertIn("AI-generated editorial illustration",html)
                self.assertIn("not a photograph",html.lower())

    def test_category_thumbnails_are_illustrated_and_labelled(self):
        item={"category":"Business","title":"Business development grants",
              "url":"https://www.gov.uk/government/news/business-grants",
              "source":"GOV.UK","published_at":"2026-12-12T06:00:00Z",
              "abstract":"Government announces details of funding support to participating business organisations after consultation.",
              "official_extracts":["The government has explained how the updated programme will be delivered to qualified applicants across the country."]}
        self.assertTrue(news.editorial_ready(item))
        html=news.category_page("Business",[item])
        self.assertIn("../assets/editorial/business.svg",html)
        self.assertIn("AI-generated editorial illustration",html)


if __name__=="__main__":
    unittest.main()

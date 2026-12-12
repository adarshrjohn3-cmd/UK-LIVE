"""World clocks and transparent original editorial illustrations."""
from pathlib import Path
import unittest
from scripts import build_articles as news

ROOT=Path(__file__).resolve().parents[1]


class WorldClockAiImagesTests(unittest.TestCase):
    def test_headline_photo_search_is_related_to_actual_news(self):
        from scripts import photo_enrich
        cases=[
            ("Platform for change: Great Western Railway moves into public ownership",
             "GWR class 800 train station"),
            ("Nearly £400 million paid to future-proof farms, nature and food security",
             "British farmland agriculture"),
            ("Fraudster jailed for more than ten years in pub fraud",
             "Royal Courts of Justice London"),
            ("National rollout of Youth Hubs to help young people into work",
             "Jobcentre Plus building"),
            ("Britain's quantum pioneers receive major science support",
             "UK science research laboratory"),
            ("UK commits humanitarian aid for Palestinian refugees in Gaza",
             "Gaza humanitarian aid trucks"),
            ("New immigration visa and settlement rules",
             "British biometric passport"),
            ("UK suspends Eritrean visit visas in first-of-its-kind action",
             "British biometric passport"),
        ]
        for headline,wanted in cases:
            with self.subTest(headline=headline):
                self.assertEqual(photo_enrich.query_for(
                    {"title":headline,"category":"UK News"}),wanted)
    def test_four_time_zones_refresh_each_second(self):
        js=(ROOT/"site/assets/uk-clock.js").read_text(encoding="utf-8")
        for zone in ("Europe/London","Asia/Dubai","Asia/Kolkata","America/New_York"):
            self.assertIn(zone,js)
        self.assertIn("setInterval(updateWorld, 1000)",js)
        self.assertIn("updateWorld()",js)
        self.assertIn("world-clock-strip",js)

    def test_six_artworks_are_original_svg(self):
        for kind in ("uk-news","immigration","business","rule-changes","traffic","entertainment"):
            path=ROOT/"site/assets/editorial"/(kind+".svg")
            self.assertTrue(path.exists(),str(path))
            art=path.read_text(encoding="utf-8")
            self.assertIn("<svg",art)
            self.assertIn("AI-created conceptual illustration",art)
            self.assertNotIn("http://upload.wikimedia.org",art)

    def test_all_article_images_are_real_licensed_photographs(self):
        examples=(
            ("UK News","Railway station upgrade","Traffic"),
            ("UK News","Fraud trial court verdict","Rule Changes"),
            ("Immigration","Visa settlement update","Immigration"),
            ("Business","Startup investment update","Business"),
            ("Entertainment","Film premiere","Entertainment"),
        )
        for category,title,backing in examples:
            with self.subTest(title=title):
                item={"category":category,"title":title,"source":"GOV.UK",
                      "url":"https://www.gov.uk/government/news/sample",
                      "published_at":"2026-12-12T06:00:00Z"}
                selected=news.display_photo(item)
                self.assertTrue(selected["image_url"].startswith("https://"))
                self.assertIn("wikimedia.org",selected["image_url"])
                self.assertIn("commons.wikimedia.org",selected["image_source"])
                self.assertTrue(selected["image_credit"])
                page=news.article(item)
                self.assertIn('class="article-figure"',page)
                self.assertIn("Illustrative photograph",page)
                self.assertNotIn("../assets/editorial/",page)

    def test_category_thumbnails_have_photographs_and_visible_credits(self):
        item={"category":"Business","title":"Business development grants",
              "url":"https://www.gov.uk/government/news/business-grants",
              "source":"GOV.UK","published_at":"2026-12-12T06:00:00Z",
              "abstract":"Government announces details of funding support to participating business organisations after consultation.",
              "official_extracts":["The government has explained how the updated programme will be delivered to qualified applicants across the country."]}
        self.assertTrue(news.editorial_ready(item))
        html=news.category_page("Business",[item])
        self.assertIn("City_of_London_skyline_1.jpg",html)
        self.assertIn("Dimitri Hon",html)
        self.assertIn("image source and licence",html)


if __name__=="__main__":
    unittest.main()

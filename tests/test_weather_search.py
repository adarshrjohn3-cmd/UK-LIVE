"""Search-safe weather hub and news article structured data regression tests."""
from pathlib import Path
import unittest
from scripts import build_articles as news

ROOT=Path(__file__).resolve().parents[1]

class WeatherAndSearchTests(unittest.TestCase):
    def test_weather_page_is_useful_and_truthfully_sourced(self):
        weather=(ROOT/"site/weather.html").read_text(encoding="utf-8")
        for expected in (
            "UK weather", "UK weather forecast", "https://weather.metoffice.gov.uk/forecast/uk",
            "https://weather.metoffice.gov.uk/warnings-and-advice/uk-warnings",
            "https://www.gov.uk/check-flooding","https://nationalhighways.co.uk/",
            'rel="canonical"', 'assets/edition-pro.css',
            "not a live temperature or forecast feed"):
            self.assertIn(expected,weather)
        self.assertIn("weather.html",news.sitemap([]))
        home=(ROOT/"site/index.html").read_text(encoding="utf-8")
        self.assertIn('href="weather.html"',home)
        self.assertIn('href="./weather.html"',home)
        generated=news.template("UK News","UK source news","<p>Example</p>")
        self.assertIn('../weather.html',generated)

    def test_article_schema_present_and_html_escaped(self):
        article={
            "title":"Official immigration update","url":"https://www.gov.uk/government/news/test",
            "source":"GOV.UK","category":"Immigration","published_at":"2026-12-11T09:00:00Z",
            "abstract":"The Home Office published a significant immigration update with enough verified supporting information for readers.",
            "official_extracts":["The announcement identifies the groups affected by the policy and outlines the new process for applications and future guidance."]
        }
        page=news.article(article)
        self.assertIn('type="application/ld+json"',page)
        self.assertIn('"@type":"Article"',page)
        self.assertIn('"isBasedOn":"https://www.gov.uk/government/news/test"',page)
        self.assertIn('"isAccessibleForFree":true',page)
        self.assertNotIn('"datePublished":',page) # Never call original source date our site's publication date.
        injected={"@context":"https://schema.org","headline":"</script><script>alert(1)</script>"}
        html=news.template("Safe","Description","<p>Test</p>",
                           canonical="https://www.uklivebrief.co.uk/stories/test.html",
                           article_schema=injected)
        self.assertNotIn("</script><script>alert(1)",html)
        self.assertIn('\\u003c/script',html)
        no_schema=news.template("Info","Description","<p>Test</p>",
                                canonical="https://www.uklivebrief.co.uk/categories/uk-news.html",
                                article_schema=injected)
        self.assertNotIn('type="application/ld+json"',no_schema)

if __name__=="__main__":unittest.main()

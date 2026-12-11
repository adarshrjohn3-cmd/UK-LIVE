"""UK Live Brief's compact live UK clock remains available throughout key pages."""
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]

class LiveClockTests(unittest.TestCase):
    def test_clock_uses_uk_timezone_and_seconds(self):
        script=(ROOT/"site/assets/uk-clock.js").read_text(encoding="utf-8")
        for required in ("Europe/London","second: '2-digit'","setInterval(update, 1000)",
                         "timeZoneName: 'short'","visibilitychange","aria-live"):
            self.assertIn(required,script)
        self.assertIn(".utility__inner",script)

    def test_clock_visible_on_homepage_and_important_pages(self):
        for filename in ("index.html","advertise.html","subscribe.html","payments.html",
                         "contact.html","about.html","sources.html","privacy.html",
                         "weather.html","submit-news.html","students.html","media-kit.html"):
            with self.subTest(filename=filename):
                page=(ROOT/"site"/filename).read_text(encoding="utf-8")
                self.assertIn('src="assets/uk-clock.js"',page)

    def test_generated_news_pages_include_clock(self):
        generator=(ROOT/"scripts/build_articles.py").read_text(encoding="utf-8")
        self.assertIn('src="{css}uk-clock.js"',generator)
        style=(ROOT/"site/assets/edition-pro.css").read_text(encoding="utf-8")
        self.assertIn(".uk-live-clock__value",style)


if __name__=="__main__":
    unittest.main()

"""Editorial intake stays private, source-based and separate from advertising."""
from pathlib import Path
import unittest
from scripts import build_articles as news

ROOT=Path(__file__).resolve().parents[1]

class OriginalNewsIntakeTests(unittest.TestCase):
    def test_private_editorial_intake_has_a_canonical_and_mailto_links(self):
        html=(ROOT/"site/submit-news.html").read_text(encoding="utf-8")
        for marker in ('rel="canonical" href="https://www.uklivebrief.co.uk/submit-news.html"',
                       'name="description"','name="viewport"',
                       'mailto:adarshrjohn3@gmail.com?subject=UK%20Live%20Brief',
                       'href="privacy.html"','href="advertise.html"',
                       'Original', 'verified', 'correction', 'founder'):
            self.assertIn(marker.lower(),html.lower())
        self.assertNotIn('github.com/adarshrjohn3-cmd/UK-LIVE/issues/new',html)
        self.assertIn('submit-news.html',news.sitemap([]))
        self.assertIn('assets/edition-pro.css',html)

    def test_no_public_issue_pitch_link_remains_in_business_desk(self):
        category=news.category_page("Business",[])
        self.assertIn('href="../submit-news.html"',category)
        self.assertNotIn('issues/new?template=business-story',category)
        self.assertIn('pitch',category.lower())

    def test_submissions_are_discoverable_on_mobile_and_desktop(self):
        home=(ROOT/"site/index.html").read_text(encoding="utf-8")
        generated=news.template("Test","Test","<p>Test</p>")
        for page in (home,generated):
            self.assertIn('submit-news.html',page)
            self.assertIn('SEND A STORY',page)
        about=(ROOT/"site/about.html").read_text(encoding="utf-8")
        contact=(ROOT/"site/contact.html").read_text(encoding="utf-8")
        self.assertIn('href="submit-news.html"',about)
        self.assertIn('href="submit-news.html"',contact)
        self.assertIn('rel="canonical" href="https://www.uklivebrief.co.uk/contact.html"',contact)

    def test_front_page_has_no_duplicate_weather_navigation(self):
        home=(ROOT/"site/index.html").read_text(encoding="utf-8")
        start=home.index('<nav class="primary-nav"')
        end=home.index('</nav>',start)
        nav=home[start:end]
        self.assertEqual(nav.count('href="./weather.html"'),1)

if __name__=="__main__":unittest.main()

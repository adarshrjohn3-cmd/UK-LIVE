"""Editorial intake stays private, source-based and separate from advertising."""
from pathlib import Path
import tempfile
import json
import xml.etree.ElementTree as ET
from unittest.mock import patch
import unittest
from scripts import build_articles as news
from scripts import monetize_build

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

    def test_rss_contains_only_substantive_news_not_official_notices(self):
        stories=[
            {"title":"Verified government announcement","category":"UK News",
             "article_path":"stories/verified-announcement.html",
             "published_at":"2026-12-11T12:00:00Z","editorial_ready":True},
            {"title":"Routine bus operator register","category":"UK News",
             "article_path":"stories/bus-notices.html",
             "published_at":"2026-12-11T12:00:00Z","editorial_ready":False},
            {"title":"Transient traffic snapshot","category":"Traffic",
             "article_path":"stories/traffic-snapshot.html",
             "published_at":"2026-12-11T12:00:00Z","editorial_ready":False}
        ]
        with tempfile.TemporaryDirectory() as folder:
            site=Path(folder)
            (site/"data").mkdir(parents=True)
            (site/"data/news.json").write_text(json.dumps({"items":stories}),encoding="utf-8")
            with patch.object(monetize_build,"SITE",site):
                monetize_build.make_rss()
            rss=ET.parse(site/"feed.xml").getroot()
            items=rss.findall("./channel/item")
            self.assertEqual(len(items),1)
            self.assertEqual(items[0].findtext("title"),"Verified government announcement")

    def test_front_page_has_no_duplicate_weather_navigation(self):
        home=(ROOT/"site/index.html").read_text(encoding="utf-8")
        start=home.index('<nav class="primary-nav"')
        end=home.index('</nav>',start)
        nav=home[start:end]
        self.assertEqual(nav.count('href="./weather.html"'),1)

if __name__=="__main__":unittest.main()

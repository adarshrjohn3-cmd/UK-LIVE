"""News-topic expansions are sourced from official publishers, never SEO exports."""
import datetime as dt
import json
from pathlib import Path
import sys
from unittest.mock import patch
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from scripts import build_articles as pages
from scripts import update_all as feed


class OfficialDepartmentFeeds(unittest.TestCase):
    def test_dwp_releases_only_relevant_dated_official_news(self):
        payload={"results":[
          {"title":"Universal Credit support for eligible claimants",
           "description":"The Department for Work and Pensions announces support.",
           "link":"/government/news/universal-credit-support",
           "public_timestamp":"2026-12-11T10:00:00Z"},
          {"title":"The DWP staff canteen opens",
           "description":"A routine internal update not for news topics",
           "link":"/government/news/dwp-staff-canteen",
           "public_timestamp":"2026-12-11T10:00:00Z"},
          {"title":"Universal Credit claims made on an unapproved publisher",
           "description":"Bad link",
           "link":"https://www.independent.co.uk/news/fake",
           "public_timestamp":"2026-12-11T10:00:00Z"},
        ]}
        with patch.object(feed.core,"fetch",return_value=json.dumps(payload).encode()):
            rows=feed.dwp_news()
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["category"],"UK News")
        self.assertEqual(rows[0]["source"],"GOV.UK / Department for Work and Pensions")
        self.assertEqual(rows[0]["url"],"https://www.gov.uk/government/news/universal-credit-support")
        self.assertIn("not proof",rows[0]["note"].lower())

    def test_fcdos_only_official_foreign_affairs(self):
        data={"results":[
            {"title":"UK announces diplomatic response to Ukraine conflict",
             "description":"A UK Foreign Office government statement.",
             "link":"/government/news/diplomatic-response-ukraine",
             "public_timestamp":"2026-12-11T12:00:00Z"}
        ]}
        with patch.object(feed.core,"fetch",return_value=json.dumps(data).encode()):
            found=feed.foreign_affairs_news()
        self.assertEqual(len(found),1)
        self.assertIn("Foreign, Commonwealth",found[0]["source"])
        self.assertNotIn("independent.co.uk",found[0]["url"])
        self.assertIn("government announcement",found[0]["note"])

    def test_transport_not_live_flight_board(self):
        data={"results":[
            {"title":"UK airport safety policy announced",
             "description":"Official transport ministry statement.",
             "link":"/government/news/airport-policy",
             "public_timestamp":"2026-12-11T12:00:00Z"}
        ]}
        with patch.object(feed.core,"fetch",return_value=json.dumps(data).encode()):
            found=feed.national_transport_news()
        self.assertEqual(len(found),1)
        self.assertIn("Department for Transport",found[0]["source"])
        self.assertNotIn("departures",found[0]["kind"].lower())

class SourceBackedTopicGuide(unittest.TestCase):
    def test_guide_uses_real_articles_and_excludes_competitor_clones(self):
        rows=[
            {"title":"Universal Credit department update",
             "category":"UK News",
             "source":"GOV.UK / Department for Work and Pensions",
             "published_at":"2026-12-11T10:00:00Z",
             "url":"https://www.gov.uk/government/news/verified-benefit-update",
             "article_path":"stories/verified-benefit-update-1111111111.html",
             "abstract":"Official department news, not a statement of eligibility."},
            {"title":"A government statement on Ukraine",
             "category":"UK News",
             "source":"GOV.UK / Foreign, Commonwealth & Development Office",
             "published_at":"2026-12-11T11:00:00Z",
             "url":"https://www.gov.uk/government/news/verified-ukraine",
             "article_path":"stories/verified-ukraine-1111111111.html",
             "abstract":"A position published by the UK government."},
        ]
        html=pages.topic_page(rows)
        self.assertIn("Universal Credit, benefits and pensions",html)
        self.assertIn("Ukraine, Iran and UK foreign affairs",html)
        self.assertIn("Universal Credit department update",html)
        self.assertIn("../stories/",html)
        self.assertNotIn("bbc.co.uk/news/",html)
        self.assertNotIn("independent.co.uk/news/",html)
        self.assertNotIn("live football scores",html.lower())
        self.assertIn('rel="canonical"',html)
        self.assertIn("categories/topics.html",pages.sitemap(rows))

    def test_empty_feed_has_truthful_notice(self):
        page=pages.topic_page([])
        self.assertIn("No recent verified articles",page)
        self.assertNotIn("BREAKING NEWS",page)

if __name__=="__main__":
    unittest.main()

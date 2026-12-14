"""Political feeds and trend data must remain clearly attributed and dated."""
import datetime as dt
import json
import unittest
from unittest.mock import patch
from scripts import politics_trends as pt

NOW=dt.datetime(2026,12,14,15,tzinfo=dt.timezone.utc)

class PoliticsTrendsTests(unittest.TestCase):
    def test_official_government_press_releases_and_date_filter(self):
        fake={"results":[
          {"title":"Prime minister announces a policy","link":"/government/news/an-announcement",
           "public_timestamp":"2026-12-14T11:00:00Z","description":"The official account of the announcement"},
          {"title":"Old policy","link":"/government/news/old","public_timestamp":"2026-11-10T11:00:00Z"},
          {"title":"Outside host","link":"https://example.com/redirect",
           "public_timestamp":"2026-12-14T12:00:00Z"}]}
        with patch.object(pt.core,"fetch",return_value=json.dumps(fake).encode()):
            rows=pt.official_politics(NOW)
        self.assertEqual(len(rows),2)
        self.assertEqual(rows[0]["category"],"Politics")
        self.assertIn("government's published position",rows[0]["note"])
        self.assertTrue(rows[0]["url"].startswith("https://www.gov.uk/"))

    def test_attributed_publisher_headlines_only(self):
        rss=b"""<rss><channel><item><title>Commons debates a new proposal</title>
        <link>https://www.bbc.co.uk/news/articles/demo</link>
        <pubDate>Mon, 14 Dec 2026 13:00:00 GMT</pubDate>
        <description>Protected full content</description></item></channel></rss>"""
        with patch.object(pt,"POLITICS_RSS",(("BBC News","https://feeds.bbci.co.uk/news/politics/rss.xml"),)):
          with patch.object(pt.core,"fetch",return_value=rss):
            rows=pt.publisher_politics(NOW)
        self.assertEqual(len(rows),1)
        self.assertNotIn("description",rows[0])
        self.assertNotIn("Protected full content",str(rows))
        self.assertEqual(rows[0]["source"],"BBC News")

    def test_trends_are_terms_not_news_and_old_entries_excluded(self):
        rss=b"""<rss xmlns:ht="https://trends.google.com/trending/rss"><channel>
        <item><title>UK election</title><pubDate>Mon, 14 Dec 2026 14:00:00 GMT</pubDate>
        <ht:approx_traffic>2,000+</ht:approx_traffic></item>
        <item><title>Old term</title><pubDate>Sat, 12 Dec 2026 01:00:00 GMT</pubDate></item>
        </channel></rss>"""
        with patch.object(pt.core,"fetch",return_value=rss):
            rows=pt.trending_uk(NOW)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["title"],"UK election")
        self.assertEqual(rows[0]["approx_searches"],"2,000+")
        self.assertEqual(rows[0]["source"],"Google Trends · United Kingdom")
        self.assertNotIn("category",rows[0])

if __name__=="__main__":
    unittest.main()

"""Daily trends pages report source status and never turn searches into facts."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from scripts import build_trending as trending

NOW=dt.datetime(2026,12,14,16,tzinfo=dt.timezone.utc)

class TrendingPageTests(unittest.TestCase):
    def test_filters_old_entries_and_escapes_untrusted_terms(self):
        data={"trending_searches":[
            {"title":"Budget & <script>alert(1)</script>","source":"Google Trends · United Kingdom",
             "published_at":"2026-12-14T14:00:00Z","approx_searches":"1,000+"},
            {"title":"Old holiday","source":"Google Trends · United Kingdom",
             "published_at":"2026-12-01T14:00:00Z"},
            {"title":"Invented entry","source":"Not Google",
             "published_at":"2026-12-14T14:00:00Z"}]}
        terms=trending.fresh_terms(data,NOW)
        self.assertEqual(len(terms),1)
        with tempfile.TemporaryDirectory() as folder:
            site=Path(folder)
            (site/"stories").mkdir()
            (site/"stories/example.html").write_text("Example")
            self.assertEqual(trending.select_reports(data,terms,NOW,site),([],[]))
            html=trending.headline_cards([{"article_path":"stories/example.html","title":terms[0]["title"],
              "category":"UK News","published_at":"2026-12-14T14:00:00Z","source":"UK Live Brief"}],site,"../")
        self.assertIn("&lt;script&gt;",html)
        self.assertNotIn("<script>",html)

    def test_filters_unsupported_headlines(self):
        rows={"items":[
          {"title":"Commons statement","category":"Politics","source":"GOV.UK",
           "url":"https://www.gov.uk/government/news/commons-statement",
           "published_at":"2026-12-14T11:00:00Z"},
          {"title":"Malicious","category":"Politics","source":"Fake",
           "url":"https://untrusted.example/steal","published_at":"2026-12-14T11:00:00Z"}]}
        self.assertEqual(len(trending.current_headlines(rows,NOW)),1)

    def test_trending_rejects_unapproved_sources_and_accepts_only_exact_interview(self):
        from scripts import build_articles as articles
        self.assertTrue(articles.allowed_front_source("https://www.aol.com/articles/reform-ban-visas-migrant-crime-220000000.html"))
        self.assertTrue(articles.allowed_front_source("https://www.wiltshire.police.uk/news/wiltshire/news/2026/november-2026/four-men-found-guilty-of-raping-or-sexually-assaulting-joanne-young/"))
        self.assertTrue(articles.allowed_front_source("https://guildhe.ac.uk/news-and-policy-insights/guildhe-raises-concerns-around-earned-settlement-reforms-joint-sector"))
        self.assertTrue(articles.allowed_front_source("https://www.president.gov.ua/en/news/vdalosya-uzgoditi-pripinennya-vognyu-na-tri-periodi-rizdvo-n-107821"))
        self.assertTrue(articles.allowed_front_source("https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/12/Statistical-commentary-November-2026-SQ21fr.pdf"))
        self.assertFalse(articles.allowed_front_source("https://www.president.gov.ua/en/news/unverified"))
        self.assertFalse(articles.allowed_front_source("https://www.england.nhs.uk/unverified"))
        self.assertFalse(articles.allowed_front_source("https://guildhe.ac.uk/unverified"))
        self.assertFalse(articles.allowed_front_source("https://www.wiltshire.police.uk/unverified-path/"))
        self.assertFalse(articles.allowed_front_source("https://www.aol.com/articles/another-story.html"))
        self.assertFalse(articles.allowed_front_source("https://www.bbc.co.uk/news/articles/abc"))
        with tempfile.TemporaryDirectory() as folder:
            site=Path(folder);(site/"stories").mkdir()
            (site/"stories/test.html").write_text("<h1>Test</h1>")
            base={"title":"UK policy report","category":"Politics","source":"UK Live Brief",
                  "published_at":"2026-12-14T14:00:00Z","article_path":"stories/test.html",
                  "editorial_ready":True,"abstract":"Source-linked reporting."}
            for bad in ("https://www.aol.com/articles/another-story.html","https://www.bbc.co.uk/news/articles/abc"):
                self.assertEqual(trending.select_reports({"items":[dict(base,url=bad)]},[],NOW,site),([],[]))
            matches,picks=trending.select_reports({"items":[dict(base,url="https://www.aol.com/articles/reform-ban-visas-migrant-crime-220000000.html")]},[],NOW,site)
            self.assertEqual([row["article_path"] for row in matches+picks],["stories/test.html"])

    def test_full_page_links_to_reports_without_search_terms(self):
        with tempfile.TemporaryDirectory() as folder:
            site=Path(folder);(site/"data").mkdir()
            (site/"index.html").write_text(
                '<main><section class="latest-carousel"></section><section class="container newspaper-desks"></section></main>')
            story={"title":"UK Parliament debates bill","source":"UK Parliament",
                   "category":"Politics","url":"https://www.parliament.uk/business/news/uk-parliament-debates-bill",
                   "published_at":"2026-12-14T11:00:00Z",
                   "article_path":"stories/uk-parliament-debates-bill.html",
                   "editorial_ready":True,"abstract":"Parliament discussed proposed changes."}
            (site/"stories").mkdir()
            (site/story["article_path"]).write_text("<html>UK Live Brief briefing</html>")
            feed={"trending_searches":[
                   {"title":"UK Parliament","source":"Google Trends · United Kingdom",
                    "published_at":"2026-12-14T14:00:00Z"}],
                  "items":[story]}
            (site/"data/news.json").write_text(json.dumps(feed))
            trending.build(site,NOW)
            rows=json.loads((site/"data/news.json").read_text())["items"]
            for path in ("stories/uk-visa-sponsorship-32-occupations-january-2027.html",
                         "stories/editorial-do-indians-own-london.html"):
                row=next(item for item in rows if item["article_path"]==path)
                self.assertTrue(trending.news.is_reviewed_photo(row))
                self.assertIn(row["image_license_url"],(site/path).read_text())
                self.assertIn('class="article-figure"',(site/path).read_text())
            home=(site/"index.html").read_text()
            page=(site/"categories/trending.html").read_text()
            self.assertIn("trending-today",home)
            self.assertIn("UK Parliament",home)
            self.assertIn("Parliament discussed proposed changes.",home)
            self.assertIn('href="stories/uk-parliament-debates-bill.html"',home)
            self.assertNotIn("Google approximate search volume",page+home)
            self.assertNotIn("trending-terms",page+home)
            self.assertEqual(json.loads((site/"data/news.json").read_text())["trend_matches"],[story["article_path"]])
            self.assertIn("UK Parliament debates bill",page)
            self.assertIn("UK Parliament",page)
            self.assertIn("politics.html",page)
            self.assertIn('href="../stories/uk-parliament-debates-bill.html"',page)
            self.assertNotIn('href="https://www.bbc.co.uk/news/articles/abc"',page)

if __name__=="__main__":
    unittest.main()


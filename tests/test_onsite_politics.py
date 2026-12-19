"""Politics news opens UK Live Brief first while respecting source attribution."""
import datetime as dt
from pathlib import Path
import tempfile
import unittest
from scripts import build_articles as news
from scripts import build_trending

REPORT={
 "title":"Parliament considers a new proposal",
 "source":"GOV.UK / Cabinet Office",
 "category":"Politics",
 "url":"https://www.gov.uk/government/news/example",
 "published_at":"2026-12-14T12:00:00Z",
 "kind":"Official government announcement",
 "note":"Official release."
}

class UKLiveBriefOwnPoliticalNews(unittest.TestCase):
 def test_headline_clicks_internal_page_without_external_redirect(self):
    page=news.category_page("Politics",[REPORT])
    local="../stories/"+news.slug(REPORT)+".html"
    self.assertIn('href="'+local+'"',page)
    self.assertIn("READ UK LIVE BRIEF BRIEFING",page)
    self.assertNotIn('href="'+REPORT["url"]+'"',page)

 def test_original_politics_summary_cites_original_source_without_invention(self):
    page=news.article(REPORT)
    self.assertIn("What has been reported",page)
    self.assertIn("What we can verify",page)
    self.assertIn("UK Live Brief",page)
    self.assertIn("SOURCE-ATTRIBUTED SUMMARY",page)
    self.assertIn("GOV.UK / Cabinet Office",page)
    self.assertIn('href="'+REPORT["url"]+'"',page)
    self.assertIn('content="noindex,follow"',page)
    self.assertNotIn("further independently verified",page)

 def test_excluded_publisher_link(self):
    for domain in ("www.bbc.co.uk","www.bbc.com","feeds.bbci.co.uk"):
        page=news.article(dict(REPORT,url="https://"+domain+"/news/example",source="BBC News"))
        self.assertNotIn("https://"+domain+"/",page)

 def test_trending_links_to_local_file_even_for_attributed_brief(self):
    report=dict(REPORT)
    report["article_path"]="stories/"+news.slug(report)+".html"
    report["editorial_ready"]=False
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)
        (root/"stories").mkdir()
        (root/report["article_path"]).write_text("original credited UK Live Brief brief")
        html=build_trending.headline_cards([report],root)
        self.assertIn('href="../'+report["article_path"]+'"',html)
        self.assertNotIn('href="'+report["url"]+'"',html)

 def test_trending_refuses_to_send_users_to_external_site_if_local_missing(self):
    report=dict(REPORT)
    report["article_path"]="stories/does-not-exist.html"
    with tempfile.TemporaryDirectory() as d:
        html=build_trending.headline_cards([report],Path(d))
        self.assertNotIn(REPORT["url"],html)
        self.assertIn("No recent UK Live Brief reports",html)

if __name__=="__main__":
    unittest.main()

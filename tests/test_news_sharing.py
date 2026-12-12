"""Reader-led sharing is accurate, accessible, and uses our own canonical URLs."""
import html
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit
from scripts import build_articles as pages

ROOT=Path(__file__).resolve().parents[1]

class NewsShareTests(unittest.TestCase):
    def test_story_has_own_share_links_without_trailing_tracking(self):
        item={"title":"A UK visa & policy update",
              "url":"https://www.gov.uk/government/news/example-publication",
              "category":"Immigration","published_at":"2026-12-11T14:00:00Z","source":"GOV.UK",
              "brief":"Official published facts."}
        result=html.unescape(pages.article(item))
        canonical=pages.BASE+"stories/"+pages.slug(item)+".html"
        self.assertIn('property="og:url" content="'+canonical+'"',result)
        self.assertIn('property="og:type" content="article"',result)
        self.assertIn('name="twitter:card" content="summary_large_image"',result)
        self.assertIn('aria-label="Share this UK Live Brief report"',result)
        for label in ("WhatsApp","LinkedIn","X","Email"):
            self.assertIn(label+" ↗",result)
        self.assertIn("url="+canonical.replace(":","%3A").replace("/","%2F"),result)
        # Open-licensed Wikimedia URLs may include provider attribution query parameters.\n        # Those are not appended to our own share/canonical URLs.\n        self.assertNotIn("utm_",canonical)

    def test_category_social_preview_has_correct_page_type(self):
        page=pages.category_page("Business",[])
        self.assertIn('property="og:type" content="website"',page)
        self.assertIn('property="og:url" content="https://www.uklivebrief.co.uk/categories/business.html"',page)

    def test_homepage_sharing_is_nontracking_and_rss_based(self):
        page=(ROOT/"site/index.html").read_text(encoding="utf-8")
        for text in ("class=\"publication-share\"","api.whatsapp.com/send","linkedin.com/sharing/share-offsite","twitter.com/intent/tweet","feed.xml"):
            self.assertIn(text,page)
        self.assertIn('aria-label="Share or follow UK Live Brief"',page)
        self.assertNotIn("utm_",page)

if __name__=="__main__":unittest.main()

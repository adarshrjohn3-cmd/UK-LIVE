"""The news sitemap never invents fresh publication dates or indexes thin briefs."""
from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET
from scripts import build_news_sitemap as mod


class NewsSitemapTests(unittest.TestCase):
    def test_only_recent_original_and_indexable_articles(self):
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder)
            (site / "data").mkdir()
            (site / "stories").mkdir()
            good = "stories/original-investigation.html"
            (site / good).write_text("<html>Source-checked reporting</html>", encoding="utf-8")
            rows = [
              {"source": "UK Live Brief", "editorial_ready": True,
               "article_path": good, "title": "Who gets my number? & why",
               "published_at": "2026-12-13T13:00:00Z"},
              {"source": "UK Live Brief", "editorial_ready": True,
               "article_path": good, "title": "Duplicate",
               "published_at": "2026-12-13T13:00:00Z"},
              {"source": "GOV.UK", "editorial_ready": True,
               "article_path": good, "title": "Official source",
               "published_at": "2026-12-14T10:00:00Z"},
              {"source": "UK Live Brief", "editorial_ready": False,
               "article_path": good, "title": "Thin brief",
               "published_at": "2026-12-14T10:00:00Z"},
              {"source": "UK Live Brief", "editorial_ready": True,
               "article_path": "stories/not-on-site.html", "title": "Missing",
               "published_at": "2026-12-14T10:00:00Z"},
              {"source": "UK Live Brief", "editorial_ready": True,
               "article_path": "../unsafe.html", "title": "Unsafe",
               "published_at": "2026-12-14T10:00:00Z"},
              {"source": "UK Live Brief", "editorial_ready": True,
               "article_path": good, "title": "Future",
               "published_at": "2026-12-15T10:00:00Z"},
            ]
            (site / "data/news.json").write_text(json.dumps({"items":rows}),encoding="utf8")
            mod.render(site,now=datetime(2026,12,14,12,tzinfo=timezone.utc))
            root=ET.parse(site/"news-sitemap.xml").getroot()
            ns={"s":mod.SITEMAP_NS, "news":mod.NEWS_NS}
            urls=root.findall("s:url",ns)
            self.assertEqual(len(urls),1)
            self.assertEqual(urls[0].find("s:loc",ns).text,mod.HOST+good)
            self.assertEqual(urls[0].find("news:news/news:title",ns).text,"Who gets my number? & why")
            self.assertEqual(urls[0].find("news:news/news:publication_date",ns).text,"2026-12-13")

    def test_older_original_expires_without_changing_its_date(self):
        with tempfile.TemporaryDirectory() as folder:
            site=Path(folder)
            (site/"data").mkdir()
            (site/"stories").mkdir()
            (site/"stories/original.html").write_text("published")
            (site/"data/news.json").write_text(json.dumps({"items":[{
                "source":"UK Live Brief","editorial_ready":True,
                "article_path":"stories/original.html",
                "title":"An old article", "published_at":"2026-12-11T09:00:00Z"
            }]}))
            mod.render(site,now=datetime(2026,12,14,tzinfo=timezone.utc))
            root=ET.parse(site/"news-sitemap.xml").getroot()
            self.assertEqual(len(root),0)


if __name__ == "__main__":
    unittest.main()

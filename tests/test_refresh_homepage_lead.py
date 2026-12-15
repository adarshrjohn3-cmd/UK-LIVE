"""A previous investigation must not replace a newer report on the homepage."""
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from scripts import refresh_homepage_lead as lead

class LatestLeadTests(unittest.TestCase):
    def test_latest_verified_local_story_replaces_old_editorial(self):
        with tempfile.TemporaryDirectory() as tmp:
            site=Path(tmp)
            (site/"stories").mkdir()
            (site/"data").mkdir()
            (site/"index.html").write_text('<article class="lead-story lead-story--investigation" id="lead-story"><h2>Old editorial</h2></article><section id="latest-carousel">Carousel</section>',encoding="utf-8")
            rows=[]
            for slug, title, date, verified in (
                ("editorial", "Old editorial", "2026-12-13T13:00:00Z", True),
                ("today", "Newest verified report", "2026-12-15T16:52:00Z", True),
                ("unverified", "Unverified item", "2026-12-15T17:00:00Z", False),
                ("future", "Future item", "2026-12-16T10:00:00Z", True),
            ):
                path="stories/"+slug+".html"
                (site/path).write_text(title,encoding="utf-8")
                rows.append(dict(article_path=path,title=title,published_at=date,category="UK News",source="UK Live Brief",editorial_ready=verified,url="https://www.gov.uk/government/news/"+slug))
            (site/"data/news.json").write_text(json.dumps({"items":rows}),encoding="utf-8")
            lead.refresh(site,datetime(2026,12,15,18,tzinfo=timezone.utc))
            home=(site/"index.html").read_text(encoding="utf-8")
            self.assertIn('href="stories/today.html"',home)
            self.assertNotIn("Old editorial",home)
            self.assertNotIn("lead-story--investigation",home)
            self.assertIn('id="latest-carousel"',home)
            self.assertTrue((site/"stories/editorial.html").is_file())

if __name__=="__main__":
    unittest.main()

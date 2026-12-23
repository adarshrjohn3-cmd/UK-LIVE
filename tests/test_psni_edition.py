"""PSNI edition persistence, source and photo rights."""
import json
import tempfile
from pathlib import Path
import unittest
from scripts import feature_psni_20261223 as edition
from scripts import build_articles as news

class PSNIEditionTests(unittest.TestCase):
    def test_sources_rights_and_neutral_reporting(self):
        for story in edition.STORIES:
            row=edition.make_row(story)
            self.assertTrue(news.allowed_front_source(row["url"]))
            self.assertTrue(news.is_reviewed_photo(row))
            html=edition.article(story,row)
            for expected in (row["url"],row["image_source"],row["image_license_url"],story["caption"]):
                self.assertIn(expected,html)
            self.assertIn("not a photograph of this incident",html)
        self.assertIn("presumed innocent",edition.article(edition.STORIES[1],edition.make_row(edition.STORIES[1])))
    def test_publish_twice_is_idempotent(self):
        with tempfile.TemporaryDirectory() as folder:
            site=Path(folder)
            (site/"data").mkdir()
            (site/"categories").mkdir()
            (site/"data/news.json").write_text('{"items":[]}')
            (site/"sitemap.xml").write_text("<urlset></urlset>")
            (site/"index.html").write_text('<section class="container newspaper-desks" id="news-desks"></section>')
            (site/"categories/uk-news.html").write_text('<section class="container category-results"></section>')
            for _ in range(2):
                edition.publish(site)
            self.assertEqual(len(json.loads((site/"data/news.json").read_text())["items"]),2)
            self.assertEqual((site/"index.html").read_text().count('id="psni-23-december"'),1)
            self.assertEqual((site/"index.html").read_text().count('<section class="container newspaper-desks"'),1)
            self.assertEqual((site/"categories/uk-news.html").read_text().count('id="psni-23-december"'),1)
            self.assertEqual((site/"sitemap.xml").read_text().count("<loc>"),2)

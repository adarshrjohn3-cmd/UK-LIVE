"""Check original Boxing Day reporting, scoped PSNI photo and attribution."""
from pathlib import Path
import unittest
from scripts import feature_news_20261226 as edition
from scripts import build_articles as news
from scripts.photo_rights import is_reviewed_photo

ROOT=Path(__file__).resolve().parents[1]

class PressEmailTests(unittest.TestCase):
    def test_two_new_reports_are_unique_credited_and_dated(self):
        rows=[edition.row_for(s) for s in edition.STORIES]
        self.assertEqual(len({r["article_path"] for r in rows}),len(rows))
        fresh=[r for r in rows if r["published_at"] in ("2026-12-26T08:40:32Z","2026-12-26T10:44:19Z")]
        self.assertEqual(len(fresh),2)
        for row in fresh:
            self.assertTrue(is_reviewed_photo(row))
            self.assertTrue(news.allowed_front_source(row["url"]))
            story=next(s for s in edition.STORIES if "stories/"+s["slug"]+".html"==row["article_path"])
            page=edition.article(story,row)
            self.assertIn("Archive",page)
            self.assertIn("CC BY-SA 2.0",page)
            self.assertIn("directly by UK Live Brief",page)
            self.assertNotIn("Read the source report",page)
        self.assertIn("561 25/12/26",edition.article(edition.STORIES[-2],fresh[0]))
    def test_specific_press_photo_with_scoped_use(self):
        edition.verify_carrick_photo(ROOT/"site")
        edition.verify_met_press_photos(ROOT/"site")
        for story in edition.STORIES:
            row=edition.row_for(story)
            page=edition.article(story,row)
            if story["slug"].startswith("carrickfergus-"):
                self.assertIn(edition.CARRICK_PHOTO,page)
                self.assertIn("Photograph supplied by the Police Service of Northern Ireland",page)
                self.assertNotIn(edition.CARRICK_PHOTO,str(row))
            else:
                self.assertNotIn(edition.CARRICK_PHOTO,page)
            for slug, (path, _, _, _, _, source) in edition.MET_PRESS_PHOTOS.items():
                if story['slug']==slug:
                    self.assertIn(path,page)
                    self.assertIn(source,page)
                    self.assertIn('Media Use licence and source',page)
                else:
                    self.assertNotIn(path,page)
                self.assertNotIn(path,str(row))

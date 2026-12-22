"""Direct permission is confined to Philip Young's sentencing coverage."""
import unittest
from pathlib import Path
from scripts import build_articles as news
from scripts import feature_late_20261215 as edition

SITE=Path(__file__).resolve().parents[1]/"site"

class PhilipYoungPhotoTests(unittest.TestCase):
    def test_direct_permission_keeps_correct_photo_and_credit(self):
        row=edition.make_row(edition.YOUNG_REPORT,SITE)
        self.assertTrue(news.approved_custody_photo(row))
        self.assertTrue((SITE / news.CUSTODY_PHOTO_PATH).is_file())
        self.assertEqual(news.photo_src(row),"../"+news.CUSTODY_PHOTO_PATH)
        self.assertEqual(news.photo_src(row,""),news.CUSTODY_PHOTO_PATH)
        page=edition.article(edition.YOUNG_REPORT,row)
        self.assertIn(news.CUSTODY_PHOTO_PATH,page)
        self.assertIn("Official custody photograph: Wiltshire Police — used with permission.",page)
        self.assertNotIn("Archive photograph, May 2022",page)
        self.assertIn("used with permission",news.category_image_credit(row))
        self.assertIn(news.CUSTODY_PHOTO_PATH,news.thumbnail_html(row,"../"+row["article_path"]))
    def test_permission_cannot_be_reused_for_another_article(self):
        row=edition.make_row(edition.YOUNG_REPORT,SITE)
        for key,value in (("article_path","stories/unrelated.html"),("image_credit","Other source"),("image_license","CC BY"),("image_url","https://example.com/photo.jpg")):
            changed=dict(row,**{key:value})
            self.assertFalse(news.approved_custody_photo(changed))
            self.assertNotIn(news.CUSTODY_PHOTO_PATH,news.photo_html(changed))

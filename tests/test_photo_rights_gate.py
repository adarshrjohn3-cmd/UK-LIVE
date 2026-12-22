"""Regression tests for the 22 December rights review and fail-closed releases."""
import json
import tempfile
import unittest
from pathlib import Path
from scripts import photo_rights as rights
from scripts import build_articles as articles
from scripts import refresh_homepage_lead as publish
from scripts import photo_enrich

class RightsTests(unittest.TestCase):
    def test_stale_version_and_local_path_corrected_together(self):
        row=rights.registered_photo("Westminster_palace.jpg")
        row.update(image_license_url="https://creativecommons.org/licenses/by-sa/2.0/",
                   image_backup_local="assets/news-photos/1234567890abcdef.webp",
                   image_local="assets/news-photos/1234567890abcdef.webp")
        corrected=articles.display_photo(row)
        self.assertEqual(corrected["image_license_url"],"https://creativecommons.org/licenses/by-sa/3.0/")
        self.assertNotIn("image_local",corrected)
        self.assertNotIn("image_backup_local",corrected)
        self.assertTrue(rights.is_reviewed_photo(corrected))

    def test_unreviewed_files_and_wrong_urls_not_used(self):
        for name in ("Richmond_-_Traffic_Hub_-_geograph.org.uk_-_8139141.jpg",
                     "London,_London_Eye_and_Houses_of_Parliament_-_geograph.org.uk_-_612262.jpg",
                     "Shopfronts,_Abbey_Street,_Bangor_-_geograph.org.uk_-_711435.jpg"):
            self.assertNotIn(name,rights.REGISTER)
        row=rights.registered_photo("Westminster_palace.jpg")
        row["image_url"]=rights.registered_photo("City_of_London_skyline_1.jpg")["image_url"]
        self.assertIsNone(rights.reviewed_photo(row))
        row["category"]="Traffic"
        self.assertEqual(articles.display_photo(row)["image_source"],photo_enrich.FALLBACK_PHOTOS["Traffic"]["image_source"])

    def test_public_domain_does_not_inherit_wrong_cc_url(self):
        row=rights.registered_photo("British_biometric_passport.jpg")
        row["image_license_url"]="https://creativecommons.org/licenses/by-sa/2.0/"
        self.assertEqual(articles.display_photo(row)["image_license_url"],row["image_source"])

    def test_release_guard(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);(root/"data").mkdir()
            path=root/"data/news.json"
            row=dict(title="Source article",source="GOV.UK",url="https://www.gov.uk/news/x",
                     **rights.registered_photo("Westminster_palace.jpg"))
            path.write_text(json.dumps({"items":[row]}))
            publish.verify_publication(root)
            self.assertEqual(json.loads(path.read_text())["rights_audit"]["status"],"passed")
            for edit in ({"image_license_url":"https://creativecommons.org/licenses/by-sa/2.0/"},
                         {"url":"https://www.film-news.co.uk/news/test"}):
                path.write_text(json.dumps({"items":[dict(row,**edit)]}))
                with self.assertRaises(RuntimeError):publish.verify_publication(root)

if __name__=="__main__":unittest.main()

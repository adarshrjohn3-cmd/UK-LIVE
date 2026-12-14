"""IndexNow notifications are for actual fresh URLs on the owned host."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch
import unittest

from scripts import indexnow_submit as index

ROOT=Path(__file__).resolve().parents[1]

class SearchDiscoveryTests(unittest.TestCase):
    def test_live_key_matches_published_root_file(self):
        keyfile=ROOT/"site"/(index.KEY+".txt")
        self.assertTrue(keyfile.exists())
        self.assertEqual(keyfile.read_text(encoding="utf-8").strip(),index.KEY)
        self.assertEqual(index.KEY_PATH,index.SITE+index.KEY+".txt")

    def test_fresh_articles_are_selected_once_and_foreign_urls_excluded(self):
        now=datetime(2026,12,11,18,0,tzinfo=timezone.utc)
        fresh=(now-timedelta(hours=1)).isoformat()
        ancient=(now-timedelta(days=10)).isoformat()
        article={"category":"Immigration","article_path":"stories/new-policy-123.html","published_at":fresh,"editorial_ready":True}
        data={"items":[article,article,
           {"category":"Business","article_path":"stories/old-story-122.html","published_at":ancient},
           {"category":"UK News","article_path":"https://attacker.example/steal.html","published_at":fresh},
           {"category":"Traffic","article_path":"../../bad.html","published_at":fresh}]}
        urls=index.changed_urls(data,now)
        self.assertIn(index.SITE+"stories/new-policy-123.html",urls)
        self.assertIn(index.SITE+"categories/immigration.html",urls)
        self.assertIn(index.SITE+"categories/topics.html",urls)
        self.assertIn(index.SITE,urls)
        self.assertNotIn(index.SITE+"stories/old-story-122.html",urls)
        self.assertEqual(urls.count(index.SITE+"stories/new-policy-123.html"),1)
        self.assertNotIn("attacker.example"," ".join(urls))

    def test_updated_original_report_can_be_resubmitted(self):
        now=datetime(2026,12,14,11,0,tzinfo=timezone.utc)
        data={"items":[{
          "category":"UK News",
          "article_path":"stories/updated-investigation.html",
          "published_at":"2026-12-11T09:00:00Z",
          "updated_at":"2026-12-14T09:20:00Z",
          "editorial_ready":True
        }]}
        urls=index.changed_urls(data,now)
        self.assertIn(index.SITE+"stories/updated-investigation.html",urls)

    def test_old_records_or_empty_feed_do_not_trigger_ping(self):
        now=datetime(2026,12,11,18,0,tzinfo=timezone.utc)
        rows={"items":[{"category":"UK News",
          "article_path":"stories/existing-article.html",
          "published_at":(now-timedelta(days=2)).isoformat()}]}
        self.assertEqual(index.changed_urls(rows,now),[])
        self.assertEqual(index.changed_urls({"items":[]},now),[])

    def test_bad_feed_and_unpublished_key_fail_closed(self):
        with self.assertRaises(ValueError):
            index.changed_urls({},datetime.now(timezone.utc))
        with patch.object(index,"fetch_text",return_value="WRONG-DOMAIN-KEY"):
            with self.assertRaises(RuntimeError):
                index.main()

    def test_workflow_has_sensible_interval_and_no_secrets(self):
        yml=(ROOT/".github/workflows/indexnow.yml").read_text(encoding="utf-8")
        self.assertIn("2 0,6,12,18 * * *",yml)
        self.assertIn("python scripts/indexnow_submit.py",yml)
        self.assertNotIn("secrets.",yml)

if __name__=="__main__":
    unittest.main()

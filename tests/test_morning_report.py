"""Morning public status report uses no invented visitor metrics or sensitive email."""
from pathlib import Path
from unittest.mock import patch
import json
import unittest

from scripts import morning_site_check as report

ROOT=Path(__file__).resolve().parents[1]

class MorningCheckTests(unittest.TestCase):
    def test_schedule_runs_at_requested_uk_morning_and_is_day_guarded(self):
        workflow=(ROOT/".github/workflows/morning-report.yml").read_text(encoding="utf-8")
        self.assertIn("10 8 * * *",workflow)
        self.assertIn("issues: write",workflow)
        self.assertIn("scripts/morning_site_check.py",workflow)
        self.assertEqual(report.DAY,"2026-12-12")

    def test_public_report_reports_unmeasured_traffic_as_unavailable(self):
        feed={"generated_at":"2026-12-12T07:30:00Z","sources_warning":False,
              "items":[{"title":"Official source announcement","source":"GOV.UK",
                        "article_path":"stories/source-update-01.html"}]}
        def fake_fetch(url,max_bytes=5_000_000):
            return 200,(json.dumps(feed) if url.endswith("/data/news.json") else "<html>ok</html>")
        with patch.object(report,"fetch",side_effect=fake_fetch):
            body=report.public_report()
        self.assertIn("Currently listed source-linked briefs: **1**",body)
        self.assertIn("Live visitors, unique sessions and referrals: **unavailable**",body)
        self.assertIn("This is not a website-traffic measurement",body)
        self.assertIn("https://www.uklivebrief.co.uk/stories/source-update-01.html",body)
        self.assertNotIn("1000 visitors",body)

    def test_existing_issue_prevents_duplicate_announcement(self):
        # Only exercise the day guard via patching module datetime.
        class FakeDate:
            @staticmethod
            def now(tz=None):
                from datetime import datetime,timezone
                return datetime(2026,12,12,8,10,tzinfo=timezone.utc)
        calls=[]
        def mock_api(path,token,method="GET",payload=None):
            calls.append(method)
            return [{"title":report.TITLE}]
        with patch.object(report,"datetime",FakeDate),patch.dict("os.environ",{
            "GITHUB_REPOSITORY":"adarshrjohn3-cmd/UK-LIVE",
            "GITHUB_TOKEN":"test-token-only"},clear=True),patch.object(report,"github_api",side_effect=mock_api):
            report.main()
        self.assertEqual(calls,["GET"])

if __name__=="__main__":
    unittest.main()

"""Safety tests for paid UK Live Brief digests, with no network or real email."""
from datetime import datetime, timedelta, timezone
import os
import unittest
from unittest.mock import patch

from scripts import daily_newsletter as news

def story(**overrides):
    row = {
        "title": "Verified UK government announcement",
        "category": "UK News",
        "source": "GOV.UK",
        "url": "https://www.gov.uk/government/news/example",
        "published_at": datetime.now(timezone.utc).isoformat(),
        "article_path": "stories/example.html",
        "abstract": "This is a neutral summary drawn from the source."
    }
    row.update(overrides)
    return row

class PaidNewsDigestTests(unittest.TestCase):
    def test_fails_closed_without_secrets(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(news.settings())

    def test_rejects_unverified_or_future_dated_items(self):
        now = datetime.now(timezone.utc)
        self.assertTrue(news.valid_story(story(), now))
        self.assertFalse(news.valid_story(story(url="https://unknown.example/article"), now))
        self.assertFalse(news.valid_story(story(published_at=(now + timedelta(days=2)).isoformat()), now))
        self.assertFalse(news.valid_story(story(published_at=(now - timedelta(days=4)).isoformat()), now))

    def test_selected_topics_are_strictly_allowlisted(self):
        person = {"metadata": {"uklb_news_topics": "Immigration,Business,untrusted, Traffic"}}
        self.assertEqual(news.topics_from_metadata(person), ("Immigration", "Business", "Traffic"))
        self.assertEqual(news.topics_from_metadata({"metadata": {}}), ())

    def test_unlicensed_image_is_not_included(self):
        row = story(image_url="https://news.example/photo.jpg", image_credit="Someone",
                    image_license="CC BY 4.0",
                    image_source="https://commons.wikimedia.org/wiki/File:Example.jpg",
                    image_license_url="https://creativecommons.org/licenses/by/4.0/")
        self.assertEqual(news.photo(row), "")

    def test_paid_digest_has_original_source_and_no_external_full_text(self):
        row = story()
        title, plain, html, count = news.edition([row], "complete", (), datetime.now(news.LOCAL_TZ))
        self.assertEqual(count, 1)
        self.assertIn("https://www.gov.uk/government/news/example", html)
        self.assertIn("Original publication", html)
        self.assertIn("Verified UK government announcement", plain)
        self.assertNotIn("<script", html.lower())
        self.assertIn("UK Live Brief", title)

if __name__ == "__main__":
    unittest.main()

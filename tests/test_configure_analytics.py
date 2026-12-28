"""Run with python -m unittest discover -s tests -p test_configure_analytics.py."""

from pathlib import PurePosixPath
import unittest

from scripts.configure_analytics import configure

SOURCE = "<!doctype html><html><head><title>Example</title></head><body><main></main></body></html>"
HASH = "a" * 32
SID = "G-TEST999999"  # Test fixture only; no external requests.


class MemoryPath:
    def __init__(self, path, tree):
        self.path, self.tree = PurePosixPath(path), tree

    @property
    def name(self):
        return self.path.name

    def __eq__(self, other):
        return isinstance(other, MemoryPath) and self.path == other.path

    def __lt__(self, other):
        return self.path < other.path

    def __truediv__(self, part):
        return MemoryPath(self.path / part, self.tree)

    def rglob(self, pattern):
        return [MemoryPath(key, self.tree) for key in self.tree if key.endswith(".html")]

    def relative_to(self, other):
        return self.path.relative_to(other.path)

    def read_text(self, encoding):
        return self.tree[str(self.path)]

    def write_text(self, text, encoding):
        self.tree[str(self.path)] = text


class AnalyticsBuildTests(unittest.TestCase):
    def setUp(self):
        self.tree = {f"site/{x}": SOURCE for x in (
            "index.html", "privacy.html", "contact.html", "stories/story.html", "categories/business.html")}
        self.site = MemoryPath("site", self.tree)

    def test_disabled_artifact_is_unchanged(self):
        before = self.tree.copy()
        self.assertEqual(configure(self.site, ""), 0)
        self.assertEqual(self.tree, before)

    def test_sections_and_article_get_same_script_with_relative_path(self):
        self.assertEqual(configure(self.site, SID), len(self.tree))
        for filename, contents in self.tree.items():
            rel = "../" if filename.count("/") > 1 else ""
            self.assertEqual(contents.count(f'src="{rel}assets/analytics.js" data-measurement-id="{SID}"'), 1)
            self.assertIn(f'href="{rel}assets/analytics.css"', contents)
            self.assertNotIn("googletagmanager.com", contents)
            self.assertEqual("Optional website analytics" in contents, filename == "site/privacy.html")

    def test_metricool_and_ga_share_one_consent_script(self):
        self.assertEqual(configure(self.site, SID, HASH), len(self.tree))
        for filename, contents in self.tree.items():
            self.assertEqual(contents.count('assets/analytics.js?v=2'), 1)
            self.assertIn(f'data-measurement-id="{SID}" data-metricool-hash="{HASH}"', contents)
            self.assertNotIn('tracker.metricool.com', contents)
            self.assertEqual('Metricool says its visit tracker' in contents, filename == 'site/privacy.html')
        before = self.tree.copy()
        with self.assertRaises(ValueError):
            configure(self.site, SID, HASH)
        self.assertEqual(self.tree, before)

    def test_metricool_can_run_even_without_ga(self):
        self.assertEqual(configure(self.site, '', HASH), len(self.tree))
        for contents in self.tree.values():
            self.assertIn(f'data-metricool-hash="{HASH}"', contents)
            self.assertNotIn('data-measurement-id=', contents)

    def test_invalid_metricool_hash_fails_without_changes(self):
        before = self.tree.copy()
        with self.assertRaises(ValueError):
            configure(self.site, SID, 'invalid')
        self.assertEqual(self.tree, before)

    def test_bad_id_fails_without_changes(self):
        before = self.tree.copy()
        with self.assertRaises(ValueError):
            configure(self.site, 'not-valid"<')
        self.assertEqual(self.tree, before)

    def test_bad_html_never_partly_changes_artifact(self):
        self.tree["site/stories/zzz.html"] = "<main></main>"
        before = self.tree.copy()
        with self.assertRaises(ValueError):
            configure(self.site, SID)
        self.assertEqual(self.tree, before)


if __name__ == "__main__":
    unittest.main()

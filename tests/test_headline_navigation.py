"""Homepage headline navigation and clickable featured stories."""
from pathlib import Path
import unittest
from scripts import build_articles as news

ROOT=Path(__file__).resolve().parents[1]

class HeadlineNavigationTests(unittest.TestCase):
    def test_headlines_tab_targets_actual_headline_section(self):
        home=(ROOT/"site/index.html").read_text(encoding="utf-8")
        self.assertIn('href="./#headlines"',home)
        self.assertIn('id="headlines"',home)
        self.assertIn('<h2 id="lead-title"><a ',home)

    def test_featured_story_remains_clickable_after_feed_refresh(self):
        app=(ROOT/"site/assets/app.js").read_text(encoding="utf-8")
        self.assertIn("leadTitle.replaceChildren(leadHeadline)",app)
        self.assertIn("leadHeadline.href=localArticle(first)||first.url",app)

    def test_static_prerender_sets_real_local_headline_href(self):
        generator=(ROOT/"scripts/build_articles.py").read_text(encoding="utf-8")
        self.assertIn("""'<h2 id="lead-title"><a href="'+escape(href(lead),quote=True)+'">'""",generator)
        self.assertIn('href="../#headlines"',generator)

if __name__=="__main__":
    unittest.main()

"""Desktop/mobile newspaper edition + static headline discovery safeguards."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import build_articles as pages

ROOT=Path(__file__).resolve().parents[1]

def story(category,title,day,slug):
    return {
        "title":title,"url":"https://www.gov.uk/government/news/"+slug,
        "category":category,"published_at":day+"T10:00:00Z","source":"GOV.UK",
        "abstract":"Verified official news report describing details about "+title+". See the original government announcement for full information.",
        "official_extracts":["The department issued a detailed, verifiable announcement about the development and outlined who is affected by the new decision."],
    }

class EditionProTests(unittest.TestCase):
    def test_premium_style_across_the_site(self):
        stylesheet=(ROOT/"site/assets/edition-pro.css").read_text()
        for rule in ("@media(max-width:850px)","@media(max-width:620px)",
                     ".edition-quick-nav",".mobile-site-nav details[open]",
                     ".article-related",".article-header h1",
                     ".story-card--static","min-height:44px"):
            self.assertIn(rule,stylesheet)
        for name in ("index.html","about.html","contact.html","advertise.html",
                     "subscribe.html","privacy.html","payments.html","media-kit.html"):
            self.assertIn('assets/edition-pro.css',
                          (ROOT/"site"/name).read_text(),name)
        self.assertIn('edition-pro.css',pages.template("Test","Test","<p>Test</p>"))

    def test_mobile_quick_navigation_in_front_page_and_article_templates(self):
        homepage=(ROOT/"site/index.html").read_text()
        generated=pages.template("Test","Test","<p>Test</p>")
        for markup in (homepage,generated):
            self.assertIn('class="edition-quick-nav"',markup)
            for label in ("FRONT PAGE","IMMIGRATION","BUSINESS","TRAVEL","CULTURE"):
                self.assertIn(label,markup)

    def test_social_cards_only_use_licensed_image_paths(self):
        safe=pages.template("Report","Source verified","<p>Facts</p>",
                            social_image="https://upload.wikimedia.org/wikipedia/commons/a/a1/source.jpg")
        self.assertIn('content="summary_large_image"',safe)
        self.assertIn('property="og:image"',safe)
        self.assertIn('max-image-preview:large',safe)
        unsafe=pages.template("Report","Source verified","<p>Facts</p>",
                              social_image="https://untrusted.example/ad.jpg")
        self.assertIn('content="summary"',unsafe)
        self.assertNotIn('property="og:image"',unsafe)

    def test_prerender_is_grounded_in_actual_story_records(self):
        original=(ROOT/"site/index.html").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as temp:
            folder=Path(temp)/"site"
            folder.mkdir()
            (folder/"index.html").write_text(original,encoding="utf-8")
            news=[
                story("UK News","Verified UK source headline","2026-12-11","verified-uk-headline"),
                story("Immigration","Official UK visa announcement","2026-12-10","verified-immigration"),
                story("Business","Verified UK business announcement","2026-12-09","verified-business"),
                story("Entertainment","Verified cinema release update","2026-12-08","verified-cinema")
            ]
            with patch.object(pages,"ROOT",Path(temp)):
                pages.prerender_front_page(news)
            rendered=(folder/"index.html").read_text()
            self.assertIn('id="lead-title"><a href="stories/verified-uk-source-headline',rendered)
            self.assertIn('Verified UK source headline</a></h2>',rendered)
            self.assertNotIn("Loading the latest headline",rendered)
            self.assertIn("Official UK visa announcement",rendered)
            self.assertIn("Verified UK business announcement",rendered)
            self.assertNotIn("Verified cinema release update",rendered)
            self.assertIn("stories/verified-uk-source-headline",rendered)
            self.assertIn('class="story-card story-card--static"',rendered)
            self.assertIn('id="desk-highlights"',rendered)
            self.assertNotIn("Loading verified UK news by section",rendered)
            self.assertEqual(rendered.count('id="top-headlines"'),1)
            self.assertEqual(rendered.count('id="news-grid"'),1)
            self.assertNotIn("<script src=\"https://",rendered)

    def test_related_links_use_real_records_and_do_not_duplicate_current(self):
        news=[
            story("UK News","First official story","2026-12-11","first"),
            story("UK News","Second official story","2026-12-10","second"),
            story("Business","Third official story","2026-12-09","third")
        ]
        section=pages.related_reading(news[0],news)
        self.assertIn("Second official story",section)
        self.assertIn("Third official story",section)
        self.assertNotIn("First official story",section)
        self.assertIn('article-related',section)
        self.assertIn('../stories/',section)
        self.assertEqual(pages.related_reading(news[0],[news[0]]),"")

if __name__=="__main__":
    unittest.main()

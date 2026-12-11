"""Checks that licensed source content cannot silently lose required credit links."""
from pathlib import Path
import unittest

from scripts import build_articles as pages

ROOT=Path(__file__).resolve().parents[1]


def row(category, source, url):
    return {
        "title": "Example sourced publication",
        "category": category,
        "source": source,
        "url": url,
        "published_at": "2026-12-11T13:00:00Z",
        "brief": "Publisher supplied only a short first sentence.",
    }


class ContentRightsTests(unittest.TestCase):
    def test_film_news_explicit_source_cta_in_article_and_listing(self):
        e=row("Entertainment","Film-News.co.uk",
              "https://www.film-news.co.uk/news/UK/12345/Example")
        page=pages.article(e)
        listing=pages.category_page("Entertainment",[e])
        self.assertIn("Read the full article at Film-News.co.uk",page)
        self.assertIn("Read the full article at Film-News.co.uk",listing)
        self.assertIn(e["url"],page)
        self.assertNotIn('rel="nofollow"',page)

    def test_filmoria_story_has_followed_original_story_link(self):
        e=row("Entertainment","Filmoria",
              "https://www.filmoria.co.uk/example-movie-story/")
        page=pages.article(e)
        listing=pages.category_page("Entertainment",[e])
        self.assertIn("Read the full story at Filmoria:",page)
        self.assertIn("Read the full story at Filmoria",listing)
        self.assertIn(e["url"],page)
        self.assertNotIn('rel="nofollow"',page)
        self.assertNotIn('rel="sponsored"',page)

    def test_tfl_credit_on_article_and_category(self):
        e=row("Traffic","Transport for London",
              "https://tfl.gov.uk/traffic/status/")
        self.assertIn("Powered by TfL Open Data",pages.article(e))
        self.assertIn("Powered by TfL Open Data",pages.category_page("Traffic",[e]))

    def test_commons_attribution_on_thumbnail_and_article(self):
        e=row("UK News","GOV.UK",
              "https://www.gov.uk/government/news/example")
        # This must qualify as a full reported article to create a thumbnail.
        e["abstract"]="An official government department has released a detailed public announcement with substantive background and verified dates."
        e["official_extracts"]=["The department published a substantive statement explaining the specific policy and the timetable for its implementation after its consultation."]
        self.assertTrue(pages.editorial_ready(e))
        e.update({"image_url":"https://upload.wikimedia.org/wikipedia/commons/a/a1/image.jpg",
                  "image_source":"https://commons.wikimedia.org/wiki/File:Image.jpg",
                  "image_credit":"Example Photographer",
                  "image_license":"CC BY-SA 4.0"})
        article=pages.article(e)
        category=pages.category_page("UK News",[e])
        for html in (article,category):
            self.assertIn("Example Photographer",html)
            self.assertIn("CC BY-SA 4.0",html)
            self.assertIn(e["image_source"],html)

    def test_rights_page_and_front_page_link(self):
        policy=(ROOT/"site/sources.html").read_text(encoding="utf-8")
        front=(ROOT/"site/index.html").read_text(encoding="utf-8")
        for term in ("Powered by TfL Open Data","Open Government Licence",
                     "Film-News.co.uk","Filmoria","Wikimedia Commons"):
            self.assertIn(term,policy)
        self.assertIn('href="sources.html"',front)


if __name__=="__main__":
    unittest.main()

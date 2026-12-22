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
    def test_restricted_entertainment_feeds_are_withheld(self):
        for publisher,url in (("Film-News.co.uk","https://www.film-news.co.uk/news/UK/12345/Example"),
                              ("Filmoria","https://www.filmoria.co.uk/example-movie-story/")):
            e=row("Entertainment",publisher,url)
            self.assertTrue(pages.restricted_publisher(e))
            page=pages.article(e)
            listing=pages.category_page("Entertainment",[e])
            self.assertIn("Publication withheld",page)
            self.assertNotIn(e["brief"],page)
            self.assertNotIn(url,listing)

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
        from scripts.photo_rights import registered_photo
        e.update(registered_photo("Royal_Courts_of_Justice_exterior_-_05.jpg"))
        article=pages.article(e)
        category=pages.category_page("UK News",[e])
        for html in (article,category):
            self.assertIn("The wub",html)
            self.assertIn("CC BY-SA 4.0",html)
            self.assertIn(e["image_source"],html)
            self.assertIn(e["image_license_url"],html)

    def test_rights_page_and_front_page_link(self):
        policy=(ROOT/"site/sources.html").read_text(encoding="utf-8")
        front=(ROOT/"site/index.html").read_text(encoding="utf-8")
        for term in ("Powered by TfL Open Data","Open Government Licence",
                     "Film-News.co.uk","Filmoria","Wikimedia Commons"):
            self.assertIn(term,policy)
        self.assertIn('href="sources.html"',front)


if __name__=="__main__":
    unittest.main()


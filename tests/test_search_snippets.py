"""SEO regression tests: accurate titles, descriptions and news categories.

No external calls, competitor copying, or claims about ranking/revenue.
"""
from pathlib import Path
from html import escape
import re
import unittest
from scripts import build_articles as pages

ROOT=Path(__file__).resolve().parents[1]

class SearchSnippets(unittest.TestCase):
    def test_all_category_descriptions_unique_and_concise(self):
        expected=set(pages.TOPICS)
        self.assertEqual(set(pages.CATEGORY_DESCRIPTIONS),expected)
        self.assertEqual(set(pages.CATEGORY_HEADINGS),expected)
        self.assertEqual(set(pages.CATEGORY_INTROS),expected)
        self.assertEqual(len(set(pages.CATEGORY_DESCRIPTIONS.values())),len(expected))
        for category,description in pages.CATEGORY_DESCRIPTIONS.items():
            with self.subTest(category=category):
                self.assertGreaterEqual(len(description),80)
                self.assertLessEqual(len(description),155)
                self.assertNotIn("bbc",description.lower())

    def test_generated_category_page_has_relevant_title_and_intro(self):
        for category in pages.TOPICS:
            with self.subTest(category=category):
                page=pages.category_page(category,[])
                self.assertIn(escape(pages.CATEGORY_DESCRIPTIONS[category]),page)
                self.assertIn(pages.CATEGORY_HEADINGS[category],page)
                self.assertIn(escape(pages.CATEGORY_INTROS[category]),page)
                self.assertIn('<link rel="canonical"',page)
                self.assertIn('<h1>',page)
                self.assertNotIn('latest uk daily news news',page.lower())

    def test_traffic_browser_title_shorter_but_heading_retains_facts(self):
        full="London traffic: [A104] BALLS POND ROAD (E8 ,N1 ) (Hackney,Islington) — Works"
        short=pages.seo_browser_title(full)
        self.assertLessEqual(len(short+" | UK Live Brief"),60)
        self.assertIn("Balls Pond Road",short)
        self.assertNotIn("Hackney",short)
        self.assertNotIn("E8",short)
        doc=pages.template(full,"Transport for London reports temporary works.",'<h1>'+full+'</h1>')
        self.assertIn('<title>'+short+' | UK Live Brief</title>',doc)
        self.assertIn('<h1>'+full+'</h1>',doc)

    def test_long_similar_news_titles_remain_unique_and_short(self):
        first="Platform for change: Great Western Railway moves into public ownership"
        second="Platform for change: Great Western Railway moves into public ownership with a new rail commitment"
        a,b=pages.seo_browser_title(first),pages.seo_browser_title(second)
        self.assertNotEqual(a,b)
        self.assertLessEqual(len(a+" | UK Live Brief"),60)
        self.assertLessEqual(len(b+" | UK Live Brief"),60)
        self.assertIn("Railway",a+" "+first)

    def test_homepage_uses_relevant_news_terms_not_bbc_brand_terms(self):
        homepage=(ROOT/"site/index.html").read_text(encoding="utf-8")
        self.assertIn('UK Live Brief | UK News Today, Weather &amp; Immigration',homepage)
        self.assertIn('>Latest UK news.<',homepage)
        self.assertIn('categories/immigration.html',homepage)
        self.assertIn('categories/business.html',homepage)
        self.assertNotIn('bbc football',homepage.lower())
        meta=re.search(r'<meta name="description" content="([^"]+)"',homepage)
        self.assertIsNotNone(meta)
        self.assertLessEqual(len(meta.group(1)),160)

if __name__=="__main__":
    unittest.main()

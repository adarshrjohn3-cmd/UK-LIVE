"""Broadsheet design must not remove working news controls or indexing metadata."""
from pathlib import Path
import re
import unittest

from scripts import build_articles as generator

ROOT=Path(__file__).resolve().parents[1]

class NewspaperTheme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html=(ROOT/"site/index.html").read_text(encoding="utf-8")
        cls.css=(ROOT/"site/assets/newspaper.css").read_text(encoding="utf-8")

    def test_homepage_has_broadsheet_masthead_and_styling(self):
        self.assertIn('class="newspaper-edition"',self.html)
        self.assertIn('assets/newspaper.css',self.html)
        self.assertIn('wordmark--newspaper',self.html)
        self.assertIn('newspaper-wordmark__name',self.html)
        self.assertIn('UK LIVE BRIEF',self.html)
        self.assertIn('Independent digital newspaper',self.html)
        self.assertIn('Playfair+Display',self.html)

    def test_existing_news_controls_remain_usable(self):
        for marker in ('id="current-date"','id="lead-story"','id="lead-title"',
                       'id="lead-link"','id="top-headlines"','id="news-grid"',
                       'id="news-search"','id="latest"','id="load-more"',
                       'id="today-rule-cards"','id="feed-status"'):
            with self.subTest(marker=marker):self.assertIn(marker,self.html)
        self.assertIn('assets/app.js',self.html)

    def test_article_and_category_templates_use_same_style(self):
        article=generator.template("Verified update","Test of original sources.","<p>Example</p>")
        category=generator.category_page("Immigration",[])
        for page in (article,category):
            self.assertIn('newspaper-edition',page)
            self.assertIn('../assets/newspaper.css',page)
            self.assertIn('newspaper-wordmark__name',page)
            self.assertIn('rel="canonical"',page) if page is category else None

    def test_dynamic_desks_use_verifiable_news_and_work_on_mobile(self):
        app=(ROOT/"site/assets/app.js").read_text(encoding="utf-8")
        self.assertIn('id="news-desks"',self.html)
        self.assertIn('id="desk-highlights"',self.html)
        self.assertIn('function renderDeskHighlights(items)',app)
        self.assertIn('renderDeskHighlights(editionItems)',app)
        self.assertIn('localArticle(story)',app)
        self.assertIn('readableDate(story.published_at)',app)
        self.assertIn('story.source',app)
        self.assertIn('.newspaper-desks__grid',self.css)
        self.assertIn('repeat(4,minmax(0,1fr))',self.css)

    def test_mobile_readability_and_reduced_motion(self):
        self.assertIn('@media(max-width:850px)',self.css)
        self.assertIn('@media(max-width:620px)',self.css)
        self.assertIn('prefers-reduced-motion',self.css)
        self.assertIn('.story-card:hover',self.css)
        self.assertNotIn('display:none!important',self.css.lower())

if __name__=="__main__":unittest.main()

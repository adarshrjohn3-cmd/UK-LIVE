"""Regression tests for the source-fed latest UK news swipe carousel."""
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
HOME=(ROOT/"site/index.html").read_text(encoding="utf8")
APP=(ROOT/"site/assets/app.js").read_text(encoding="utf8")
CAROUSEL=(ROOT/"site/assets/latest-carousel.js").read_text(encoding="utf8")
STYLES=(ROOT/"site/assets/latest-carousel.css").read_text(encoding="utf8")
PICTURE=(ROOT/"site/assets/editorial/uklb-latest-news.svg").read_text(encoding="utf8")

class CarouselTests(unittest.TestCase):
    def test_home_links_carousel_assets_and_controls(self):
        for needle in (
            'id="latest-carousel"','id="latest-carousel-track"',
            'id="latest-carousel-prev"','id="latest-carousel-next"',
            'id="latest-carousel-pause"','id="latest-carousel-counter"',
            'assets/latest-carousel.css','assets/latest-carousel.js',
        ):
            self.assertIn(needle,HOME)
    def test_source_linked_slides_and_auto_swipe(self):
        self.assertIn("uklb:feed-updated",APP)
        self.assertIn("uklb:feed-updated",CAROUSEL)
        self.assertIn("const delay=3000;",CAROUSEL)
        self.assertIn("trendingSearches",CAROUSEL)
        self.assertIn("Google Trends · United Kingdom",CAROUSEL)
        self.assertIn("UK SEARCH TREND",CAROUSEL)
        self.assertIn("Search activity does not verify",CAROUSEL)
        self.assertIn("categories/trending.html",CAROUSEL)
        self.assertIn("trendingSearches:Array.isArray(feed.trending_searches)",APP)
        self.assertIn("Trending <em>now.</em>",HOME)
        self.assertIn("3 seconds",HOME)
        self.assertIn("touch-action:auto",STYLES)
        self.assertIn("window.setInterval",CAROUSEL)
        # Entire slide is one native internal link: no nested anchors,
        # script-driven redirects or accidental external publisher navigation.
        self.assertIn("const card=el('a','latest-carousel__slide')",CAROUSEL)
        self.assertIn("card.href=item.article_path",CAROUSEL)
        self.assertIn("card.append(picture,body)",CAROUSEL)
        self.assertNotIn("const picture=el('a','latest-carousel__media')",CAROUSEL)
        self.assertIn("Swipe every 3 seconds",HOME)
        self.assertIn('class="lead-side"',HOME)
        self.assertLess(HOME.index('id="latest-carousel"'),HOME.index('id="headlines"'))
        self.assertIn('id="latest-carousel-photo-credit"',HOME)
        self.assertIn(".newspaper-edition .lead-layout>.lead-side",STYLES)
        self.assertIn("height:355px",STYLES)
        self.assertIn(".latest-carousel__media:after",STYLES)
        self.assertIn(".latest-carousel__slide:focus-visible",STYLES)
        self.assertIn("scroll-snap-type:x mandatory",STYLES)
        self.assertIn("prefers-reduced-motion: reduce",CAROUSEL)
        self.assertIn("document.hidden",CAROUSEL)
        self.assertIn("item.editorial_ready===true",CAROUSEL)
        self.assertIn("item.article_path",CAROUSEL)
        self.assertIn("assets/editorial/",CAROUSEL)
        self.assertIn("not a photograph of this news event",CAROUSEL)
        self.assertIn("image_local",CAROUSEL)
        self.assertIn("image_credit",CAROUSEL)
        self.assertIn("image_license",CAROUSEL)
        self.assertIn("commons.wikimedia.org",CAROUSEL)
        self.assertIn("latest-carousel-photo-credit",CAROUSEL)
        self.assertIn("UK_TRENDS_PHOTO",CAROUSEL)
    def test_original_picture_is_illustrative(self):
        self.assertIn("<svg",PICTURE)
        self.assertIn("Not a photograph of a reported event",PICTURE)
        self.assertIn("UK LIVE BRIEF",PICTURE)
        self.assertNotIn("upload.wikimedia.org",PICTURE)

if __name__=="__main__":
    unittest.main()

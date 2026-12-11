"""Editorial quality gates: news must read as news, not a filled-in worksheet."""
from pathlib import Path
import unittest

from scripts import build_articles as news

ROOT=Path(__file__).resolve().parents[1]

def report(category="UK News"):
    return {
        "title":"Government publishes a substantial public announcement",
        "url":"https://www.gov.uk/government/news/substantial-public-announcement",
        "category":category,
        "source":"GOV.UK / Department for Transport",
        "published_at":"2026-12-11T10:00:00Z",
        "abstract":"An official government announcement explains specific changes for passengers and operators, including when key decisions were taken.",
        "official_extracts":[
            "The Department for Transport says the new arrangements will be introduced across specified routes, following a review with local transport authorities.",
            "Operators were contacted ahead of the announcement and asked to make relevant service information available for passengers before the changes take place."
        ],
    }

def archive_notice():
    return {
        "title":"PSV notices and proceedings for the north east of England",
        "url":"https://www.gov.uk/guidance/notices-and-proceedings-for-the-north-east-of-england",
        "source":"GOV.UK",
        "category":"UK News",
        "published_at":"2026-12-11T08:00:00Z",
        "abstract":"Notice of bus and coach operator licence applications to, and decisions made by, the Traffic Commissioner for the north east of England.",
        "official_extracts":[
            "The metropolitan boroughs within South Yorkshire, Tyne and Wear and West Yorkshire.",
            "The counties of Durham, Northumberland, Nottinghamshire and North Yorkshire.",
            "The districts of Darlington, East Riding of Yorkshire, Hartlepool, Kingston upon Hull, Middlesbrough, North Lincolnshire, North East Lincolnshire, Nottingham, Redcar and Cleveland, Stockton-on-Tees and York."
        ]
    }

class EditorialQuality(unittest.TestCase):
    def test_regional_register_is_not_headline_news(self):
        notice=archive_notice()
        self.assertFalse(news.editorial_ready(notice))
        for p in notice["official_extracts"]:
            self.assertFalse(news._informative_source_paragraph(p))
        html=news.article(notice,[report()])
        self.assertIn('name="robots" content="noindex,follow"',html)
        self.assertNotIn('"@type":"Article"',html)
        self.assertNotIn("<h2>In brief</h2>",html)
        self.assertNotIn("<h2>What is confirmed?</h2>",html)
        self.assertNotIn("The metropolitan boroughs within",html)
        self.assertIn("official, regularly updated notices and decisions register",html)

    def test_detailed_source_becomes_readable_article(self):
        item=report("UK News")
        self.assertTrue(news.editorial_ready(item))
        html=news.article(item)
        self.assertIn('name="robots" content="index,follow,max-image-preview:large"',html)
        self.assertIn('"@type":"Article"',html)
        self.assertIn("the new arrangements will be introduced",html)
        self.assertIn("Operators were contacted ahead",html)
        self.assertIn("UK Live Brief editorial desk",html)
        self.assertNotIn("What it means for readers",html)
        self.assertNotIn("What is confirmed?",html)
        self.assertNotIn("Short attributed GOV.UK extracts",html)
        self.assertNotIn("UK LIVE BRIEF / VISUAL GUIDE",html)
        self.assertNotIn('datePublished',html) # Source date is not a fabricated original publishing date.

    def test_quality_filtered_sitemap_and_category_page(self):
        good,bad=report(),archive_notice()
        page=news.category_page("UK News",[good,bad])
        self.assertIn("SOURCE-VERIFIED IN-DEPTH REPORTS",page)
        self.assertIn("Official publications, notices &amp; source updates",page)
        self.assertIn("original rather than",page)
        self.assertIn("substantial public announcement",page)
        self.assertIn("PSV notices and proceedings",page)
        sitemap=news.sitemap([good,bad])
        self.assertIn(news.BASE+"stories/"+news.slug(good)+".html",sitemap)
        self.assertNotIn(news.BASE+"stories/"+news.slug(bad)+".html",sitemap)

    def test_no_narrative_about_unverified_rights_or_deadlines(self):
        uncertain=report("Immigration")
        uncertain["title"]="Policy consultation opens"
        uncertain.pop("official_extracts")
        self.assertFalse(news.editorial_ready(uncertain))
        html=news.article(uncertain)
        self.assertNotIn("the rules will take effect",html.lower())
        self.assertNotIn("effective from",html.lower())
        self.assertIn("noindex,follow",html)

    def test_informative_paragraphs_reject_boilerplate_not_newsworthy_data(self):
        self.assertFalse(news._informative_source_paragraph(
            "The counties of Durham, Northumberland, Nottinghamshire and North Yorkshire."))
        self.assertFalse(news._informative_source_paragraph(
            "The metropolitan boroughs within South Yorkshire, Tyne and Wear and West Yorkshire."))
        self.assertTrue(news._informative_source_paragraph(
            "The department confirmed that funding would cover a further twelve local areas, with support available through an official application process."))

if __name__=="__main__":unittest.main()

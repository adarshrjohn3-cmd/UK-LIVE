"""Regressions for UK Live Brief's honest, zero-spend advertiser enquiry route."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = (ROOT / "site/index.html").read_text(encoding="utf-8")
ADVERTISE = (ROOT / "site/advertise.html").read_text(encoding="utf-8")
STYLE = (ROOT / "site/assets/monetization.css").read_text(encoding="utf-8")
FORM = (ROOT / "site/assets/advertise.js").read_text(encoding="utf-8")


class AdvertisingConversionTests(unittest.TestCase):
    def test_early_homepage_advertiser_entry(self):
        self.assertIn('href="advertise.html#request-quote">ADVERTISE WITH US', HOME)
        self.assertIn('id="home-advertiser-title"', HOME)
        self.assertIn('href="advertise.html#request-quote">REQUEST AN ADVERTISING QUOTE', HOME)
        self.assertIn('href="media-kit.html">VIEW PRICES &amp; MEDIA KIT', HOME)
        self.assertLess(HOME.index('id="home-advertiser-title"'), HOME.index('class="publication-share"'))
        self.assertIn('from <strong>£9 for 7 days</strong>', HOME)

    def test_no_false_earnings_or_impressions_promises(self):
        self.assertIn('no guaranteed impressions, enquiries or sales', HOME)
        self.assertIn('Clearly labelled adverts', HOME)
        self.assertIn('no views, clicks, leads or sales are guaranteed', ADVERTISE)
        self.assertIn('No card payment is taken', ADVERTISE)
        self.assertIn('mailto:adarshrjohn3@gmail.com?', ADVERTISE)
        self.assertIn('ad-enquiry__direct', ADVERTISE)
        self.assertIn('window.location.href=url;', FORM)

    def test_mobile_responsiveness_and_stylesheet_versioning(self):
        self.assertIn('href="assets/monetization.css?v=20261214-revenue"', HOME)
        self.assertIn('.newspaper-edition .home-advertiser-invite', STYLE)
        self.assertIn('@media(max-width:780px)', STYLE)


if __name__ == "__main__":
    unittest.main()

"""Revenue launch checks: visible prices, no imaginary audience, no live charge without fulfilment."""
from pathlib import Path
import unittest

from scripts import stripe_checkout_gate as gate
from scripts import build_articles as pages

ROOT=Path(__file__).resolve().parents[1]

class RevenueLaunch(unittest.TestCase):
    def test_checkout_source_survives_public_sanitising(self):
        self.assertEqual(gate.NEWS_SOURCE,ROOT/"config/newsletter-payment-links.json")
        self.assertNotEqual(gate.NEWS_SOURCE,gate.NEWS)
        self.assertTrue(gate.NEWS_SOURCE.exists())
        self.assertFalse(gate.read(gate.NEWS_SOURCE).get("launch_ready"))
        self.assertFalse(gate.read(gate.NEWS_SOURCE).get("email_delivery_ready"))
        self.assertFalse(gate.read(gate.NEWS_SOURCE).get("topic_management_ready"))

    def test_public_media_kit_consistent_with_authorised_ad_prices(self):
        html=(ROOT/"site/media-kit.html").read_text(encoding="utf-8")
        for label in ("Category","Homepage","article-page"):
            self.assertIn(label.lower(),html.lower())
        for price in ("£9","£15","£19","£25","£39","£49"):
            self.assertIn(price,html)
        for marker in ("No exclusivity","not offer","Advert","not yet publish independently validated readership figures"):
            self.assertIn(marker.lower(),html.lower())
        self.assertIn("media-kit.html",pages.sitemap([]))
        self.assertIn('rel="canonical"',html)
        self.assertIn("mailto:adarshrjohn3@gmail.com",html)

    def test_paid_fulfilment_requires_explicit_activation(self):
        yml=(ROOT/".github/workflows/paid-fulfilment.yml").read_text(encoding="utf-8")
        for flag in ("UKLB_AD_FULFILMENT_READY","UKLB_NEWS_FULFILMENT_READY",
                     "UKLB_CUSTOMER_PORTAL_READY","UKLB_TOPICS_TESTED",
                     "UKLB_EMAIL_TESTED","UKLB_TAX_AND_TERMS_REVIEWED"):
            self.assertIn("vars."+flag+" == 'true'",yml)
        self.assertIn("secrets.UKLB_STRIPE_SECRET_KEY",yml)
        self.assertIn("scripts/sponsor_mailer.py",yml)
        self.assertIn("scripts/daily_newsletter.py",yml)
        self.assertIn("cancel-in-progress: false",yml)

if __name__=="__main__":
    unittest.main()

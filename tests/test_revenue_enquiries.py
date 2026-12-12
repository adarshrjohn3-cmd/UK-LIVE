"""Advertiser enquiry slots sell space without fake traffic or unverified checkout."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from scripts import monetize_build as ads


class RevenueEnquiriesTests(unittest.TestCase):
    def test_rate_led_links_are_clear_and_preselected(self):
        self.assertIn("£9",ads.house_ad_html("category","Immigration"))
        self.assertIn("category=Immigration",ads.house_ad_html("category","Immigration"))
        self.assertIn("placement=category",ads.house_ad_html("category","Immigration"))
        self.assertIn("£15",ads.house_ad_html("home"))
        self.assertIn("£19",ads.house_ad_html("article"))
        for k in ("home","category","article"):
            html=ads.house_ad_html(k)
            self.assertIn("ADVERTISING SPACE AVAILABLE",html)
            self.assertNotIn("PAID SPONSORSHIP",html)
            self.assertNotIn("buy.stripe.com",html)

    def test_empty_inventory_promoted_on_all_major_news_surfaces(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"categories").mkdir()
            (root/"stories").mkdir()
            (root/"index.html").write_text('<section class="today-rules-section">',encoding="utf-8")
            (root/"categories"/"business.html").write_text(
                '<section class="container category-results">',encoding="utf-8")
            (root/"stories"/"example.html").write_text('<main>Story</main>',encoding="utf-8")
            with patch.object(ads,"SITE",root):
                ads.install_sponsors([])
            home=(root/"index.html").read_text(encoding="utf-8")
            category=(root/"categories"/"business.html").read_text(encoding="utf-8")
            story=(root/"stories"/"example.html").read_text(encoding="utf-8")
            self.assertIn("placement=home",home)
            self.assertIn("placement=category",category)
            self.assertIn("category=Business",category)
            self.assertIn("placement=articles",story)
            self.assertNotIn("buy.stripe.com",home+category+story)

    def test_paid_inventory_displaces_house_placeholder(self):
        approved={"placement":"home","category":None,"id":"example-ad",
                  "name":"Example Retailer","headline":"Local retailer",
                  "description":"Neighbourhood shop","url":"https://example.org/"}
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/"categories").mkdir();(root/"stories").mkdir()
            (root/"index.html").write_text('<section class="today-rules-section">',encoding="utf-8")
            (root/"categories"/"business.html").write_text(
                '<section class="container category-results">',encoding="utf-8")
            (root/"stories"/"sample.html").write_text("</main>",encoding="utf-8")
            with patch.object(ads,"SITE",root):
                ads.install_sponsors([approved])
            home=(root/"index.html").read_text(encoding="utf-8")
            self.assertIn("PAID SPONSORSHIP",home)
            self.assertNotIn("ADVERTISING SPACE AVAILABLE",home)
            self.assertIn("ADVERTISING SPACE AVAILABLE",
                          (root/"stories"/"sample.html").read_text(encoding="utf-8"))


if __name__=="__main__":
    unittest.main()

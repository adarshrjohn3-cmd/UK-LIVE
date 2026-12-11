"""Pure local tests for payment activation safety: never contact Stripe or customers."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import stripe_checkout_gate as gate


def source_config(active=True):
    return {
        "launch_ready":active,
        "email_delivery_ready":active,
        "topic_management_ready":active,
        "plans":{
            "personalised":{
                "active":active,"url":"https://buy.stripe.com/demoPersonal",
                "stripe_link_id":"plink_aaaaaaaaa"
            },
            "complete":{
                "active":active,"url":"https://buy.stripe.com/demoComplete",
                "stripe_link_id":"plink_bbbbbbbbb"
            }
        }
    }


class PaymentActivationTests(unittest.TestCase):
    def test_secure_url_validation(self):
        self.assertTrue(gate.strict_url("https://buy.stripe.com/test1234567"))
        for u in (
            "https://not-stripe.com/pay/123456789",
            "http://buy.stripe.com/test1234567",
            "https://buy.stripe.com.evil.test/pay/abcdefghi",
            "https://malicious@buy.stripe.com/test1234567",
            "https://buy.stripe.com/test1234567?ref=impersonated",
            "https://buy.stripe.com/",
            "",
        ):
            self.assertFalse(gate.strict_url(u),u)

    def test_inactive_without_secrets_even_if_link_config_claims_ready(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in ("site/data","config"):
                (root/name).mkdir(parents=True)
            (root/"config/newsletter-payment-links.json").write_text(json.dumps(source_config()))
            (root/"site/data/newsletter-links.json").write_text('{"launch_ready":true,"plans":{}}')
            (root/"config/payment-links.json").write_text(json.dumps({"links":[{
                "package":"category","days":7,"active":True,
                "url":"https://buy.stripe.com/demoAdvertising",
                "stripe_link_id":"plink_ccccccccc"
            }]}))
            (root/"site/data/payment-links.json").write_text('{"links":[{"active":true}]}')
            with (patch.object(gate,"NEWS",root/"site/data/newsletter-links.json"),
                  patch.object(gate,"NEWS_SOURCE",root/"config/newsletter-payment-links.json"),
                  patch.object(gate,"ADS",root/"site/data/payment-links.json"),
                  patch.object(gate,"AD_SOURCE",root/"config/payment-links.json"),
                  patch.dict(os.environ,{},clear=True)):
                gate.main()
            n=json.loads((root/"site/data/newsletter-links.json").read_text())
            a=json.loads((root/"site/data/payment-links.json").read_text())
            self.assertFalse(n["launch_ready"])
            self.assertFalse(n["email_delivery_ready"])
            self.assertFalse(n["topic_management_ready"])
            self.assertFalse(n["plans"]["complete"]["active"])
            self.assertIsNone(n["plans"]["complete"]["url"])
            self.assertEqual(a,{"links":[]})
            unchanged=json.loads((root/"config/newsletter-payment-links.json").read_text())
            self.assertTrue(unchanged["launch_ready"],"A sanitized public build must not reset configuration")
            self.assertTrue(unchanged["plans"]["complete"]["active"])
            self.assertNotEqual(unchanged,n,"Public output must be sanitized separately")

    def test_monthly_price_requires_one_correct_recurring_price_and_merchant_url(self):
        merchant_link={
            "id":"plink_aaaaaaaaa","active":True,"url":"https://buy.stripe.com/test1234567"
        }
        month_item={
            "data":[{"quantity":1,"price":{"active":True,"currency":"gbp","unit_amount":299,
                                           "recurring":{"interval":"month","interval_count":1}}}],
            "has_more":False
        }
        with patch.object(gate,"request",side_effect=[merchant_link,month_item]):
            self.assertTrue(gate.verify_link("key","plink_aaaaaaaaa",
                                            "https://buy.stripe.com/test1234567",299,True))
        with patch.object(gate,"request",side_effect=[merchant_link,month_item]):
            self.assertFalse(gate.verify_link("key","plink_aaaaaaaaa",
                                             "https://buy.stripe.com/test1234567",399,True))
        with patch.object(gate,"request",side_effect=[merchant_link,month_item]):
            self.assertFalse(gate.verify_link("key","plink_aaaaaaaaa",
                                             "https://buy.stripe.com/test1234567",299,False))

    def test_payouts_must_be_enabled_on_gb_merchant(self):
        good={"id":gate.MERCHANT,"charges_enabled":True,
              "payouts_enabled":True,"details_submitted":True,"country":"GB"}
        with patch.object(gate,"request",return_value=good):
            self.assertTrue(gate.check_merchant("read_only_key"))
        with patch.object(gate,"request",return_value={**good,"payouts_enabled":False}):
            self.assertFalse(gate.check_merchant("read_only_key"))
        with patch.object(gate,"request",return_value={**good,"id":"acct_wrong"}):
            self.assertFalse(gate.check_merchant("read_only_key"))

    def test_portal_login_must_be_real_stripe_host(self):
        self.assertTrue(gate.valid_portal("https://billing.stripe.com/p/login/test1234567"))
        self.assertFalse(gate.valid_portal("https://stripe-billing.test/p/login/test1234567"))
        self.assertFalse(gate.valid_portal("https://billing.stripe.com.evil.test/p/login/test1234567"))

    def test_oneoff_price_rejects_recurring_charge(self):
        m={"id":"plink_aaaaaaaaa","active":True,"url":"https://buy.stripe.com/test1234567"}
        p={"data":[{"quantity":1,"price":{"active":True,"currency":"gbp","unit_amount":900,
                                            "recurring":{"interval":"month"}}}],"has_more":False}
        with patch.object(gate,"request",side_effect=[m,p]):
            self.assertFalse(gate.verify_link("key","plink_aaaaaaaaa",
                                             "https://buy.stripe.com/test1234567",900,False))

if __name__=="__main__":
    unittest.main()

"""A safe payment preflight must never expose keys or activate checkout."""
import os
import unittest
from unittest.mock import patch

from scripts import payment_preflight as preflight
from scripts import stripe_checkout_gate as gate

class PaymentPreflightTests(unittest.TestCase):
    def test_empty_environment_reports_all_blockers_without_network(self):
        with patch.dict(os.environ,{},clear=True):
            with patch.object(gate,"request",side_effect=AssertionError("No API calls without a live key")):
                rows=preflight.audit()
        self.assertTrue(rows)
        self.assertFalse(any(r["ok"] for r in rows))
        self.assertEqual(len([r for r in rows if r["check"].startswith("Advertising ")]),6)
        self.assertEqual(len([r for r in rows if r["check"].startswith("Newsletter ")]),4) # two plans, launch and delivery switches
        self.assertIn("customer billing portal",[r["check"] for r in rows if "billing portal" in r["check"]][0])
        self.assertFalse(any("sk_live_" in r["detail"] or "rk_live_" in r["detail"] for r in rows))

    def test_merchants_are_not_assumed_verified_just_because_email_says_approved(self):
        with patch.dict(os.environ,{"UKLB_STRIPE_VERIFY_KEY":"rk_live_some_test_only_value"},clear=True):
            with patch.object(gate,"check_merchant",return_value=False):
                rows=preflight.audit()
        merchant=next(r for r in rows if r["check"]=="Stripe merchant API verification")
        self.assertFalse(merchant["ok"])

    def test_payment_inquiry_gate_remains_closed_without_real_links(self):
        with patch.dict(os.environ,{},clear=True):
            summary=preflight.main()
        self.assertFalse(all(x["ok"] for x in summary))

if __name__=="__main__":
    unittest.main()

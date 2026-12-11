"""Payment email regression tests: no SMTP calls without credentials; no lost orders."""
import os
import unittest
from unittest.mock import patch
from scripts import sponsor_mailer as mailer

def record(n):
    return {"id":"cs_live_"+str(n).zfill(10),"payment_link":"plink_correct00001",
            "status":"complete","payment_status":"paid",
            "amount_total":900,"currency":"gbp",
            "customer_details":{"email":"example@example.org"}}

class SponsorMailerTests(unittest.TestCase):
    def test_dormant_until_live_payment_and_sending_credentials_exist(self):
        with patch.dict(os.environ,{},clear=True):
            self.assertIsNone(mailer.required_settings())

    def test_checkout_scan_fetches_all_pages_not_just_first_100(self):
        a=[record(n) for n in range(1,101)]
        b=[record(n) for n in range(101,103)]
        with patch.object(mailer,"api",side_effect=[
            {"data":a,"has_more":True},
            {"data":b,"has_more":False}
        ]) as api:
            result=list(mailer.sessions("private_test_key","plink_correct00001"))
            self.assertEqual(len(result),102)
            self.assertIn("starting_after=cs_live_0000000100",api.call_args_list[1].args[2])
            self.assertEqual(result[-1]["id"],"cs_live_0000000102")

    def test_rejects_duplicate_or_invalid_pagination(self):
        with patch.object(mailer,"api",side_effect=[
            {"data":[record(1)],"has_more":True},
            {"data":[record(1)],"has_more":False},
        ]):
            with self.assertRaisesRegex(RuntimeError,"duplicate"):
                list(mailer.sessions("secret","plink_correct00001"))
        with patch.object(mailer,"api",return_value={"data":[],"has_more":True}):
            with self.assertRaisesRegex(RuntimeError,"cannot advance"):
                list(mailer.sessions("secret","plink_correct00001"))

    def test_follow_up_email_requires_verified_payment_and_promises_no_favourable_story(self):
        msg=mailer.material_email("booking-aabbccddee00","category",7)
        self.assertIn("verified the payment with Stripe",msg)
        self.assertIn("booking-aabbccddee00",msg)
        self.assertIn("7 days",msg)
        self.assertIn("Payment does not buy a favourable news story",msg)

if __name__=="__main__":unittest.main()

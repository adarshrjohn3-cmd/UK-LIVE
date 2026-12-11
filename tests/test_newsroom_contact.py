"""Publication contact links must open private email and match privacy notice."""
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]

class NewsroomContact(unittest.TestCase):
    def test_newsroom_contact_is_email_first_and_clear_about_sensitivity(self):
        page=(ROOT/"site/contact.html").read_text(encoding="utf-8")
        self.assertIn('subject=UK%20Live%20Brief%20News%20Tip%20or%20Correction',page)
        self.assertIn('subject=UK%20Live%20Brief%20Advertising%20Enquiry',page)
        self.assertIn('subject=UK%20Live%20Brief%20General%20Enquiry',page)
        self.assertEqual(page.count('href="mailto:adarshrjohn3@gmail.com?subject='),3)
        self.assertNotIn('issues/new?template=',page)
        self.assertNotIn('OPEN PUBLIC MESSAGE',page)
        self.assertIn('not guaranteed to be end-to-end encrypted',page)
        self.assertIn('newsroom',page.lower())

    def test_privacy_policy_matches_email_enquiries(self):
        notice=(ROOT/"site/privacy.html").read_text(encoding="utf-8")
        self.assertIn('Newsroom email enquiries',notice)
        self.assertIn('email application',notice)
        self.assertNotIn('Public newsroom submissions',notice)
        self.assertNotIn('public GitHub Issues',notice)

if __name__=="__main__":
    unittest.main()

# Private daily readership reports

The code and reporting are **off** by default. The production build does not add tracking or analytics consent UI unless the public `GA4_MEASUREMENT_ID` Actions variable is configured. This page contains no credentials.

## Before enabling

1. Confirm that the public custom domain loads over HTTPS and GitHub Pages **Enforce HTTPS** is on. The script will not report HTTP or GitHub preview traffic.
2. In an authorised [Google Analytics](https://analytics.google.com/) account, create or confirm a dedicated GA4 property and web stream for UK Live Brief. Use **United Kingdom** as the reporting time zone and https://www.uklivebrief.co.uk/ as the stream URL. Save the **Measurement ID** that starts with G-, not the numeric property or stream ID. See [Google's setup steps](https://support.google.com/analytics/answer/14183469?hl=en-GB).
3. In the web stream turn off **Enhanced measurement** (the site sends only the manual page-view event and does not collect site search terms or form interactions). Keep Google Signals, ads personalisation, Google Ads links, cross-domain tracking, and connected destinations off. Keep Google user-provided data collection and User-ID off. Review the retention and data-sharing settings; choose the shortest appropriate retention, and publish the required controller/contact, retention, transfer and other privacy information before switching analytics on. The generated optional-analytics notice describes the technology; it doesn't replace a full privacy notice. See the [ICO's consent guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/how-do-we-manage-consent-in-practice/).
4. Set the G-… value under the repository's **Settings → Secrets and variables → Actions → Variables** as `GA4_MEASUREMENT_ID`. A Measurement ID can be public; property credentials, API keys, email addresses, and reports do not belong in the repo. Run the Pages workflow and verify the site before scheduling.
5. In a clean browser test the homepage, one category, a standalone article and the privacy page. In the Network panel confirm Reject and no choice send no requests to Google Analytics or Tag Manager. Then accept and confirm one page_view per fresh page, inspect the analytics requests for query/referrer details, and confirm that rejecting from Analytics settings stops tracking across tabs and after a reload. For an end-to-end smoke test, confirm the consenting visit appears on the dedicated property's Realtime page, then reset your browser selection.

## Send a daily private email

1. In **Reports**, open or customise a detail report containing **Total users** (not the default label Users, which often means Active users) and **Views**. Include a page-path breakdown if useful, but use the site-wide total rather than adding up the number of users on each page.
2. Set the report to the previous complete UK calendar day; verify a relative date range is rolling in delivered reports. Under **Share this report → Schedule Email**, use **Daily**, starting tomorrow or after verification, and select only the verified owner as recipient. This requires a GA property Admin. Set the active period and check the first scheduled email before relying on it. [Google's daily report instructions](https://support.google.com/analytics/answer/13722168?hl=en).
3. Total users estimates distinct measured users; it isn't a count of every person. Different browsers/devices can count separately, and people who decline or block analytics are excluded. Views count repeat page loads. Google notes that processing can take up to 72 hours, so label yesterday's result provisional. If completeness matters more than recency, report a day at least 72 hours in the past. There is no retroactive visitor count for the period before activation.

To stop future collection, remove the Actions variable and redeploy; to stop emails, delete or pause the schedule in the Analytics property. A reader can also withdraw via **Analytics settings** on any tracked page.

## Local smoke tests

- `node tests/analytics.test.cjs` (mock browser, no network).
- `python -m unittest discover -s tests -p test_configure_analytics.py` (artifact fixture).

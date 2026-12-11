# UK Live Brief — automated monetization

UK Live Brief publishes news every 30 minutes with GitHub Actions. The monetization additions are deliberately **rules-based** and run inside the existing build; they do not require a paid AI service.

## Live without extra accounts
- Advertising media kit: https://www.uklivebrief.co.uk/advertise.html
- A public homepage link invites commercial enquiries via private email, not GitHub Issues.
- RSS: https://www.uklivebrief.co.uk/feed.xml generated automatically on each news refresh.
- Sponsor placements publish only when reviewed, payment-confirmed, and inside their scheduled dates. Expired campaigns vanish on the next build.
- Weekly Actions workflow generates a private-to-repository-Actions audit artifact and a job summary. It does not pretend to measure income or visitors.

## Add an agreed paid sponsor
Edit `config/campaigns.json`. Example structure (DO NOT enable without a real agreement):
```json
{"campaigns":[{
  "id":"example-campaign",
  "name":"Approved advertiser",
  "headline":"Accurate advertising headline",
  "description":"Verified advertising message",
  "url":"https://example.com/",
  "placement":"home",
  "start_date":"2027-01-01",
  "end_date":"2027-01-31",
  "approved":false,
  "payment_confirmed":false
}]}
```
Both flags must be set to true after genuine approval and payment verification, and the start date must have arrived. All published links use `rel="sponsored"`. Available placements are `home`, `category` (optional `category` filter), and `article` (site-wide only). Do not include invoice numbers, personal advertiser contacts or bank details in public GitHub JSON.

## Optional AdSense verification
Set the genuine `ADSENSE_PUBLISHER_ID` as a repository Actions **Variable** only after registering with AdSense. The build creates the Google ownership meta tag and `ads.txt` for verification. It does **not** insert Google ad code or begin monetized ad requests. The owner must obtain approval, complete any identity/payment requirements, and implement a suitable certified consent solution before ad delivery; see Google's UK CMP rules. This avoids placing unconsented ad tracking on a UK-facing site.

## Analytics
The repo includes optional consent-first GA4 support; it is off without `GA4_MEASUREMENT_ID`. Details: `docs/analytics.md`. Analytics count measured visitors, not everyone who visits. Article counts are not traffic counts.

## Work that cannot happen on its own
Account registration, commercial agreements, advertiser claim approval, bank/identity verification, providing genuine affiliate referral links, and accepting payments. Do not invent affiliate IDs or send automated unsolicited advertising emails. The Stripe app can be connected when the owner is ready to accept payments.

## Advertiser quote workflow (no server required)
The on-site form at `advertise.html#request-quote` creates a prefilled email addressed to the newsroom. The advertiser must explicitly send the email in their own email application. Nothing is transmitted by a website backend, and no payment is requested from the form. This is suitable for the current static site without pretending to have a CRM or a checkout.

## Syndication
RSS at `feed.xml` now prioritises up to 60 recent non-traffic articles, reducing routine roadworks in public news syndication. Traffic remains available in the Travel section on the website. The advertising page is included in `sitemap.xml`.

## Public introductory rate card (11 December 2026)
- **Category section banner:** £19 per 7 consecutive days; £49 per 28 consecutive days.
- **Homepage mid-page banner:** £29 per 7 days; £79 per 28 days.
- **Article-page site-wide banner:** £39 per 7 days; £99 per 28 days.

These are launch prices chosen for a growing website with no independently verified visitor totals. They are not CPM-based or guarantees of impressions, leads or clicks. Any legally applicable VAT is confirmed before charging. Custom projects require an individual quotation. No unapproved paid article/advertorial package is offered.

Cards and the quote form are published at `site/advertise.html`. The browser-side `site/assets/advertise.js` reads the current rates from the card elements and includes an indicative figure in the private email enquiry. **No checkout or payment is triggered**; financial terms and advertiser suitability require confirmation. Category ads are positioned before the news listings by `scripts/monetize_build.py`, and paid display banners remain clearly labelled ADVERTISEMENT and separated from news editorial.

2026 comparable public UK publisher examples for background (not audience-equivalent benchmarks):
- https://www.cambsnews.co.uk/advertise/ (homepage banner around £120/month)
- https://www.outlineonline.co.uk/advertise-with-us (from £35/week)
- https://businessquarter.co.uk/advertising-partnerships-media-kit/ (display banners from £150/month)

## Verified payment → advertiser materials → published link → corrections
The site now includes /advertiser-next-steps.html, optional verified Stripe checkout buttons, a generated per-campaign review page, and an email workflow that checks paid Stripe sessions every 20 minutes. Details: docs/advertiser-fulfilment.md. With no active Stripe links or secure email credentials, payment and automated emails remain OFF. Publisher review of emailed assets and claims remains essential; never treat the optional customer email as automatic proof of payment or an instruction to publish.

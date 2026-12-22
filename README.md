# UK Live Brief — independent source-linked UK news

Website: https://www.uklivebrief.co.uk/

## What is automated

GitHub Actions is scheduled to run `scripts/update_all.py` every ten minutes (UTC minutes 4, 14, 24, 34, 44 and 54) on the public repository. It refreshes the static `site/data/news.json` feed, adds licence-checked illustrative images, generates source-linked local article pages and redeploys through GitHub Pages. Open homepage tabs check the published feed every two minutes. GitHub can delay or skip scheduled jobs and some source publishers release information late: **this is neither instantaneous breaking-news coverage nor a real-time emergency notification service**. The source-check timestamp is displayed on the homepage.

### News coverage

| Website category | Source | Limitations |
|---|---|---|
| Immigration | GOV.UK Home Office, UKVI and Student/Graduate search | Search and feeds don't guarantee every change. Always verify effective dates. |
| Business | Department for Business and Trade and Innovate UK via GOV.UK; editor-curated founder spotlight, opportunities and reader pitches | Not a comprehensive commercial-news or grant listing. Submissions are public on GitHub and require editorial review before any UK Live Brief article. |
| UK News | Cross-department GOV.UK official publications; Office for National Statistics published-release RSS | Official government news and ONS publication notices, not comprehensive coverage of every UK news event. New ONS releases are given reserved listing slots so they cannot all be crowded out. |
| Rule Changes | legislation.gov.uk new legislation Atom feed | Publication is not commencement. UK, England, Wales, Scotland and Northern Ireland legislation can differ. |
| Entertainment | Original reporting only | Film-News.co.uk and Filmoria feeds paused pending documented commercial-use permission. |
| Traffic & Transport | Transport for London open road-disruption and line-status APIs | London only; for major roads elsewhere in England follow National Highways. |

**Official traffic link:** https://nationalhighways.co.uk/roads-and-travel/live-travel-updates/

**Legislation feed documentation:** https://legislation.github.io/data-documentation/api/search.html

**Editorial copyright gate:** Automated imports from Film-News.co.uk and Filmoria are disabled. The reviewed Commons photo register in `scripts/photo_rights.py` binds the verified file, creator, licence, original and exact licence link. Only registered photos or a narrowly scoped direct permission are eligible. Every release validates the final feed before deployment; review new photos manually before adding them to the register.

**GOV.UK reuse licence:** https://www.gov.uk/help/reuse-govuk-content

**ONS release calendar RSS (published only):** https://www.ons.gov.uk/releasecalendar?rss&highlight=true&limit=10&page=1&release-type=type-published&sort=date-newest . ONS reuse conditions are governed by its published OGL/UKGL terms: https://www.ons.gov.uk/help/terms-conditions

**Photo licensing:** The publisher searches Wikimedia Commons for commercially reusable CC BY, CC BY-SA and public-domain photos, keeps author/licence/source attribution, and labels images as *illustrative*, not photographs of a particular event. If no suitably licensed photo is found, the site uses a branded illustration. Never scrape publishers' copyrighted event photos.

**TfL open data:** https://tfl.gov.uk/info-for/open-data-users/our-open-data

## Pages setup

1. Repository Settings → Pages → Source: **GitHub Actions**.
2. Actions → Refresh and publish UK Live Brief → Run workflow.
3. See logs in the Actions tab to check individual feed availability.

Static files: `site/index.html`, `site/assets/app.js`, `site/assets/styles.css`, and `site/assets/coverage.css`. Sources: `scripts/fetch_news.py` (original collector) plus `scripts/update_all.py`.

## Important transparency

- An article's date is the *source publication date*, not proof that a new rule took effect then.
- Feeds can be unavailable or incomplete. The site doesn't claim to carry every news item or road incident.
- The news directory is not a solicitors' firm, accredited advice service or government website. It does not provide personalised legal advice.
- Copyrighted entertainment photos and full articles aren't copied. External photos and source links are not evidence that a photograph depicts the story event.
- For commercial monetisation, review all relevant supplier licence conditions, advertising and privacy rules.
- Contact pages currently direct non-confidential submissions to **public GitHub issues**. There is **no private inbox yet**.

## Paid newsletters — code prepared, NOT commercially active

- Landing page: https://www.uklivebrief.co.uk/subscribe.html — £2.99/month selected-topic briefing and £3.99/month illustrated complete edition.
- `scripts/daily_newsletter.py` and `.github/workflows/newsletter-delivery.yml` are scheduled for a 7 AM UK time window with a UK timezone guard. They are **fail-closed** unless verified live Stripe prices, account access and encrypted SMTP secrets exist. No public customer list is stored or published.
- Automatic charges and paid subscriber enrolment are **not active**, and the site keeps checkout hidden with `site/data/newsletter-links.json` readiness flags set to false. Do not flip those flags without an end-to-end paid sign-up, consent/preferences, cancellation portal, error handling and licensed-email-image test.
- Current script uses verified active subscriptions and Stripe customer metadata for permitted topics. A private self-service topic/billing management service and tested sender credentials are prerequisites before opening checkout to real customers. Free email provider sending limits and costs may apply at scale.
- Do not conflate building/scheduling a mailer with verified customer delivery or earning revenue.

## Custom domain migration: `www.uklivebrief.co.uk`

The domain was purchased at IONOS. Configure `www.uklivebrief.co.uk` under GitHub repository Settings → Pages → Custom domain; this is an Actions-based site so a `CNAME` file in the code is ignored. At IONOS, create CNAME host `www` to `adarshrjohn3-cmd.github.io`, and four A records at `@` for `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`. Remove only conflicting root/www web-routing records, not MX/TXT mail records. Once DNS resolves and GitHub issues its certificate, enable Enforce HTTPS. The main canonical address is https://www.uklivebrief.co.uk/ and the apex should redirect there.

Current status of the DNS and GitHub Pages settings must be confirmed; code changes alone do not connect it.


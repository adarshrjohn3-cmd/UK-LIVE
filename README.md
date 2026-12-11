# UK Live Brief — independent source-linked UK news

Website: https://www.uklivebrief.co.uk/

## What is automated

GitHub Actions runs `scripts/update_all.py` twice per hour (at minute 13 and 43 UTC). It refreshes the published static `site/data/news.json` feed and redeploys the site through GitHub Pages. GitHub can delay or occasionally skip scheduled jobs, so this is **not a real-time emergency notification system**.

### News coverage

| Website category | Source | Limitations |
|---|---|---|
| Immigration | GOV.UK Home Office, UKVI and Student/Graduate search | Search and feeds don't guarantee every change. Always verify effective dates. |
| Business | Department for Business and Trade and Innovate UK via GOV.UK; editor-curated founder spotlight, opportunities and reader pitches | Not a comprehensive commercial-news or grant listing. Submissions are public on GitHub and require editorial review before any UK Live Brief article. |
| UK News | Cross-department GOV.UK official publications | Government announcements, not a comprehensive general-newspaper service. |
| Rule Changes | legislation.gov.uk new legislation Atom feed | Publication is not commencement. UK, England, Wales, Scotland and Northern Ireland legislation can differ. |
| Entertainment | Film-News.co.uk RSS headline feed | Headlines and direct links only, no photos, full text or copied articles. Subject to publisher feed terms and availability. |
| Traffic & Transport | Transport for London open road-disruption and line-status APIs | London only; for major roads elsewhere in England follow National Highways. |

**Official traffic link:** https://nationalhighways.co.uk/roads-and-travel/live-travel-updates/

**Legislation feed documentation:** https://legislation.github.io/data-documentation/api/search.html

**Film-News.co.uk syndication terms:** https://www.film-news.co.uk/rss-feeds . This site displays linked titles only, attributes Film-News.co.uk, and links straight to the publisher. If the permission changes, stop using that feed.

**GOV.UK reuse licence:** https://www.gov.uk/help/reuse-govuk-content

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
- Copyrighted entertainment photos and full articles aren't copied.
- For commercial monetisation, review all relevant supplier licence conditions, advertising and privacy rules.
- Contact pages currently direct non-confidential submissions to **public GitHub issues**. There is **no private inbox yet**.

## Custom domain migration: `www.uklivebrief.co.uk`

The domain was purchased at IONOS. Configure `www.uklivebrief.co.uk` under GitHub repository Settings → Pages → Custom domain; this is an Actions-based site so a `CNAME` file in the code is ignored. At IONOS, create CNAME host `www` to `adarshrjohn3-cmd.github.io`, and four A records at `@` for `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`. Remove only conflicting root/www web-routing records, not MX/TXT mail records. Once DNS resolves and GitHub issues its certificate, enable Enforce HTTPS. The main canonical address is https://www.uklivebrief.co.uk/ and the apex should redirect there.

Current status of the DNS and GitHub Pages settings must be confirmed; code changes alone do not connect it.

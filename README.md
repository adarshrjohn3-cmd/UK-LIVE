# UK Live Brief — UK-LIVE

An automated, source-linked UK immigration news directory with a reserved entertainment desk.

## What's included
- Responsive editorial website in `site/`, with mobile styling, headline search and filtering.
- Official GOV.UK immigration sources and evergreen guidance links.
- Python collector in `scripts/fetch_news.py`, using the GOV.UK Search API and official Atom feeds.
- Optional, **licensed-only** entertainment integration. No entertainment stories are fabricated.
- GitHub Actions workflow to refresh roughly every 3 hours and deploy to GitHub Pages.

## Publish
1. In the GitHub repository open **Settings → Pages** and select **GitHub Actions** for Build and deployment source.
2. Open **Actions → Refresh and publish UK Live Brief → Run workflow**. Check that its build and deployment jobs succeed.
3. Visit `https://adarshrjohn3-cmd.github.io/UK-LIVE/` when Pages finishes deployment.

GitHub may delay or skip scheduled runs. Monitor workflow failures. If the Pages settings are not enabled, the deployment can fail until configured manually.

## Entertainment
The optional Filmoria feed needs written syndication permission and a private key: https://www.filmoria.co.uk/content-syndication-policy/ . After approval, create the repository Action secret `FILMORIA_FEED_KEY`. Do not publish the key.

## Important limitations
This is a **news directory, not an autonomous legal advice or reporting service**. Updates to government pages do not necessarily mean new rules took effect that day. Publication, commencement and transitional provisions must be checked. Third-party articles, images and long excerpts are not copied. Review copyright, licence conditions and advertising standards before commercial launch.

GOV.UK Search API is unsupported and can change: https://docs.publishing.service.gov.uk/repos/search-api/using-the-search-api.html

Check UK trade marks, company names and domain availability for UK Live Brief before adopting it as a commercial brand.

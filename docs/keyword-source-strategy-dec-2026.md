# Competitor keyword research → verified UK Live Brief coverage

**Date analysed:** 11 December 2026. **Source files:** the owner's uploaded `bbc.co.uk-news-keywords.xls` and `independent.co.uk-keywords.xls` (both are UTF-8 CSV-formatted keyword exports, despite the .xls extension). Raw proprietary competitor exports were deliberately **not** published to this repository.

## What the exports actually contain

| Export | Keyword rows | Interpretation |
| --- | ---: | --- |
| BBC.co.uk | 50 | UK organic search terms and ranking/traffic estimates for BBC pages, **not articles** |
| Independent.co.uk | 200 | UK organic search terms and ranking/traffic estimates for Independent pages, **not articles** |
| Both | 12 exact shared keyword phrases | Includes “uk news”, “latest news”, “news today”, “latest news uk”, “breaking news united kingdom”, “news headlines”, “great britain news” |

**Do not present keyword volume, CPC or modelled organic traffic as verified site visits, readership, sales, profits or paid advertising revenue.** These data do not license copying news text, photographs, or publisher branding.

## Coverage mapped to genuine sources

| Reader searches in the exports | UK Live Brief coverage | Original source and limits |
|---|---|---|
| UK news, latest news UK, news today, news headlines | Latest UK News and dated brief pages, new News Topics guide | Official GOV.UK announcements and ONS releases, not every breaking event |
| Universal Credit, DWP support, pensions | Official benefits and pensions announcements, when verifiable | Department for Work and Pensions / GOV.UK; no automatic entitlement decisions |
| Ukraine, Iran, foreign affairs, world news | Official UK foreign-affairs statements, when verifiable | FCDO / GOV.UK; clearly attributed UK government viewpoint, not comprehensive world-news coverage |
| London travel, airports, Gatwick, Stansted, rail | London disruptions plus official national transport announcements | TfL live status snapshots and DfT official notices; **not** real-time airport flight boards |
| UK business and founders, high-street developments | Business news and approved founder stories | UK Department for Business and Trade, Innovate UK and qualified official releases |
| UK entertainment and film news | Source-linked short headlines and brief summaries | Credited licensed/permitted entertainment RSS; no full copied articles |
| UK legislation, immigration, visa rules | Immigration and Rules sections | GOV.UK and legislation.gov.uk; date of announcement differs from date a law starts |
| UK economy and jobs | Official statistics and labour-market releases | ONS release calendar; do not infer numerical readings from titles |

### Where implemented

- `scripts/update_all.py` now checks three additional official sources: DWP, FCDO and DfT. Entries require allowed GOV.UK HTTPS links, meaningful titles, actual publication timestamps and a corresponding official publication.
- `scripts/build_articles.py` creates **one consolidated** `categories/topics.html` page, with sections populated only by actual currently verified news in the site feed. It links to existing source-linked briefs, not recreated competitor articles. The sitemap includes this page.
- `site/index.html` links to the topics guide from the Browse by Topic area and the footer.
- `tests/test_source_backed_topics.py` contains regression tests for official source filtering, safe links and accurate topic coverage.
- OpenSEO project **UK Live Brief** records BBC and The Independent as *research benchmarks* with caveats, not a promise to compete directly with their headline search share.

## Explicit exclusions

Do **not** bulk-insert the listed 250 search phrases into metatags or generate one thin page per phrase. Do **not** publish BBC or Independent articles or photographs without distribution rights.

Do **not** claim to offer live football scores, Premier League fixtures/results, lottery draws, gambling or betting tips, daily weather forecasts, airport departure boards, puzzle games or retail shopping comparisons. The current news system does not have complete verified, authorised data feeds for these. Many keywords also are publisher/brand navigational searches (such as BBC, Sky News, The Independent, iPlayer) and are not appropriate on UK Live Brief.

Google Search explicitly disallows deceptive keyword stuffing and scaled content created just to manipulate ranking. References: https://developers.google.com/search/docs/essentials/spam-policies and https://developers.google.com/search/docs/fundamentals/creating-helpful-content .

## Practical next steps

1. Confirm GitHub Actions news build and Pages deployment are green after updates.
2. Inspect the published https://www.uklivebrief.co.uk/categories/topics.html. Check actual DWP/FCDO/DfT news counts in successful build logs and only claim coverage if those providers returned real items.
3. Verify `uklivebrief.co.uk` as its own Google Search Console property and submit `https://www.uklivebrief.co.uk/sitemap.xml`. Never link the unrelated Tasteaze property to UK Live Brief.
4. Review actual incoming search queries and indexed pages before making further keyword-focused changes.
5. Pursue original interviews and original utility content rather than copying other publishers; original editorial value matters more than raw keyword volume.

**No verified increase in impressions, rankings, subscribers or revenue is claimed by these SEO changes.**

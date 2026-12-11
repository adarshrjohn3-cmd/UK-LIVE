# UK Live Brief — persistent handover for future chats and scheduled checks

**Last updated:** 11 December 2026
**Public website:** https://www.uklivebrief.co.uk/
**GitHub source:** https://github.com/adarshrjohn3-cmd/UK-LIVE
**Goal:** Increase genuine, sustainable business gross revenue, aspiring to **£2,000/week**. This is an aspiration, **not guaranteed income or current actual revenue**.

## Operating instructions agreed with the owner

- Continue safe, no-additional-cost news and website improvements independently **where a connected tool or existing scheduled automation is authorised and operational**.
- Owner retains final control of all **spending, money transfers, banking, payouts and withdrawals**. Do not change those or purchase services without owner action.
- No fabricated revenue, sales, audience figures, impressions or guaranteed leads. Record **UNVERIFIED** when actual connected financial/analytics data cannot be read.
- Every news item must link to its **original source** and show its publication date. In sensitive stories, especially rules and immigration, distinguish announcement/publication from effective date.
- Use **original UK Live Brief text**, not unlicensed full third-party articles. Photos only when licence and author/source attribution allow the relevant use, and visually label generic illustrative images as such.
- Do not issue mass unsolicited marketing. Business outreach should be individually relevant, truthful, comply with applicable law and respect opt-outs.
- Any paid subscriptions must use genuine active Stripe prices plus tested subscription-status synchronisation, private subscriber preferences, secure delivery, cancellation, consent/privacy and receipts; keep checkout disabled until complete.
- Avoid disrupting the website, readers or existing scheduled updates. Test deployments and do not claim success on an in-progress workflow.
- The assistant **cannot** itself run continuously without tools, override a chat's length limit, or automatically start a new user chat. GitHub Actions can run independently of this conversation.

## Existing technical systems

- `.github/workflows/publish.yml`: official news ingestion, law/ONS/business/entertainment/London transport, licensed-illustration enrichment, standalone article and category generation, RSS, sitemap and GitHub Pages publication; intended source checks every **10 minutes**. GitHub Actions can be delayed/skipped, and news cannot appear before a source publishes it.
- `site/assets/app.js`: the homepage checks for newer published JSON while open and preserves the last verified content on temporary failures.
- `scripts/update_all.py`: official feed aggregator. `scripts/build_articles.py`: generates articles with source URLs.
- `scripts/photo_enrich.py`: Wikimedia Commons image lookup with licence checks, author/source metadata and generic illustration labels. A safe illustration is allowed if no permitted photo is available.
- `site/subscribe.html`: two proposed monthly paid subscription tiers, £2.99 personalised and £3.99 fuller illustrated edition; checkout intentionally disabled pending functional verification.
- `scripts/daily_newsletter.py` and `.github/workflows/newsletter-delivery.yml`: defensive subscription-controlled email-delivery scaffold. **Inactive without encrypted credentials and verified subscription/fulfilment testing**; do not say subscribers are receiving daily emails.
- `site/advertise.html`: truthful, inexpensive labelled introductory advertising; ad checkout may be disabled pending merchant setup.
- `scripts/sponsor_mailer.py`: payment-verification/advertiser follow-up scaffold, using dedicated account guard.
- `.github/workflows/monetization-review.yml`: **daily** independent public website/news freshness/commercial readiness audit, available as GitHub Actions artefact and step summary. Private revenue remains unknown unless connected to authenticated financial data.
- `scripts/monetization_audit.py`: status report with public website reachability, newsletter activation flags, feed freshness, references, image licence metadata presence, and explicit income UNVERIFIED.
- `docs/revenue-growth-plan.md`: revenue-mix maths, baseline/weekly metrics and phased plan.
- `docs/analytics.md`: optional privacy-conscious Google Analytics setup. No fabricated traffic counts.

## Merchant and subscriber infrastructure blockers (as of last checks)

- Stripe intended merchant: UK Live Brief account `acct_1UlRVeP0Rdk9gRQx` (public-ish account ID only, not a secret). Connected Stripe operations via ChatGPT returned **internal errors**, so genuine Stripe monthly price objects, recurring checkout payment links, customer billing portal and successful-charge verification **were not created or confirmed**.
- No verified, privately hosted reader preference database, opt-out/cancellation lifecycle and mail sending provider SMTP credentials. Never put private credentials, customer emails or subscriber lists in public GitHub.
- Newsletter front end must continue to **fail closed** rather than take money before service delivery has been tested.
- Actual Stripe revenue, subscribers, site pageviews, email deliverability and advertising sales: **UNVERIFIED** until authenticated evidence.
- ChatGPT's standalone daily automation could not be added because scheduled-task plan limit was reached; the existing general Monday Pending Tasks Review includes UK Live Brief follow-ups. GitHub Actions daily audit/10-minute news schedule do **not** depend on ChatGPT task slots.

## Outreach history

On 11 December 2026, three individual introductory B2B messages were sent from the connected primary Gmail account (no paid commitments):
- Surrey Chambers of Commerce `info@surrey-chambers.co.uk`
- StartUp Croydon `info@startupcroydon.co.uk`
- Bilberry Accountants `info@bilberryaccountants.co.uk`

Gmail label: **UK Live Brief / Advertiser Outreach**. Check for authentic responses, unsubscribe or interested replies before any follow-up. Do not claim a booking or revenue until verified.

## How to resume quickly in a **new ChatGPT conversation**

A new chat can say:

> Continue UK Live Brief business operations from the connected GitHub repository `adarshrjohn3-cmd/UK-LIVE`. Read `docs/HANDOVER-START-HERE.md` and `docs/revenue-growth-plan.md`. Check the latest GitHub Actions deployment, the live website and Stripe/payment/email blockers. Make safe, free, source-verified improvements through connected tools; report actual verified results and don't assume payments or income. Preserve my control of money.

A fresh chat needs to be started by the user (or by a product feature explicitly capable of it). Do not promise automatic chat migration.

## Every check/run: priority order

1. Confirm website publication and latest workflow result. If broken, fix confirmed code errors safely, preserve source provenance and redeploy through the normal workflow.
2. Confirm current live news feed timestamp, original-source URL coverage, publisher/date accuracy, article visibility, image rights and attribution.
3. Detect only genuine new commercial or technical responses; do not send repeat unsolicited emails or claim fictitious advertisers.
4. Verify Stripe, newsletter fulfilment and subscription cancellation before launching monetisation.
5. Report actual gross income against £2,000/week only with authenticated records; otherwise say **UNVERIFIED** and prioritise the remaining blocker.

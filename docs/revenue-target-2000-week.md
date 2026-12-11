# UK Live Brief — £2,000 per week GROSS revenue target

**Owner goal:** grow UK Live Brief to **£2,000 per week gross receipts**, equivalent to **£8,000 per 28-day period** (about £8,667 per average calendar month), **not** a claim of current revenue or an earnings guarantee.

**As of 11 December 2026:** The homepage has been indexed by Google, but no verified paying advertiser, active paid subscriber, visitor count, Stripe payment link or live online checkout has been confirmed. Stripe has emailed the owner confirming UK LIVE BRIEF can process live payments, but the connected Stripe API has been unavailable and no valid product/payment links or delivery workflow have been verified. Do not send payment links from the site until merchant, price, tax/terms and fulfilment checks pass.

## Revenue arithmetic at existing published prices

| Offer | Published price | Volume needed in the relevant selling period for ~£2,000/week gross |
|---|---:|---|
| Category banner, 7 days | £9 | 223 such bookings **each week** |
| Homepage banner, 7 days | £15 | 134 **each week** |
| Article banner, 7 days | £19 | 106 **each week** |
| Category banner, 28 days | £25 | 320 concurrent 28-day bookings |
| Homepage banner, 28 days | £39 | 206 concurrent 28-day bookings |
| Article banner, 28 days | £49 | 164 concurrent 28-day bookings |
| Complete daily newsletter | £3.99/month | ~2,172 current monthly subscribers |

These are **arithmetic illustrations, not a viable inventory plan**. Do NOT crowd the site with dozens or hundreds of simultaneous banners, promise ad impressions that are not measured, or assume a new publisher can acquire thousands of paid subscribers. GBP gross receipts are before card fees, expenses and any taxes.

## The actual commercial strategy

**First milestone: first legitimate paid advertiser.** Present the [media kit](https://www.uklivebrief.co.uk/media-kit.html), show the live website and real editorial sections, and accept a private enquiry. Check suitability and availability; quote the published introductory rate without inventing page-view figures. Use a genuine Stripe checkout or invoice only when the authorised merchant and receipt/delivery flow have been verified, never a personal bank account or fake payment link.

**Second milestone: consistent £100–£500 gross/month.** Build recurring referral relationships with local small business associations, incubators and registered professional practices. Relevant businesses can be approached through their public corporate channels using honest personalised copy and a clear way to decline further contact. Comply with UK data protection/direct-marketing law and do not email personal addresses without lawful grounds. Treat paid promotion as advertising, not purchased editorial praise.

**Third milestone: audience-led upsell.** Once Google Search Console and first-party website analytics show reliable audience demand, introduce individually quoted larger campaigns or co-branded newsletter sponsorships with clearly marked advertisement, documented impressions, audience relevance, terms and safe ad frequency. Obtain the owner's agreement for any new prices, contracts, exclusivity or performance guarantees **before offering** them. Only launch recurring news subscriptions after recipient opt-in/preferences, cancellation, verified account, secure paid delivery and tax/terms review.

**Long-term £2,000/week:** A combination of credible larger partnerships, reasonable banner inventory, and a material base of consenting paying newsletter readers. Re-evaluate pricing *from genuine measured reach*, not BBC/The Independent keyword traffic estimates. The first objective is one satisfied paying advertiser, not a speculative £2,000 claim.

## Current operating assets

- Website: https://www.uklivebrief.co.uk/
- Media kit: https://www.uklivebrief.co.uk/media-kit.html
- Advertising enquiry / published price list: https://www.uklivebrief.co.uk/advertise.html
- Verified editorial standards: https://www.uklivebrief.co.uk/about.html
- Customer instructions after **verified** payment: https://www.uklivebrief.co.uk/advertiser-next-steps.html
- Public payment and cancellation policies: https://www.uklivebrief.co.uk/payments.html
- Permanent newsletter source config: `config/newsletter-payment-links.json`; build gate: `scripts/stripe_checkout_gate.py`; safe public output: `site/data/newsletter-links.json`
- Gated paid fulfilment schedule: `.github/workflows/paid-fulfilment.yml` (jobs skip until explicitly activated); advertiser mailer and paid digest use Stripe verification and email secrets stored in GitHub Actions only.
- Search Console property: `sc-domain:uklivebrief.co.uk`; homepage indexed, internal pages still need more discovery/indexing.

## Daily commercial scorecard

Only report measured data; leave fields blank when integration is unavailable:

| Date | Google impressions | Google clicks | Verified web sessions | New genuine enquiries | Qualified advertiser leads | Paid bookings | Received GBP | Subscriber receipts | Refunds | Notes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 2026-12-11 | — | — | — | 0 verified in connected inbox | 3 outreach emails already sent today | 0 verified | Not verified | Not verified | — | Site just launched; Stripe tool connection failed |

A sent email is *not* a booked sale. Do not create or announce fictitious visitors, deals, conversions or earnings.

## Outreach and reply rules

- Do not chase recipients repeatedly on the day they were first contacted.
- Check the complete inbound thread before replying. Simple factual newsroom enquiries can be answered accurately; negotiate custom prices, publication commitments, refunds, terms or sensitive client details only after owner approval.
- Do not send duplicate replies. If no customer asks anything, there is no reply to send.
- Do not use government logos, copyrighted news photographs, ratings or supposed endorsements as unlicensed advertising proof.
- Keep news reporting/editorial selection separate from sponsorship and advertising revenue.

## Unblocked vs blocked

**Ready today:** Editorial site, genuine news sources, source-linked pages, indexable homepage, printed media kit and business enquiry by `mailto:` using the owner's existing Gmail.

**Still blocked:** Live Stripe account read/write access; merchant verification; eight accurately configured prices/payment links; a tested billing portal; mailing service credentials; paid user preference management and cancellation; verified tax/customer terms; independent readership reporting. The storefront must continue to display no live payment buttons until all relevant checks have passed.

**No guarantee:** £2,000/week requires a substantial audience or high-value commercial partners. The site cannot realistically achieve this by placing 200 low-priced overlapping banners on a new website.

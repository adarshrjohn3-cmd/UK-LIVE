# UK Live Brief — path to £2,000 per week in revenue
_Last reviewed: 11 December 2026. Owner working plan; not a promise of sales or profitability._

## Goal and honest maths

Target £2,000 gross per week = £104,000/year = approximately £8,666.67/month, **before** Stripe fees, VAT if applicable, refunds, editorial costs, email costs, churn and tax.

- All £3.99/month subscribers: about **2,172 active paying subscriptions** needed for the monthly target (£8,666.67 / £3.99 rounds up to 2,172). Allow extra subscribers for processing fees, churn, refunds and tax.
- All £2.99/month subscribers: **2,899 active paying subscriptions** needed.
- More realistic future mix: subscribers + clearly disclosed advertising + limited bespoke sponsorship packages priced from measured traffic, not invented reach.
- Paid ads at current introductory weekly rates alone would require many simultaneous placements, and available advertising inventory is limited. Do not imply unlimited inventory or advertise guaranteed clicks.

**Measured actual revenue, active subscribers, and pageviews:** NOT AVAILABLE to this repo. Do not report zero or substitute a guess for missing figures.

## What currently exists

- Public website: https://www.uklivebrief.co.uk/
- Newsletter landing page: https://www.uklivebrief.co.uk/subscribe.html
- Introductory packages: https://www.uklivebrief.co.uk/advertise.html
- Article generation and source-linked verified feed (website build);
  dynamic illustrative photo licensing must continue to be checked.
- Stripe account supplied by owner: `acct_1UlRVeP0Rdk9gRQx`. Identity is not proof that card payments are enabled.
- Subscription checkout remains deliberately DISABLED until recurring billing and private fulfilment are actually operational.
- Advertising checkout remains disabled until approved merchant checkout links have been configured and tested.

## Priorities in order

### Phase 1: Make it sellable — complete these gates before opening checkout

1. Confirm `acct_1UlRVeP0Rdk9gRQx` has live charges and payout eligibility, correct business identity, public support email, descriptor, tax settings and receipts. Stripe app access was unavailable on 11 December 2026; do not claim a working integration.
2. Create exactly two GBP monthly recurring Stripe prices: **£2.99 Personalised Daily News**, **£3.99 Complete Daily News**. Use Stripe-hosted Checkout/Payment Links and Stripe-hosted billing portal. Confirm automatic monthly renewal, dunning and cancellation/refund rules.
3. Select a **private** backend / mailing service that can securely store subscriber email addresses, choices, consent and payment status. Do NOT store subscriber names, addresses, email lists or tokens in public GitHub or front-end JavaScript. GitHub Pages alone cannot securely implement paid access.
4. Connect Stripe subscription lifecycle events via signed webhook or authorised secure polling: active -> send; past_due/cancelled/unpaid -> apply explicit policy; deleted/expired -> stop when access ends. Verify customer identities and idempotency. Do not activate after a redirect alone.
5. Implement choice of topics (UK News, Immigration, Business, Rule Changes, Traffic, Entertainment), a secure preferences page, secure send service, SPF/DKIM/DMARC, suppression/unsubscribe handling and 7:00 a.m. **Europe/London** scheduling with daylight-saving changes. Keep editorial/source licencing compliant.
6. Use original UK Live Brief article text and only images confirmed reusable for **email distribution**, with attribution where required. Publisher photos and full copyrighted articles should not be copied without rights.
7. Publish complete privacy, terms, cancellation/refund and operator identity/contact information; check current UK consumer subscription obligations and ICO/PECR email rules. Separate paid service delivery from optional promotional email consent.
8. Test a sandbox payment, successful subscription, one live end-to-end paid email to an authorised test customer, renewal, failed payment, changing topics, and cancellation. Only then set site/data/newsletter-links.json launch gates to true and insert genuine live Stripe link URLs. Never commit secret keys.

### Phase 2: Acquire readers without spam

- Use high-quality, factual, source-linked articles rather than copied news or quantity-for-quantity's-sake.
- Choose 2–3 distinctive, high-intent editorial pillars where UK Live Brief is useful: immigration changes explained; UK small-business rules/opportunities; UK policy effective-date explainers.
- Publish short organic posts on channels owned by UK Live Brief linking to useful individual articles; don't buy fake traffic or send unsolicited bulk email.
- Promote the free public sample on the subscribe page. Explain the paid value as inbox convenience, selection and illustrated daily edition.
- Add the newsletter page to the sitemap (done) and submit a sitemap through authorised Google Search Console if available.
- Create a lawful opt-in sample/free public preview. Do not add an email capture until private subscriber storage and consent functionality exist.

### Phase 3: Find paying advertisers, protect trust

- Preserve introductory advertising rates as published: category banner £9/7d or £25/28d, homepage £15/7d or £39/28d, article banner £19/7d or £49/28d.
- Do not state unverifiable unique visitors, clicks, audience demographics, exclusivity, impressions or conversion rates.
- Approach relevant businesses **individually** with relevant and accurate pitches, respecting UK direct-marketing and data-protection rules. Record opt-outs.
- Use public labelled ADVERTISEMENT placements only; exclude paying to control impartial reporting or recommendations.
- Offer optional bespoke packages **only after** actual site audience and campaign performance are measured. Have the publisher approve creative, dates, legal claims and available inventory.
- When paid ad fulfilment is enabled, confirm legitimate Stripe funds before requesting assets and publishing. Verification code now targets only the designated UK Live Brief merchant account.

## Weekly scoreboard (record data, don't invent it)

Every Friday, record:
| Metric | Source of truth |
|---|---|
| Paid newsletter revenue (gross GBP; net separately) | Stripe Billing actual settled invoices/charges |
| Active, new, cancelled subscribers by plan | Stripe + private subscriber database |
| Sponsorship revenue and bookings | Stripe + private approved campaign register |
| Unique readers and views | Consented GA4 only when installed, clearly labelled as partial coverage |
| Search impressions and clicks | Google Search Console if verified |
| Subscribe page visits, checkout starts, successful paid sign-ups | Privacy-compliant analytic events + Stripe |
| Emails attempted, delivered, bounced, unsubscribed | Sending provider |
| Total spend and net contribution | Business bookkeeping |
| Gap to £2,000/week | Verified weekly gross revenue subtracted from £2,000 |

If no real analytics or billing records are accessible, state **UNVERIFIED**, not £0.

## 30-day execution sequence (not guaranteed growth)

**Week 1**: complete payment, email sender and terms; test subscriber experience and cancellation. No paid launch before successful tests.
**Week 2**: publish steady, original explainers in 2–3 most useful topics; test organic promotion and search indexing. Collect actual baseline analytics.
**Week 3**: invite a small, consent-based reader pilot and ask for direct feedback; improve conversion based on what is observed. Contact a limited set of genuinely relevant advertisers with tailored, lawful messages.
**Week 4**: review real revenue, churn, email deliverability, traffic and enquiry-to-sale conversion; keep useful content and eliminate low-performing efforts. Update prices only with evidence.

## Guardrails

Do not spend advertising budget or commit to paid services without owner consent. Do not create fake reviews, traffic or advertiser claims. Do not publish personal contact lists or financial credentials. Email only users who subscribed or opted in as required. Keep paid sponsor content clearly separate from news reporting.

## Relevant references
- UK ICO electronic marketing guidance: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-direct-marketing-using-electronic-mail/how-do-we-comply-with-the-pecr-electronic-mail-marketing-rules/
- UK DMCCA subscription legislation: https://www.legislation.gov.uk/ukpga/2024/13/part/4
- Stripe Billing customer portal: https://support.stripe.com/questions/billing-customer-portal?locale=en-GB

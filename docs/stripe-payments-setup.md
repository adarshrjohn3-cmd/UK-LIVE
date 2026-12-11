# UK Live Brief — Stripe payments and billing runbook

**Business:** UK Live Brief (https://www.uklivebrief.co.uk/)  
**Required Stripe merchant:** `acct_1UlRVeP0Rdk9gRQx` (UK). Do not use any Stripe merchant associated with another business.  
**Updated:** 11 December 2026.  
**Status (11 December 2026):** Stripe sent a message to the owner's primary Gmail account confirming the **UK LIVE BRIEF** merchant can process live payments. This establishes Stripe's account-approval notice, **not** that website checkout has launched. The connected Stripe account API still fails internally: no verified live price/product catalogue or payment links, production fulfilment, payment receipts or paying customers were established by the assistant. All website checkouts remain disabled. The owner retains all bank-account, payout, transfer, tax and spending decisions.

## Product catalogue — agreed amounts

**Monthly recurring consumer subscriptions (GBP):**

| Product | Price | Billing | Intended fulfilment |
|---|---:|---|---|
| UK Live Brief — Personalised Daily News | £2.99 | Automatic monthly, until cancelled | Email of selected topic briefs, reliable user preferences, source references |
| UK Live Brief — Complete Daily News | £3.99 | Automatic monthly, until cancelled | Daily fuller UK Live Brief edition, licensed illustrative photos, citations |

**One-off business advertising, NOT subscriptions (GBP):**

| Advertisement | 7-day purchase | 28-day purchase |
|---|---:|---:|
| Category-page banner | £9 | £25 |
| Homepage banner | £15 | £39 |
| Article-page banner | £19 | £49 |

**No free trial, set-up charge, variable/quantity price or automatic advertiser renewal** is authorised in this plan. Prices are in pounds sterling. Whether and how VAT is shown depends on the business's actual tax position and must be checked before accepting payments.

## What is working already

- The public site has a newsletter pricing page, advertising rate card and [payment and cancellation information](https://www.uklivebrief.co.uk/payments.html).
- The merchant account identifier is hard-pinned in `scripts/stripe_checkout_gate.py`, `scripts/sponsor_mailer.py` and `scripts/daily_newsletter.py`.
- `scripts/stripe_checkout_gate.py` runs on each site deployment and **strips all paid checkout links unless the Stripe account, GBP amounts, one-time or monthly price type, hosted payment-link URL, and declared fulfilment prerequisites verify**.
- The build uses a separate `UKLB_STRIPE_VERIFY_KEY` for read-only merchant and link checks; the paid-email and advertiser fulfilment scripts use `UKLB_STRIPE_SECRET_KEY` only for authorised server-side operations. Never put either key in a public site file or browser JavaScript.
- Public checkout remains closed if account verification is unavailable. A banner, a price or a post-checkout redirect never proves payment.
- The public site cannot store customer email lists, PCI card data or private subscription preference records. Github Pages has no private backend.

## Real Stripe account setup — one-time dependency

1. In [Stripe Dashboard → Accounts](https://dashboard.stripe.com/), switch explicitly to **uklivebrief.co.uk** and verify account ID `acct_1UlRVeP0Rdk9gRQx`.
2. Check **charges enabled, payouts enabled, account details fully submitted**, the UK country, merchant trading identity, public support email, statement descriptor, payment-method policy and the owner's chosen payout bank. **Only the owner controls or changes payout and bank details.**
3. In the Stripe **Product catalogue**, create two recurring **monthly** products at exactly £2.99 and £3.99, and **six separate one-off** prices at the advertising amounts above. Distinguish monthly billing from seven-/28-day *advert delivery*; ad checkout must not recur.
4. Configure receipts, automatic failed-payment handling, and subscription renewal/cancellation notices. Enable a customer billing portal with self-service cancellation, updated payment methods and the merchant's logo/contact details. Save its hosted login URL (it must be the actual `https://billing.stripe.com/p/login/...` URL).
5. Check your UK trader disclosures, privacy notice, terms and taxation with the applicable laws and your actual business structure. Review the final UK [subscription-contract guidance](https://www.gov.uk/government/publications/subscription-contracts) before starting consumer subscriptions from 1 January 2027; do not assume a static FAQ alone meets every legal requirement.
6. Create Stripe-hosted Payment Links ONLY for the intended products, with the correct payment mode, GBP amount, quantity 1, success confirmation, branding and customer email collection. Collect enough appropriate business details for advertising; do not request full card details by email. Record each link's `plink_...` ID and `https://buy.stripe.com/...` URL.
7. Use Stripe's own test environment to prove purchase -> receipt -> confirmation -> service delivery -> payment failure/refund or cancellation handling. The live products may exist before launch, but **do not publish live purchase buttons until real fulfilment works**.

**Checkout source configuration:**
- News: `config/newsletter-payment-links.json` (authoring source). The Stripe verification gate writes only a sanitised `site/data/newsletter-links.json` output on every build. Do not edit the public output to activate checkout. Both plans have the exact one-month price, verified Stripe URL and its `stripe_link_id`. The actual Stripe customer portal login link goes under `portal_url`. Keep `launch_ready`, `email_delivery_ready`, `topic_management_ready` false until fully tested.
- Advertising: `config/payment-links.json`. Each active entry needs a unique valid `package`, `days`, real Stripe link URL and `stripe_link_id`, with `active:true` only after suitability/availability and fulfilment are ready.
- Never commit API keys, subscriber emails, card data, private bank details, or sensitive emails to GitHub.

## Private GitHub Actions settings (set securely, never pasted into ChatGPT)

Under repository **Settings → Secrets and variables → Actions**:

**Secrets** (private):
- `UKLB_STRIPE_VERIFY_KEY`: a live restricted read-only key permitted to retrieve the merchant account, Payment Links and line items, and prices. Used ONLY by site build verification.
- `UKLB_STRIPE_SECRET_KEY`: a *different* least-privilege live restricted key allowed to read relevant customer, subscription, Checkout and payment details and write only the necessary delivery-confirmation metadata. Used by the private email fulfilment jobs. Avoid broadly scoped full-access keys if possible.
- `UKLB_NEWS_PERSONALISED_PRICE_ID` and `UKLB_NEWS_COMPLETE_PRICE_ID`: actual `price_...` IDs for the two monthly products.
- `UKLB_SMTP_HOST`, `UKLB_SMTP_USER`, `UKLB_SMTP_PASSWORD`: authorised, authenticated TLS mail service details. A sending address/domain with SPF, DKIM and DMARC should be verified before real use.

**Action variables** (public non-secret readiness declarations, only set to `true` after evidence-based tests):
- `UKLB_AD_FULFILMENT_READY`
- `UKLB_NEWS_FULFILMENT_READY`
- `UKLB_CUSTOMER_PORTAL_READY`
- `UKLB_TOPICS_TESTED`
- `UKLB_EMAIL_TESTED`
- `UKLB_TAX_AND_TERMS_REVIEWED`

These flags are not proof of compliance or readiness by themselves; each is a deliberate final acknowledgement after real tests. The checkout gate also makes live read-only Stripe verification queries on every deployment. It does not withdraw or transfer funds.

## Implementation gaps still to resolve

- **Stripe app access is failing internally.** Do not report any Stripe products, prices, payment links, transfers or settled revenue as created or verified through the connector.
- **News topic preferences** are preview-only on the website. They are NOT stored for paying users. Secure topic onboarding, retrieval and editing must work before `UKLB_TOPICS_TESTED` can be true. The existing paid digest reads customer metadata; nothing currently sets that metadata from the public checkbox.
- **Daily delivery** is a scaffold, not verified sending. The encrypted sending credentials, subscription identity/status, cancellations, retry/idempotency policy and customer help flow need successful end-to-end tests.
- **Advertiser automation** has a fail-closed Stripe payment verifier and payment-confirmed materials email path, but no actual live ad checkout links are configured. Editorial review and campaign placement still require an authorised publishing workflow.
- **User-facing merchant identity and consumer terms** require a check against the registered trading entity and applicable UK requirements before selling. The informational `payments.html` page is not a substitute for complete contract disclosures.
- Analytics and financial records are not available to GitHub; do not invent revenue, subscribers or payment conversion statistics.

## Required regression tests

Run `python -m unittest discover -s tests -p 'test_*.py'`. The normal Pages workflow runs these tests and sanitises checkout links before publishing.

For end-to-end test account use explicit sandbox purchases only. For real live testing, use an authorised low-value purchase and refund handled by the merchant if appropriate; do not create a live transaction or transfer merely to validate software without the owner's cash-handling decision.

**Support:** The public payment contact currently links to the UK Live Brief news desk. Never use another business's Stripe account or receipt identity.

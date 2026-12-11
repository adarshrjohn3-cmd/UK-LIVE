# UK Live Brief — paid advertising fulfilment

## Status
Customer-facing pages, review pages and the scheduled payment-checking email script are installed. There are **no active payment links and no automated payment emails** until verified Stripe checkout and secure SMTP credentials are configured. Visiting the success page is never evidence of a payment.

## Customer journey
1. Buyer selects a seven- or 28-day founder-friendly package. Live checkout buttons appear only if genuine Stripe Payment Links are configured.
2. Stripe takes payment and captures the buyer's email. Configure each Payment Link's post-payment redirect to https://www.uklivebrief.co.uk/advertiser-next-steps.html.
3. The GitHub Actions email workflow checks Stripe for completed and PAID sessions from approved Payment Link IDs, confirms GBP and the exact fixed package rate, and checks the pinned merchant account before it sends anything.
4. After verified payment, an automatic one-time email asks the buyer to reply with their logo (PNG/JPG/WebP), business website, headline, brief description, campaign dates and supporting evidence for claims. Email attachments are handled in their email provider, not on the public website.
5. Editorial review: inspect the files, permissions, advertiser claims, availability and payment. Put a reviewed public image under site/assets/sponsor-creatives/; never upload private customer records.
6. Add a properly reviewed campaign to config/campaigns.json, with approved and payment_confirmed both true, dates, selected placement and creative. Existing builds publish it, clearly labelled ADVERTISEMENT.
7. The build generates an advertiser review page and a public non-indexed preview URL. The payment-verified email workflow can email this live link to the matching paid buyer automatically.
8. The review page has Approve and Request changes email links. The buyer can reply with corrections or replacement images. A publisher must check and apply requested changes safely, then increment creative_revision; the mailer sends the updated link once for each revision.
9. Continue appropriate revisions until the buyer replies that they are happy. No confirmation should be invented or silently assumed. The campaign automatically expires at its scheduled end date.

## Matching a paid buyer without publishing their personal details
The mailer's booking reference is booking- followed by the first 12 lowercase hexadecimal characters of SHA-256(checkout_session_id). Use that booking reference as the id in the corresponding campaign object. This permits matching Stripe payments with public review pages without putting customer emails or actual Checkout Session IDs in a public repository.

Example sponsor record fields: id, name, headline, description, url, placement (home, category or article), optional category, start_date, end_date, approved:true, payment_confirmed:true, creative_revision:1, and optional image_path. These fields MUST be based on a real contract and verified payment, not a test/example.

## Stripe and email credentials: administrator setup required
Expected Stripe account ID is acct_1OcZV8PErFikAwfy (previously labelled Tycoon Legacy, being repurposed for UK Live Brief). Verify this is the correctly registered legal business and payments/payouts are enabled before using it. The mailer refuses credentials for another Stripe account.
Create genuine Stripe Payment Links at the correct GBP price, configure email collection/receipts and a redirect to advertiser-next-steps.html, then enter approved URL, plink_ ID, package, days and active:true in config/payment-links.json.
Add the following **GitHub Actions Secrets** via repository Settings > Secrets and variables > Actions. Never paste these values in chat or commit them to the repository:
- UKLB_STRIPE_SECRET_KEY: a live restricted key granting the required account/Checkout Session reads and metadata updates.
- UKLB_SMTP_HOST: verified SSL SMTP host (port 465).
- UKLB_SMTP_USER: authenticated from-address/mailbox, preferably branded and capable of receiving replies.
- UKLB_SMTP_PASSWORD: an SMTP app password or dedicated credential, never a normal account password.
Connected ChatGPT Gmail does not automatically grant GitHub Actions SMTP access. Without these secrets, scheduled tasks skip email delivery safely.

## Customer email templates
**Payment verified / request files:** 'We have verified your UK Live Brief advertising payment. Your booking reference is [ref]. Please reply with your business logo, HTTPS website, short headline, description, dates and evidence for any advertising claims. We will check and then send your link for review. Do not send passwords, identity documents or card details.'
**Live advert published:** 'Your advertisement is now live. Please inspect [review URL] and check your logo, wording and link. Use the Approve or Request changes actions. Reasonable corrections are included.'
**Updated after requested edits:** 'We uploaded revision [number]. Please review [same URL] and confirm whether the advert is satisfactory. Further appropriate edits can be requested.'

## Limits and safety
At this stage automatic incoming-attachment ingestion, response-based satisfaction detection, and autonomous publishing of unverified adverts are NOT installed. Those require a private inbox/upload system, safe file processing and editorial review. The site is static GitHub Pages and cannot by itself receive confidential uploads. The scheduled script sends only verified transactional emails: one materials email per paid Checkout Session and one review email per published creative revision. No advertising emails are sent to unpaid visitors, and it does not send unlimited reminders.

#!/usr/bin/env python3
"""UK Live Brief daily paid digest. Fail-closed: no credentials, no sends.

Use only GitHub encrypted secrets, never public repository subscriber data.
Checks the intended Stripe merchant, active subscription prices and optional
per-customer topic metadata before delivering a source-linked daily email.
"""
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from html import escape
import json
import os
import re
import smtplib
import ssl
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

ACCOUNT = "acct_1UlRVeP0Rdk9gRQx"
DOMAIN = "https://www.uklivebrief.co.uk"
TOPICS = ("UK News", "Immigration", "Business", "Rule Changes", "Entertainment", "Traffic")
HOSTS = {
    "www.gov.uk", "gov.uk", "www.legislation.gov.uk", "legislation.gov.uk",
    "tfl.gov.uk", "www.tfl.gov.uk", "film-news.co.uk", "www.film-news.co.uk",
    "filmoria.co.uk", "www.filmoria.co.uk", "www.ons.gov.uk", "ons.gov.uk",
}
PRICE_RE = re.compile(r"price_[A-Za-z0-9]+")
SUB_RE = re.compile(r"sub_[A-Za-z0-9]+")
EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
API = "https://api.stripe.com/v1"
LOCAL_TZ = ZoneInfo("Europe/London")
USER_AGENT = "UKLiveBrief-daily-digest/1.0"

def request_json(url, key=None, data=None):
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    if data is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = Request(url, data=urlencode(data).encode() if data is not None else None,
                  headers=headers, method="POST" if data is not None else "GET")
    with urlopen(req, timeout=28) as response:
        return json.loads(response.read(3_000_000).decode("utf-8"))

def settings():
    keys = ("UKLB_STRIPE_SECRET_KEY", "UKLB_NEWS_PERSONALISED_PRICE_ID",
            "UKLB_NEWS_COMPLETE_PRICE_ID", "UKLB_SMTP_HOST",
            "UKLB_SMTP_USER", "UKLB_SMTP_PASSWORD")
    values = {field: os.getenv(field, "").strip() for field in keys}
    if any(not value for value in values.values()):
        print("Daily paid digest inactive: payment, price and email secrets not configured.")
        return None
    if not (values["UKLB_STRIPE_SECRET_KEY"].startswith("rk_live_") or
            values["UKLB_STRIPE_SECRET_KEY"].startswith("sk_live_")):
        raise ValueError("Daily paid digest only accepts live Stripe credentials")
    for name in ("UKLB_NEWS_PERSONALISED_PRICE_ID", "UKLB_NEWS_COMPLETE_PRICE_ID"):
        if not PRICE_RE.fullmatch(values[name]):
            raise ValueError("Incorrect configured Stripe recurring price ID")
    if values["UKLB_NEWS_PERSONALISED_PRICE_ID"] == values["UKLB_NEWS_COMPLETE_PRICE_ID"]:
        raise ValueError("The two plans require different Stripe prices")
    if not EMAIL_RE.fullmatch(values["UKLB_SMTP_USER"]):
        raise ValueError("Sender email must be valid")
    return values

def stripe(key, path, data=None):
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError("Invalid Stripe API path")
    return request_json(API + path, key, data)

def verify_merchant(key, config):
    merchant = stripe(key, "/account")
    if merchant.get("id") != ACCOUNT or merchant.get("charges_enabled") is not True:
        raise RuntimeError("Configured Stripe account is incorrect or live charges not enabled")
    for key_name, cents in (
            ("UKLB_NEWS_PERSONALISED_PRICE_ID", 299),
            ("UKLB_NEWS_COMPLETE_PRICE_ID", 399)):
        price = stripe(key, "/prices/" + config[key_name])
        recurring = price.get("recurring") or {}
        if (price.get("active") is not True or price.get("currency") != "gbp" or
                price.get("unit_amount") != cents or recurring.get("interval") != "month" or
                recurring.get("interval_count", 1) != 1):
            raise RuntimeError("Configured price does not match approved GBP monthly subscription")
    print("Verified designated Stripe account and both recurring prices.")

def subscriptions(key):
    after = None
    for page in range(150):
        params = [("status", "active"), ("limit", "100"),
                  ("expand[]", "data.customer")]
        if after:
            params.append(("starting_after", after))
        response = stripe(key, "/subscriptions?" + urlencode(params))
        records = response.get("data", [])
        if not isinstance(records, list):
            raise ValueError("Unexpected Stripe subscriptions response")
        for sub in records:
            yield sub
        if not response.get("has_more"):
            return
        if not records or not isinstance(records[-1].get("id"), str):
            raise RuntimeError("Stripe pagination failed")
        after = records[-1]["id"]
    raise RuntimeError("Subscription pagination exceeded safety cap")

def valid_story(row, now):
    if not isinstance(row, dict):
        return False
    if row.get("category") not in TOPICS:
        return False
    if not isinstance(row.get("title"), str) or not row["title"].strip():
        return False
    try:
        u = urlparse(row.get("url", ""))
        when = datetime.fromisoformat(row.get("published_at", "").replace("Z", "+00:00"))
        age = now - when.astimezone(timezone.utc)
        return u.scheme == "https" and u.hostname in HOSTS and u.hostname not in {"film-news.co.uk","www.film-news.co.uk","filmoria.co.uk","www.filmoria.co.uk","theguardian.com","www.theguardian.com","bbc.co.uk","www.bbc.co.uk","bbc.com","www.bbc.com"} and timedelta(minutes=-5) <= age <= timedelta(hours=36)
    except (TypeError, ValueError):
        return False

def load_news():
    now = datetime.now(timezone.utc)
    feed = request_json(DOMAIN + "/data/news.json?digest=" + now.strftime("%Y%m%d%H%M"))
    stamp = datetime.fromisoformat(feed.get("generated_at", "").replace("Z", "+00:00"))
    if not timedelta(minutes=-5) <= now - stamp.astimezone(timezone.utc) <= timedelta(hours=6):
        raise RuntimeError("Published news feed too old or unexpectedly dated; not sending stale digest")
    rows = feed.get("items", [])
    if not isinstance(rows, list):
        raise RuntimeError("Published feed has no valid item list")
    filtered = [row for row in rows if valid_story(row, now)]
    filtered.sort(key=lambda x: x["published_at"], reverse=True)
    return filtered, stamp

def topics_from_metadata(customer):
    text = (customer.get("metadata") or {}).get("uklb_news_topics", "")
    selected = set(piece.strip() for piece in text.split(","))
    return tuple(kind for kind in TOPICS if kind in selected)

try:
    from .photo_rights import is_reviewed_photo
except ImportError:
    from photo_rights import is_reviewed_photo

def photo(row):
    if not is_reviewed_photo(row):
        return ""
    try:
        image, credit, licence = row["image_url"], row["image_credit"], row["image_license"]
        orig, url = row["image_source"], row["image_license_url"]
        u, o, l = urlparse(image), urlparse(orig), urlparse(url)
        if (u.scheme == "https" and u.hostname in ("upload.wikimedia.org","thumb.wikimedia.org") and
                o.scheme == "https" and o.hostname == "commons.wikimedia.org" and
                l.scheme in ("http", "https") and l.hostname == "creativecommons.org" and
                any(licence.startswith(prefix) for prefix in ("CC BY ", "CC BY-SA ", "CC0")) and
                isinstance(credit, str) and credit):
            # Original Commons image, author and licence links are retained in HTML email.
            return ('<img alt="Illustrative, not an image of this specific event" src="' + escape(image, quote=True) +
                    '" style="display:block;width:100%;max-width:480px;height:auto;border-radius:3px;margin:10px 0">'
                    '<p style="font-size:11px;color:#6b7684;margin:0 0 12px">Illustrative photo: ' +
                    escape(credit[:80]) + ' · <a href="' + escape(orig, quote=True) + '">Original photo</a>' +
                    ' · <a href="' + escape(url.replace('http://creativecommons.org/', 'https://creativecommons.org/'), quote=True) + '">' + escape(licence) + '</a> · Archive photograph; resized for display.</p>')
    except (KeyError, TypeError, ValueError):
        pass
    return ""

def brief_text(row):
    candidates = (row.get("abstract"), row.get("official_description"),
                  row.get("traffic_detail"), row.get("note"))
    for item in candidates:
        if isinstance(item, str) and item.strip():
            return " ".join(item.split())[:700]
    return "See the linked UK Live Brief report and the original source for further information."

def licensed_details(row):
    """Only reuse detailed snippets when the publisher's stated reuse licence permits it."""
    source = row.get("source", "")
    if not isinstance(source, str) or not source.startswith("GOV.UK"):
        return []
    excerpts = row.get("official_extracts") or []
    if not isinstance(excerpts, list):
        return []
    return [" ".join(s.split())[:370] for s in excerpts[:3]
            if isinstance(s, str) and s.strip()]

def edition(rows, plan, selected_topics, day):
    if plan == "personalised":
        permitted = set(selected_topics)
        cap = 35
        title = "Your Personalised UK News Brief"
    else:
        permitted = set(TOPICS)
        cap = 130
        title = "Your Complete UK Live Brief Edition"
    stories = [r for r in rows if r["category"] in permitted][:cap]
    heading = title + " — " + day.strftime("%d %B %Y")
    html_parts = [
        '<!doctype html><html lang="en"><body style="font:15px/1.6 Arial,sans-serif;color:#142033;background:#f5f6f7;margin:0">',
        '<div style="max-width:620px;background:#fff;padding:28px;margin:auto">',
        '<p style="font-size:12px;letter-spacing:2px;font-weight:bold;color:#c94234">UK LIVE BRIEF · DAILY EDITION</p>',
        '<h1 style="font:normal 32px Georgia,serif;margin:12px 0">' + escape(heading) + '</h1>',
        '<p>Independent UK Live Brief summaries, checked against identified original sources. Event dates may differ from publication dates.</p>'
    ]
    plain = [heading, "", "Independent source-linked UK news summaries.", ""]
    if not stories:
        html_parts.append('<p>No new verified reports were found in this edition’s selected topics in the last 36 hours. We will not invent news.</p>')
        plain.append("No newly verified stories were found in the selected topics.")
    for row in stories:
        brief = brief_text(row)
        url = DOMAIN + "/" + row["article_path"] if isinstance(row.get("article_path"), str) and re.fullmatch(r"stories/[a-z0-9-]+\.html", row["article_path"]) else row["url"]
        html_parts.extend([
            '<section style="border-top:1px solid #d8dde3;padding:18px 0">',
            '<p style="font-size:11px;font-weight:bold;color:#a53b31">' + escape(row["category"]) + ' · ' + escape(row.get("source", "Original source")[:70]) + '</p>',
            '<h2 style="font:normal 23px Georgia,serif">' + escape(row["title"][:240]) + '</h2>',
            photo(row) if plan == "complete" else "",
            '<p>' + escape(brief) + '</p>',
            '<p><a href="' + escape(url, quote=True) + '">UK Live Brief report</a> · <a href="' +
            escape(row["url"], quote=True) + '">Original publication / reference</a></p>',
            '</section>'
        ])
        if plan == "complete":
            details = licensed_details(row)
            if details:
                html_parts.append('<p style="font-size:12px;font-weight:bold;color:#485563">Additional detail from GOV.UK (Open Government Licence v3.0)</p>')
                html_parts.append('<ul>' + ''.join('<li>' + escape(point) + '</li>' for point in details) + '</ul>')
                plain.extend(["Additional official detail:", *["- " + point for point in details]])
        plain.extend([row["category"] + ": " + row["title"], brief, "Report: " + url,
                      "Original source: " + row["url"], ""])
    html_parts.append('<p style="border-top:1px solid #d8dde3;padding-top:15px;font-size:12px;color:#5a6875">'
                      'External publishers retain copyright in their work. Photos, when included, are individually licensed and labelled illustrative. '
                      'This email is part of your requested paid news subscription, not a government alert. '
                      'Subscription account and cancellation details are on your Stripe receipt; '
                      'email the news desk using the contact link on the website if you need help. '
                      '<a href="' + DOMAIN + '/privacy.html">Privacy</a> · '
                      '<a href="' + DOMAIN + '/subscribe.html">Subscription information</a></p>'
                      '</div></body></html>')
    plain.extend(["", "Manage your paid plan via Stripe billing information or contact the news desk:",
                  DOMAIN + "/contact.html", DOMAIN + "/privacy.html"])
    return heading, "\n".join(plain), "".join(html_parts), len(stories)

def send(smtp, sender, to, heading, plain, html):
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = to
    msg["Subject"] = heading
    msg.set_content(plain)
    msg.add_alternative(html, subtype="html")
    smtp.send_message(msg)

def main():
    cfg = settings()
    if not cfg:
        return
    today = datetime.now(LOCAL_TZ)
    if today.hour != 7:
        print("Daily email guard: this run is not in the 7 AM UK delivery window.")
        return
    key = cfg["UKLB_STRIPE_SECRET_KEY"]
    verify_merchant(key, cfg)
    rows, stamp = load_news()
    marker = today.strftime("%Y-%m-%d")
    prices = {cfg["UKLB_NEWS_PERSONALISED_PRICE_ID"]: "personalised",
              cfg["UKLB_NEWS_COMPLETE_PRICE_ID"]: "complete"}
    total, sent, skipped = 0, 0, 0
    # No email list is stored in public repo or Actions artifacts/logs.
    with smtplib.SMTP_SSL(cfg["UKLB_SMTP_HOST"], 465,
                          context=ssl.create_default_context(), timeout=30) as smtp:
        smtp.login(cfg["UKLB_SMTP_USER"], cfg["UKLB_SMTP_PASSWORD"])
        for sub in subscriptions(key):
            total += 1
            ident = sub.get("id", "")
            if not SUB_RE.fullmatch(ident) or sub.get("status") != "active":
                skipped += 1
                continue
            if (sub.get("metadata") or {}).get("uklb_last_digest_date") == marker:
                skipped += 1
                continue
            items = (sub.get("items") or {}).get("data") or []
            eligible = [prices.get((part.get("price") or {}).get("id")) for part in items]
            eligible = [p for p in eligible if p]
            if len(eligible) != 1:
                skipped += 1
                continue
            customer = sub.get("customer")
            if not isinstance(customer, dict):
                skipped += 1
                continue
            email = customer.get("email", "")
            if not isinstance(email, str) or not EMAIL_RE.fullmatch(email):
                skipped += 1
                continue
            metadata = customer.get("metadata") or {}
            if metadata.get("uklb_news_opt_out") == "yes":
                skipped += 1
                continue
            topics = topics_from_metadata(customer)
            if eligible[0] == "personalised" and not topics:
                # Never silently bill someone for a personalised edition we cannot fulfil.
                skipped += 1
                continue
            heading, plain, html, count = edition(rows, eligible[0], topics, today)
            send(smtp, cfg["UKLB_SMTP_USER"], email, heading, plain, html)
            # Dedupe marker is written only after an SMTP success response.
            stripe(key, "/subscriptions/" + ident,
                   {"metadata[uklb_last_digest_date]": marker})
            sent += 1
    print("Digest completed: total active subscriptions checked:", total,
          "messages sent:", sent, "skipped:", skipped,
          "source count:", len(rows), "last verified source:", stamp.isoformat())
    # Do not log customer email addresses or Stripe customer IDs.

if __name__ == "__main__":
    main()

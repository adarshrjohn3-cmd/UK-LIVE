#!/usr/bin/env python3
"""Send advertiser follow-up email only for VERIFIED paid Stripe Checkout sessions.

Disabled unless owner configures narrowly scoped GitHub Actions secrets.
No payment identity, customer email, or SMTP credentials are stored in the repo.
The publisher retains editorial review of submitted ads and their claims.
"""
import datetime as dt
from email.message import EmailMessage
import hashlib
import json
import os
import re
import smtplib
import ssl
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAYMENTS = os.path.join(ROOT, "config", "payment-links.json")
STRIPE_API = "https://api.stripe.com"
SITE = "https://www.uklivebrief.co.uk"
EXPECTED_ACCOUNT = "acct_1UlRVeP0Rdk9gRQx"
SUPPORT = "adarshrjohn3@gmail.com"
PRICES = {
    ("category", 7): 900, ("category", 28): 2500,
    ("home", 7): 1500, ("home", 28): 3900,
    ("articles", 7): 1900, ("articles", 28): 4900,
}

def required_settings():
    keys = ("STRIPE_SECRET_KEY", "SPONSOR_SMTP_HOST", "SPONSOR_SMTP_USER", "SPONSOR_SMTP_PASSWORD")
    values = {key: os.getenv(key, "").strip() for key in keys}
    if any(not val for val in values.values()):
        print("Sponsor mailer inactive: secure Stripe and email credentials have not been configured.")
        return None
    if not (values["STRIPE_SECRET_KEY"].startswith("sk_live_") or
            values["STRIPE_SECRET_KEY"].startswith("rk_live_")):
        raise ValueError("Live bookings require a live, restricted Stripe secret key")
    if "@" not in values["SPONSOR_SMTP_USER"]:
        raise ValueError("Invalid configured sending address")
    return values

def api(key, method, path, fields=None):
    if not path.startswith("/v1/"):
        raise ValueError("Stripe API path rejected")
    body = urlencode(fields).encode("utf-8") if fields else None
    request = Request(STRIPE_API + path, data=body, method=method,
                      headers={"Authorization": "Bearer " + key,
                               "User-Agent": "UKLiveBrief-sponsor-fulfilment/1",
                               "Content-Type": "application/x-www-form-urlencoded"})
    with urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))

def get_json(url):
    req = Request(url, headers={"User-Agent": "UKLiveBrief-sponsor-fulfilment/1"})
    with urlopen(req, timeout=18) as response:
        return json.loads(response.read().decode("utf-8"))

def configured_links():
    data=json.load(open(PAYMENTS,encoding="utf-8"))
    result=[]
    for item in data.get("links",[]):
        if not isinstance(item,dict) or item.get("active") is not True:continue
        key=(item.get("package"),item.get("days"))
        identifier=item.get("stripe_link_id","")
        if key not in PRICES or not isinstance(identifier,str) or not re.fullmatch(r"plink_[A-Za-z0-9]{8,100}",identifier):
            raise ValueError("Each active payment link requires an actual plink_ Stripe ID and a known package")
        result.append((identifier,key))
    return result

def sessions(key, link_id):
    """Read every available paid-booking page within a bounded safety limit.

    Never silently ignore older completed purchases just because a popular
    payment link received more than 100 sessions.
    """
    seen=set()
    cursor=None
    for _ in range(20):
        params={"payment_link":link_id,"limit":100}
        if cursor:
            params["starting_after"]=cursor
        page=api(key,"GET","/v1/checkout/sessions?"+urlencode(params))
        rows=page.get("data")
        if not isinstance(rows,list):
            raise RuntimeError("Stripe Checkout returned an invalid sessions page")
        for session in rows:
            if not isinstance(session,dict):
                continue
            ident=session.get("id")
            if not isinstance(ident,str) or ident in seen:
                raise RuntimeError("Stripe Checkout returned a duplicate or invalid session")
            seen.add(ident)
            yield session
        if page.get("has_more") is not True:
            return
        if not rows or not isinstance(rows[-1].get("id"),str):
            raise RuntimeError("Stripe Checkout pagination cannot advance")
        cursor=rows[-1]["id"]
    raise RuntimeError("Stripe Checkout session scan exceeded 2,000 records per payment link")

def order_id(checkout_id):
    return "booking-"+hashlib.sha256(checkout_id.encode("utf-8")).hexdigest()[:12]

def deliver(settings,to,subject,body):
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+",to):
        return False
    msg=EmailMessage()
    msg["Subject"]=subject
    msg["From"]=settings["SPONSOR_SMTP_USER"]
    msg["To"]=to
    msg["Reply-To"]=SUPPORT
    msg.set_content(body)
    port=int(os.getenv("SPONSOR_SMTP_PORT","465"))
    host=settings["SPONSOR_SMTP_HOST"]
    if port != 465:raise ValueError("Only encrypted implicit TLS SMTP on port 465 is supported")
    with smtplib.SMTP_SSL(host,port,context=ssl.create_default_context(),timeout=25) as sender:
        sender.login(settings["SPONSOR_SMTP_USER"],settings["SPONSOR_SMTP_PASSWORD"])
        sender.send_message(msg)
    return True

def mark(key, session_id, name, value):
    if not re.fullmatch(r"cs_(?:live|test)_[A-Za-z0-9]+",session_id):
        raise ValueError("Unexpected Checkout Session ID")
    # Marker is committed to Stripe metadata only after email delivery succeeds.
    api(key,"POST","/v1/checkout/sessions/"+session_id,
        {"metadata["+name+"]":str(value)})

def read_review_pages():
    try:
        data=get_json(SITE+"/data/sponsor-reviews.json")
        if not isinstance(data.get("campaigns"),list):return {}
        return {c["id"]:c for c in data["campaigns"]
                if isinstance(c,dict) and re.fullmatch(r"booking-[0-9a-f]{12}",c.get("id",""))
                and isinstance(c.get("revision"),int) and c["revision"]>0}
    except (URLError,HTTPError,ValueError,KeyError,TypeError):
        return {}

def material_email(ref,package,days):
    return (
        "Thank you for booking a UK Live Brief advertisement.\n\n"
        "We have verified the payment with Stripe. Your booking reference is: "+ref+"\n"
        "Package: "+package.title()+", "+str(days)+" days.\n\n"
        "To prepare your advertisement, please reply to this email with:\n"
        "1. Your trading name and public business website (HTTPS).\n"
        "2. Your logo (PNG, JPG or WebP) attached to your reply.\n"
        "3. A short headline (up to 125 characters) and description (up to 280 characters).\n"
        "4. Evidence for any awards, guarantees, regulated services or other specific claims.\n"
        "5. Your preferred dates and any design preferences.\n\n"
        "Full instructions: "+SITE+"/advertiser-next-steps.html\n\n"
        "We will review suitability and permissions before publication. We will then "
        "send your live advertising link to review, and welcome reasonable edits until you "
        "are satisfied. Payment does not buy a favourable news story.\n\n"
        "Please do not send identity documents or full card numbers.\n"
        "UK Live Brief advertising team\n"+SUPPORT+"\n")

def review_email(ref,url,revision):
    return (
        "Your UK Live Brief advertisement has been published or updated.\n\n"
        "Booking reference: "+ref+"\n"
        "Creative revision: "+str(revision)+"\n"
        "View and check your advertisement here: "+url+"\n\n"
        "Please check the brand name, wording, image, mobile appearance and website link. "
        "The page provides two actions: APPROVE THIS ADVERTISEMENT and REQUEST AN EDIT.\n\n"
        "Reply with your exact requested edits and replacement assets, or confirm "
        "'Approved - I am happy with my advertisement'. Reasonable revisions to the "
        "agreed creative are included; material changes may need a new review.\n\n"
        "UK Live Brief advertising team\n"+SUPPORT+"\n")

def main():
    settings=required_settings()
    if settings is None:return
    key=settings["STRIPE_SECRET_KEY"]
    merchant=api(key,"GET","/v1/account")
    if merchant.get("id")!=EXPECTED_ACCOUNT:
        raise RuntimeError("Stripe credentials belong to a different merchant account")
    if not merchant.get("charges_enabled"):
        print("Sponsor mailer inactive: Stripe payments are not enabled for the expected account")
        return
    allowed=configured_links()
    if not allowed:
        print("Sponsor mailer inactive: there are no configured, approved Stripe Payment Links")
        return
    reviews=read_review_pages()
    sent_materials=0
    sent_reviews=0
    for link_id,(package,days) in allowed:
        for session in sessions(key,link_id):
            if session.get("payment_link")!=link_id or session.get("status")!="complete" or session.get("payment_status")!="paid":
                continue
            email=(session.get("customer_details") or {}).get("email") or session.get("customer_email")
            if not isinstance(email,str) or not email.strip():continue
            session_id=session.get("id","")
            if not re.fullmatch(r"cs_live_[A-Za-z0-9]+",session_id):continue
            # Do not treat an arbitrary session or redirected page as proof of payment.
            if (session.get("amount_total")!=PRICES[(package,days)] or
                    str(session.get("currency","")).lower()!="gbp"):
                continue
            metadata=session.get("metadata") or {}
            ref=order_id(session_id)
            if metadata.get("uklb_materials_sent")!="yes":
                if deliver(settings,email,"UK Live Brief - next steps for your paid advertisement",
                           material_email(ref,package,days)):
                    mark(key,session_id,"uklb_materials_sent","yes")
                    sent_materials+=1
            review=reviews.get(ref)
            if review and metadata.get("uklb_review_revision")!=str(review["revision"]):
                url=review.get("url","")
                if url!=SITE+"/advertiser-reviews/"+ref+".html":continue
                if deliver(settings,email,"UK Live Brief - please review your published advertisement",
                           review_email(ref,url,review["revision"])):
                    mark(key,session_id,"uklb_review_revision",review["revision"])
                    sent_reviews+=1
    print("Sponsor follow-up complete. Materials emails sent:",sent_materials,
          "published-review emails sent:",sent_reviews,
          "(customer identities intentionally omitted from logs)")

if __name__=="__main__":
    main()

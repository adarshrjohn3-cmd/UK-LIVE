#!/usr/bin/env python3
"""Publish only Stripe-verified, correctly priced UK Live Brief payment links.

Public GitHub Pages must not collect card data or hold Stripe secrets. This step
sanitises public link JSON on EVERY build, failing closed without verified merchant,
prices, fulfilment credentials and explicit owner readiness settings. A failed
checkout validation never blocks new-source news publishing.
"""
from __future__ import annotations

from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import json
import os
import re

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
NEWS=SITE/"data/newsletter-links.json"
NEWS_SOURCE=ROOT/"config/newsletter-payment-links.json"
ADS=SITE/"data/payment-links.json"
AD_SOURCE=ROOT/"config/payment-links.json"
MERCHANT="acct_1UlRVeP0Rdk9gRQx"
PRICE_BY_PLAN={"personalised":299,"complete":399}
AD_PRICES={("category",7):900,("category",28):2500,
           ("home",7):1500,("home",28):3900,
           ("articles",7):1900,("articles",28):4900}
ID_RE=re.compile(r"^plink_[A-Za-z0-9]{8,100}$")
API="https://api.stripe.com/v1"

def read(path):
    try:
        obj=json.loads(path.read_text(encoding="utf-8"))
        return obj if isinstance(obj,dict) else {}
    except (ValueError,OSError):
        return {}

def save(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")

def strict_url(url):
    if not isinstance(url,str):
        return False
    try:
        x=urlsplit(url)
        return (x.scheme=="https" and x.hostname=="buy.stripe.com" and
                x.port is None and not x.username and not x.password and
                x.path.startswith("/") and len(x.path)>10 and
                not x.query and not x.fragment)
    except ValueError:
        return False

def valid_portal(url):
    """Stripe-hosted, merchant-specific customer portal login URL only."""
    if not isinstance(url,str):
        return False
    try:
        u=urlsplit(url)
        return (u.scheme=="https" and u.hostname=="billing.stripe.com" and
                u.path.startswith("/p/login/") and len(u.path)>18 and
                not u.username and not u.password and not u.query and
                not u.fragment and u.port is None)
    except ValueError:
        return False

def envflag(name):
    return os.getenv(name,"").strip().lower()=="true"

def request(path,key):
    req=Request(API+path,headers={
        "Authorization":"Bearer "+key,
        "User-Agent":"UKLiveBrief-verified-checkout-gate/1.0",
        "Accept":"application/json"})
    with urlopen(req,timeout=17) as response:
        return json.loads(response.read(300000).decode("utf-8"))

def credentials_ready():
    # Verification may read account, Payment Links, price and line items only.
    key=os.getenv("UKLB_STRIPE_VERIFY_KEY","").strip()
    if not key.startswith(("rk_live_","sk_live_")):
        return None
    return key

def mailer_ready():
    return all(os.getenv(x,"").strip() for x in
               ("UKLB_SMTP_HOST","UKLB_SMTP_USER","UKLB_SMTP_PASSWORD"))

def check_merchant(key):
    data=request("/account",key)
    return (data.get("id")==MERCHANT and data.get("charges_enabled") is True
            and data.get("payouts_enabled") is True and data.get("details_submitted") is True
            and data.get("country")=="GB")

def verify_link(key,link_id,url,amount,recurring):
    if not ID_RE.fullmatch(str(link_id or "")) or not strict_url(url):
        return False
    record=request("/payment_links/"+link_id,key)
    if (record.get("id")!=link_id or record.get("active") is not True or
            record.get("url")!=url):
        return False
    items=request("/payment_links/"+link_id+"/line_items?limit=20",key)
    data=items.get("data")
    if not isinstance(data,list) or len(data)!=1 or items.get("has_more") is True:
        return False
    entry=data[0];price=entry.get("price") or {}
    if not isinstance(price,dict):
        return False
    if (entry.get("quantity")!=1 or price.get("currency")!="gbp" or
            price.get("unit_amount")!=amount or price.get("active") is not True):
        return False
    cycle=price.get("recurring")
    if recurring:
        return (isinstance(cycle,dict) and cycle.get("interval")=="month" and
                cycle.get("interval_count",1)==1)
    return cycle is None

def main():
    key=credentials_ready()
    merchant=False
    if key:
        try:
            merchant=check_merchant(key)
        except (HTTPError,URLError,ValueError,TypeError) as exc:
            print("Stripe merchant verification unavailable:",type(exc).__name__)
    if not merchant:
        print("Merchant not verified: public payment buttons remain disabled.")

    # Source config must never make checkout live on its own.
    # Read the authoring configuration; never reuse sanitised last-build output.
    source=read(NEWS_SOURCE)
    plans=source.get("plans",{})
    if not isinstance(plans,dict):
        plans={}
    safe={
        "note":"Only verified links published. Payment buttons disabled unless live monthly prices, fulfilment and customer management are independently ready.",
        "launch_ready":False,
        "email_delivery_ready":False,
        "topic_management_ready":False,
        "portal_url":None,
        "plans":{}
    }
    for name,amount in PRICE_BY_PLAN.items():
        candidate=plans.get(name,{})
        if not isinstance(candidate,dict):
            candidate={}
        safe["plans"][name]={
            "currency":"GBP","amount_pence":amount,"interval":"month",
            "active":False,"url":None
        }

    newsletter_possible=(
        merchant and mailer_ready() and envflag("UKLB_NEWS_FULFILMENT_READY") and
        envflag("UKLB_CUSTOMER_PORTAL_READY") and valid_portal(source.get("portal_url")) and envflag("UKLB_TAX_AND_TERMS_REVIEWED") and
        source.get("launch_ready") is True and
        source.get("email_delivery_ready") is True and
        source.get("topic_management_ready") is True
    )
    if newsletter_possible:
        validated={}
        try:
            for name,amount in PRICE_BY_PLAN.items():
                item=plans.get(name,{})
                if not isinstance(item,dict) or item.get("active") is not True:
                    raise ValueError("Inactive newsletter plan")
                url=item.get("url")
                link_id=item.get("stripe_link_id")
                if not verify_link(key,link_id,url,amount,True):
                    raise ValueError("Incorrect Stripe monthly subscription link for "+name)
                validated[name]=url
        except (HTTPError,URLError,ValueError,TypeError,KeyError) as exc:
            print("Newsletter payment verification failed:",type(exc).__name__)
        else:
            safe["launch_ready"]=True
            safe["email_delivery_ready"]=True
            safe["topic_management_ready"]=True
            safe["portal_url"]=source["portal_url"]
            for name,url in validated.items():
                safe["plans"][name].update(active=True,url=url)
    save(NEWS,safe)
    print("Monthly newsletter checkout:", "VERIFIED" if safe["launch_ready"] else "NOT ENABLED")

    ad_links=[]
    ads=read(AD_SOURCE).get("links",[])
    ad_possible=(merchant and mailer_ready() and
                 envflag("UKLB_AD_FULFILMENT_READY") and
                 envflag("UKLB_TAX_AND_TERMS_REVIEWED"))
    if ad_possible and isinstance(ads,list):
        seen=set()
        for item in ads:
            if not isinstance(item,dict) or item.get("active") is not True:
                continue
            package=item.get("package");days=item.get("days")
            combo=(package,days)
            if combo not in AD_PRICES or combo in seen:
                print("Ignored invalid/duplicate advertising payment configuration.")
                continue
            seen.add(combo)
            try:
                if verify_link(key,item.get("stripe_link_id"),item.get("url"),
                               AD_PRICES[combo],False):
                    ad_links.append({
                        "package":package,"days":days,"url":item["url"],
                        "active":True
                    })
                else:
                    print("Ignored advertising link with unverified merchant or pricing.")
            except (HTTPError,URLError,ValueError,TypeError,KeyError) as exc:
                print("Advertising link unavailable:",type(exc).__name__)
    save(ADS,{"links":ad_links})
    print("Verified one-off advertising checkout links:",len(ad_links))
    print("No API keys, customers, billing identities or private records added to the public build.")

if __name__=="__main__":
    main()

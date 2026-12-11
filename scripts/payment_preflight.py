#!/usr/bin/env python3
"""Read-only UK Live Brief payment launch preflight.

This checks actual Stripe merchant credentials and hosted links if encrypted
GitHub Actions secrets are available; without them it reports blockers.
It never charges customers, changes Stripe, sends email or logs secrets.
"""
from pathlib import Path
import json
import os
import re
import sys
from urllib.error import HTTPError, URLError
from scripts import stripe_checkout_gate as gate

EXPECTED_ADS = tuple(gate.AD_PRICES)
REQUIRED_SMTP = ("UKLB_SMTP_HOST", "UKLB_SMTP_USER", "UKLB_SMTP_PASSWORD")
REQUIRED_EMAIL_KEY = "UKLB_STRIPE_SECRET_KEY"
READY_FLAGS = (
    "UKLB_AD_FULFILMENT_READY", "UKLB_NEWS_FULFILMENT_READY",
    "UKLB_CUSTOMER_PORTAL_READY", "UKLB_TOPICS_TESTED",
    "UKLB_EMAIL_TESTED", "UKLB_TAX_AND_TERMS_REVIEWED"
)

def audit():
    messages=[]
    def line(ok,label,detail=""):
        messages.append({"ok":bool(ok),"check":label,"detail":detail})
    key=gate.credentials_ready()
    merchant=False
    if not key:
        line(False,"Stripe merchant API verification","UKLB_STRIPE_VERIFY_KEY missing or not a live key")
    else:
        try:
            merchant=gate.check_merchant(key)
            line(merchant,"Stripe merchant API verification",
                 "Correct live GB merchant with charges and payouts enabled" if merchant else
                 "Could not verify the correct live merchant, charges, payouts and submitted details")
        except (HTTPError,URLError,OSError,ValueError,TypeError,KeyError) as exc:
            line(False,"Stripe merchant API verification",
                 "Live verification failed: "+type(exc).__name__)
    email_ready=all(os.getenv(n,"").strip() for n in REQUIRED_SMTP)
    line(email_ready,"SMTP delivery credentials",
         "Configured; not an SMTP delivery test" if email_ready else
         "Missing one or more encrypted UKLB_SMTP_* credentials")
    send_key=os.getenv(REQUIRED_EMAIL_KEY,"").strip()
    line(send_key.startswith(("sk_live_","rk_live_")),"Paid fulfilment Stripe API key",
         "Encrypted live key format found" if send_key.startswith(("sk_live_","rk_live_"))
         else "Encrypted UKLB_STRIPE_SECRET_KEY is missing")
    for flag in READY_FLAGS:
        line(gate.envflag(flag),flag,
             "Owner declared tested" if gate.envflag(flag) else
             "Owner readiness gate remains off")

    ads=gate.read(gate.AD_SOURCE).get("links",[])
    if not isinstance(ads,list):
        ads=[]
    used=set()
    for package,days in EXPECTED_ADS:
        candidates=[r for r in ads if isinstance(r,dict) and
                    r.get("package")==package and r.get("days")==days and
                    r.get("active") is True]
        valid=len(candidates)==1
        if valid:
            row=candidates[0]
            if (package,days) in used:
                valid=False
            used.add((package,days))
            valid=bool(valid and gate.strict_url(row.get("url")) and
                       gate.ID_RE.fullmatch(str(row.get("stripe_link_id") or "")))
            if valid and merchant:
                try:
                    valid=gate.verify_link(key,row["stripe_link_id"],row["url"],
                                          gate.AD_PRICES[(package,days)],False)
                except (HTTPError,URLError,OSError,ValueError,TypeError,KeyError):
                    valid=False
            else:
                valid=False
        line(valid,"Advertising "+package+" / "+str(days)+" days",
             "Verified GBP one-off price and link" if valid else
             "No verified active Stripe link for this package")
    source=gate.read(gate.NEWS_SOURCE)
    portal=gate.valid_portal(source.get("portal_url"))
    line(portal,"Stripe customer billing portal",
         "URL is correctly formatted, but end-to-end cancellation needs a separate live test" if portal else
         "Hosted self-service cancellation login link not configured")
    plans=source.get("plans",{})
    if not isinstance(plans,dict):
        plans={}
    for name,amount in gate.PRICE_BY_PLAN.items():
        entry=plans.get(name,{})
        if not isinstance(entry,dict):
            entry={}
        valid=bool(entry.get("active") is True and
                   gate.strict_url(entry.get("url")) and
                   gate.ID_RE.fullmatch(str(entry.get("stripe_link_id") or "")))
        if valid and merchant:
            try:
                valid=gate.verify_link(key,entry["stripe_link_id"],entry["url"],amount,True)
            except (HTTPError,URLError,OSError,ValueError,TypeError,KeyError):
                valid=False
        else:
            valid=False
        line(valid,"Newsletter "+name,
             "Verified GBP monthly subscription" if valid else
             "No verified active hosted recurring Payment Link")
    line(source.get("launch_ready") is True,"Newsletter launch switch",
         "Requires topic onboarding, delivery and cancellation to be proven")
    line(source.get("email_delivery_ready") is True,"Newsletter delivery switch")
    line(source.get("topic_management_ready") is True,"Subscriber topic management")
    return messages

def main():
    results=audit()
    passed=sum(x["ok"] for x in results)
    report=["# UK Live Brief — payment readiness", "",
            "Live site: https://www.uklivebrief.co.uk/",
            "Account target: "+gate.MERCHANT,
            "This is a READ-ONLY report. It did not send emails, charge cards or create products.",
            "",
            "| Status | Check | Details |", "|---|---|---|"]
    for entry in results:
        report.append("| "+("PASS" if entry["ok"] else "BLOCKED")+" | "+
                      entry["check"]+" | "+entry["detail"]+" |")
    report+=["",str(passed)+"/"+str(len(results))+
              " checks passed. Payment links must remain hidden until all applicable checks pass."]
    text="\n".join(report)+"\n"
    print(text)
    dest=os.getenv("GITHUB_STEP_SUMMARY","")
    if dest:
        with open(dest,"a",encoding="utf-8") as f:
            f.write(text)
    return results

if __name__=="__main__":
    main()

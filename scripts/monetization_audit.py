#!/usr/bin/env python3
"""Weekly UK Live Brief public-site and commercial readiness check.

Audits safe public settings only. Does not speculate about revenue, subscribers or
pageviews; private provider data is needed for those metrics.
"""
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
import json
import os

ROOT=Path(__file__).resolve().parents[1]
BASE="https://www.uklivebrief.co.uk"

def read_json(path):
    try:
        value=json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value,dict) else {}
    except (OSError,ValueError):
        return {}

def probe(url):
    try:
        with urlopen(Request(url,headers={"User-Agent":"UKLiveBrief-commercial-health-check/1.1"}),timeout=17) as response:
            return "HTTP "+str(response.status)
    except Exception as exc:
        return "UNVERIFIED ("+type(exc).__name__+")"

def main():
    campaigns=read_json(ROOT/"config/campaigns.json").get("campaigns",[])
    ads=read_json(ROOT/"config/payment-links.json").get("links",[])
    newsletter=read_json(ROOT/"site/data/newsletter-links.json")
    plans=newsletter.get("plans",{})
    newsletter_ready=(newsletter.get("launch_ready") is True and
                      newsletter.get("email_delivery_ready") is True and
                      newsletter.get("topic_management_ready") is True)
    plan_links=(isinstance(plans,dict) and all(
        isinstance(plans.get(k),dict) and plans[k].get("active") is True
        and isinstance(plans[k].get("url"),str) and plans[k]["url"].startswith("https://buy.stripe.com/")
        for k in ("personalised","complete")))
    ads_enabled=sum(1 for entry in ads if isinstance(entry,dict) and entry.get("active") is True) if isinstance(ads,list) else 0

    lines=["# UK Live Brief — verified commercial readiness",
        "Checked: "+datetime.now(timezone.utc).strftime("%d %B %Y %H:%M UTC"),"",
        "## Commercial status (not projected)",
        "- Gross paid revenue this week: **UNVERIFIED** (requires authenticated Stripe transaction data).",
        "- Active paid newsletter subscribers: **UNVERIFIED** (requires Stripe and private fulfilment records).",
        "- Unique readers and pageviews: **UNVERIFIED** (requires privacy-compliant analytics).",
        "- Approved sponsor campaign records: "+str(len(campaigns) if isinstance(campaigns,list) else "UNVERIFIED")+".",
        "- Active advertising payment links in public config: "+str(ads_enabled)+".",
        "- Newsletter launch flags all set: "+("YES (still requires transaction/delivery tests)" if newsletter_ready else "NO")+".",
        "- Both newsletter checkout links configured: "+("YES (still requires recurring Stripe price validation)" if plan_links else "NO")+".",
        "",
        "## Live website reachability"]
    for route in ("/","/subscribe.html","/advertise.html","/privacy.html","/sitemap.xml","/feed.xml"):
        lines.append("- "+BASE+route+": "+probe(BASE+route))
    lines+=["",
        "## £2,000 per week target",
        "- Revenue gap: UNVERIFIED until a genuine weekly gross revenue figure is available.",
        "- Illustrative subscriptions-only scale: roughly 2,173 active £3.99/month subscriptions OR 2,899 active £2.99/month subscriptions gross, before churn and costs.",
        "- Paid subscribers cannot be activated by a public config flag alone: payment events, private subscriber data, topic preferences, consent, email delivery and cancellation must be tested.",
        "",
        "## Next steps",
        "1. Authenticate dedicated UK Live Brief Stripe merchant and validate live recurring GBP products.",
        "2. Connect private email-provider fulfilment, subscription state and consent/privacy workflows.",
        "3. Measure real visitors, conversions and payments before expanding advertising sales.",
        "",
        "Owner plan: docs/revenue-growth-plan.md. No traffic, transactions, subscriber numbers or earnings are invented.",
        ""]
    report="\n".join(lines)
    (ROOT/"monetization-report.md").write_text(report,encoding="utf-8")
    summary=os.getenv("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a",encoding="utf-8") as stream:stream.write(report)
    print(report)

if __name__=="__main__":
    main()

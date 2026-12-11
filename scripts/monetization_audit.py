#!/usr/bin/env python3
"""Daily UK Live Brief public-site and commercial readiness check.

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

def live_news_health():
    """Grounded diagnostics from public feed; not measured audience or income."""
    url=BASE+"/data/news.json"
    try:
        with urlopen(Request(url, headers={"User-Agent":"UKLiveBrief-daily-audit/1.0"}),timeout=20) as response:
            feed=json.loads(response.read(3_000_000).decode("utf-8"))
        if not isinstance(feed,dict):
            return ["- Public news feed: INVALID RESPONSE"]
        rows=feed.get("items")
        if not isinstance(rows,list):
            return ["- Public news feed: INVALID ITEM LIST"]
        gen=feed.get("generated_at")
        age="UNVERIFIED"
        freshness="UNVERIFIED"
        if isinstance(gen,str) and gen:
            try:
                stamp=datetime.fromisoformat(gen.replace("Z","+00:00")).astimezone(timezone.utc)
                age_minutes=round((datetime.now(timezone.utc)-stamp).total_seconds()/60)
                age=str(age_minutes)+" minutes"
                freshness="FRESH (< 120 min)" if 0 <= age_minutes <= 120 else "STALE or date anomaly"
            except ValueError:
                pass
        photo_count=sum(1 for x in rows if isinstance(x,dict)
                        and x.get("image_source") and x.get("image_credit") and x.get("image_license"))
        source_count=sum(1 for x in rows if isinstance(x,dict)
                         and isinstance(x.get("url"),str) and x["url"].startswith("https://"))
        categories={}
        for row in rows:
            if isinstance(row,dict) and isinstance(row.get("category"),str):
                categories[row["category"]]=categories.get(row["category"],0)+1
        return [
            "- Public news feed: HTTP 200 and parseable",
            "- Latest source-check age: "+age+"; status: "+freshness+".",
            "- Published brief records: "+str(len(rows))+".",
            "- Records with HTTPS original-source reference: "+str(source_count)+"/"+str(len(rows))+".",
            "- Records with photo credit and licence metadata: "+str(photo_count)+"/"+str(len(rows))+" (metadata presence only; not proof of every photo's reuse permission).",
            "- Categories: "+(", ".join(k+" "+str(v) for k,v in sorted(categories.items())) or "none")+".",
            "- Upstream source errors indicated by feed: "+(", ".join(str(x) for x in feed.get("source_errors",[])[:8]) if isinstance(feed.get("source_errors"),list) else "unavailable")+".",
        ]
    except Exception as exc:
        return ["- Public news feed: UNVERIFIED ("+type(exc).__name__+")."]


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

    lines=["# UK Live Brief — daily verification and commercial readiness",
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
    lines+=["","## Automated editorial feed health"]
    lines+=live_news_health()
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

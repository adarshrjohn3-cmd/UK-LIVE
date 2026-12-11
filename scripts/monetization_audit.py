#!/usr/bin/env python3
"""Scheduled public-site and monetization readiness report (no visitor-count guessing)."""
import json,os
from pathlib import Path
from datetime import datetime,timezone
from urllib.request import Request,urlopen
ROOT=Path(__file__).resolve().parents[1]
def main():
    items=json.loads((ROOT/"site/data/news.json").read_text()).get("items",[])
    campaigns=json.loads((ROOT/"config/campaigns.json").read_text()).get("campaigns",[])
    lines=["# UK Live Brief — weekly monetization health check",
        "Checked: "+datetime.now(timezone.utc).strftime("%d %B %Y %H:%M UTC"),"",
        "**News records:** "+str(len(items)),
        "**Sponsor campaigns configured:** "+str(len(campaigns)),
        "**Verified advertiser revenue:** not available from GitHub.",
        "**Unique readers and pageviews:** not measurable from the public news feed.","",
        "## Live website"]
    for link in ("https://www.uklivebrief.co.uk/",
                 "https://www.uklivebrief.co.uk/advertise.html",
                 "https://www.uklivebrief.co.uk/feed.xml"):
        try:
            with urlopen(Request(link,headers={"User-Agent":"UKLiveBrief-weekly-check/1.0"}),timeout=17) as page:
                lines.append("- "+link+": HTTP "+str(page.status))
        except Exception as error:
            lines.append("- "+link+": UNVERIFIED ("+type(error).__name__+")")
    lines+=["","## External connections needed for actual payments",
        "- Approved business advertisers, contracts and payment confirmation.",
        "- An authorised Stripe or another payment account to receive money.",
        "- Optional Google AdSense approval and a compliant UK-certified consent platform.",
        "- Optional connected GA4 visitor reporting (see docs/analytics.md).",
        "","No advertiser, income or traffic figures are invented."]
    result="\n".join(lines)+"\n"
    (ROOT/"monetization-report.md").write_text(result)
    summary=os.getenv("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a") as fh:fh.write(result)
    print(result)
if __name__=="__main__":main()

#!/usr/bin/env python3
"""Notify IndexNow participants of recently added or modified UK Live Brief URLs.

No SEO manipulation, indexing guarantees, personal data or bulk historic URL
submission. This does not submit to Google (which uses Search Console).
"""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import json
import re
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

SITE="https://www.uklivebrief.co.uk/"
HOST="www.uklivebrief.co.uk"
KEY="992a94c193aca28faaf0d9f3ba827408"
KEY_PATH=SITE+KEY+".txt"
NEWS_PATH=SITE+"data/news.json"
API="https://api.indexnow.org/indexnow"
CATEGORIES={
    "UK News":"uk-news","Immigration":"immigration","Business":"business",
    "Rule Changes":"rule-changes","Traffic":"traffic","Entertainment":"entertainment","Politics":"politics"
}

def fetch_text(url):
    req=Request(url,headers={"User-Agent":"UKLiveBrief-IndexNow-Notifier/1.0"})
    with urlopen(req,timeout=25) as response:
        return response.read(5_000_000).decode("utf-8")

def changed_urls(data, now):
    if not isinstance(data,dict) or not isinstance(data.get("items"),list):
        raise ValueError("Invalid published news feed")
    chosen=[];seen=set();categories=set()
    # Six-hour schedule, with narrow overlap for GitHub scheduling delays.
    # Explicitly updated original reports qualify even when first published earlier.
    for row in data["items"]:
        if not isinstance(row,dict):continue
        path=row.get("article_path")
        if not isinstance(path,str) or not re.fullmatch(r"stories/[a-z0-9-]+\.html",path):
            continue
        if row.get("category") not in CATEGORIES:continue
        if row.get("editorial_ready") is not True:continue
        try:
            t=datetime.fromisoformat(str(row.get("updated_at") or row.get("published_at","")).replace("Z","+00:00"))
        except ValueError:continue
        if t.tzinfo is None:continue
        age=now-t.astimezone(timezone.utc)
        if not -timedelta(minutes=15)<=age<=timedelta(hours=6,minutes=20):
            continue
        url=SITE+path
        if url in seen:continue
        chosen.append(url);seen.add(url)
        categories.add(row["category"])
        if len(chosen)>=55:break
    if not chosen:return []
    # These edited news directories genuinely change whenever source records do.
    links=[SITE,SITE+"categories/topics.html"]
    links += [SITE+"categories/"+CATEGORIES[c]+".html" for c in sorted(categories)]
    return links+chosen

def main():
    # The deployed proof file MUST be publicly readable and must match exactly.
    expected=KEY
    actual=fetch_text(KEY_PATH).strip()
    if actual!=expected:
        raise RuntimeError("IndexNow key is not yet live; no URL submission")
    data=json.loads(fetch_text(NEWS_PATH))
    urls=changed_urls(data,datetime.now(timezone.utc))
    if not urls:
        print("No newly published relevant article URLs: no IndexNow submission.")
        return
    if len(urls)>100 or any(urlsplit(u).hostname!=HOST or not u.startswith(SITE) for u in urls):
        raise RuntimeError("Rejecting out-of-domain or excessive URL list")
    payload={"host":HOST,"key":KEY,"keyLocation":KEY_PATH,"urlList":urls}
    req=Request(API,data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type":"application/json; charset=utf-8",
                 "User-Agent":"UKLiveBrief-IndexNow-Notifier/1.0"},
        method="POST")
    with urlopen(req,timeout=30) as response:
        status=response.status
    if status not in (200,202):raise RuntimeError("IndexNow did not accept URL notice")
    print("IndexNow request accepted:",status,"changed URLs:",len(urls),
          "articles:",sum("/stories/" in u for u in urls))
    print("IndexNow acceptance does not mean search indexing or visitor traffic.")

if __name__=="__main__":
    main()

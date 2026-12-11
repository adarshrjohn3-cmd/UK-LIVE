#!/usr/bin/env python3
"""Static sponsor booking slots, expiring campaigns, RSS and optional AdSense verification."""
import datetime as dt
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from email.utils import format_datetime

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
TODAY=dt.datetime.now(dt.timezone.utc).date()
HOST="https://www.uklivebrief.co.uk/"
CATS={"immigration":"Immigration","uk-news":"UK News","business":"Business",
      "rule-changes":"Rule Changes","traffic":"Traffic","entertainment":"Entertainment"}

def safe_link(value):
    try:
        u=urlsplit(value)
        return u.scheme=="https" and bool(u.hostname) and not u.username and not u.password
    except (TypeError,ValueError):
        return False

def campaigns():
    raw=json.loads((ROOT/"config/campaigns.json").read_text())
    if not isinstance(raw.get("campaigns"),list):raise ValueError("Campaign list must be an array")
    result=[];seen=set()
    for entry in raw["campaigns"]:
        if not isinstance(entry,dict):raise ValueError("Invalid campaign")
        key=entry.get("id","")
        if not isinstance(key,str) or not re.fullmatch(r"[a-z0-9-]{3,55}",key) or key in seen:
            raise ValueError("Repeated or invalid campaign id")
        seen.add(key)
        start=dt.date.fromisoformat(entry["start_date"])
        end=dt.date.fromisoformat(entry["end_date"])
        if start>end:raise ValueError("Invalid campaign dates")
        if entry.get("placement") not in ("home","category","article"):raise ValueError("Invalid placement")
        if entry.get("category") and entry["category"] not in CATS.values():raise ValueError("Invalid category")
        if not safe_link(entry.get("url","")):raise ValueError("Advertiser destination must use HTTPS")
        if not all(isinstance(entry.get(field),str) and entry[field].strip() for field in ("name","headline","description")):
            raise ValueError("Missing advertiser creative")
        if type(entry.get("approved")) is not bool or type(entry.get("payment_confirmed")) is not bool:
            raise ValueError("Approval and payment must be explicit booleans")
        if entry["approved"] and entry["payment_confirmed"] and start<=TODAY<=end:result.append(entry)
    return result,len(raw["campaigns"])

def ad_html(c):
    text=lambda k,n:escape(" ".join(c[k].split())[:n])
    url=escape(c["url"],quote=True)
    return ('<aside class="ad-placement container" aria-label="Advertisement">'
        '<span class="ad-placement__label">ADVERTISEMENT · PAID SPONSORSHIP</span>'
        '<h2>'+text("headline",130)+'</h2><p>'+text("description",290)+'</p>'
        '<p>Advertiser: '+text("name",90)+'</p>'
        '<a href="'+url+'" rel="sponsored noopener noreferrer" target="_blank">VISIT ADVERTISER ↗</a></aside>')

def replace_once(path,needle,addition):
    doc=path.read_text(encoding="utf-8")
    if needle not in doc:raise ValueError("Cannot locate sponsor position on "+str(path))
    path.write_text(doc.replace(needle,addition+"\n"+needle,1),encoding="utf-8")

def install_sponsors(active):
    home=[ad_html(c) for c in active if c["placement"]=="home"]
    if not home:
        home=['<aside class="ad-placement ad-placement--house container" aria-label="Advertising enquiries">'
              '<div><span class="ad-placement__label">ADVERTISE WITH UK LIVE BRIEF</span>'
              '<p>Promote a relevant organisation with a clearly labelled sponsorship.</p></div>'
              '<a href="advertise.html">ENQUIRE ABOUT ADVERTISING ↗</a></aside>']
    replace_once(SITE/"index.html",'<section class="today-rules-section"','\n'.join(home))
    for path in (SITE/"categories").glob("*.html"):
        cat=CATS.get(path.stem)
        matches=[ad_html(c) for c in active if c["placement"]=="category" and
                 (not c.get("category") or c["category"]==cat)]
        if matches:replace_once(path,'<section class="container category-results"',"\\n".join(matches))
    # Article campaigns are explicitly site-wide. No category targeting is inferred.
    matches=[ad_html(c) for c in active if c["placement"]=="article" and not c.get("category")]
    if matches:
        for path in (SITE/"stories").glob("*.html"):
            replace_once(path,"</main>","\n".join(matches))

def make_rss():
    doc=json.loads((SITE/"data/news.json").read_text())
    root=ET.Element("rss",version="2.0")
    channel=ET.SubElement(root,"channel")
    for k,v in (("title","UK Live Brief"),("link",HOST),
                ("description","UK news briefs explained clearly, with original sources."),
                ("language","en-gb")):ET.SubElement(channel,k).text=v
    limit=0
    # Syndicate editorial news, not dozens of transient roadworks. Readers can
    # still find travel updates on the website under Travel.
    editorial=[row for row in doc.get("items",[]) if row.get("category")!="Traffic"]
    editorial.sort(key=lambda row: str(row.get("published_at") or ""),reverse=True)
    for row in editorial:
        path=row.get("article_path","")
        if not isinstance(path,str) or not re.fullmatch(r"stories/[a-z0-9-]+\.html",path):continue
        url=HOST+path
        item=ET.SubElement(channel,"item")
        for k,v in (("title",str(row.get("title",""))[:220]),("link",url),
                    ("description",str(row.get("abstract") or row.get("brief") or "")[:420]),
                    ("category",str(row.get("category",""))[:50])):
            ET.SubElement(item,k).text=v
        ET.SubElement(item,"guid",isPermaLink="true").text=url
        try:
            date=dt.datetime.fromisoformat(row["published_at"].replace("Z","+00:00"))
            ET.SubElement(item,"pubDate").text=format_datetime(date)
        except (KeyError,TypeError,ValueError):pass
        limit+=1
        if limit>=60:break
    (SITE/"feed.xml").write_bytes(ET.tostring(root,encoding="utf-8",xml_declaration=True))

def adsense_verification():
    raw=os.getenv("ADSENSE_PUBLISHER_ID","").strip()
    if not raw:return False
    if not re.fullmatch(r"(?:ca-)?pub-[0-9]{16}",raw):raise ValueError("Invalid AdSense publisher ID")
    pub=raw.replace("ca-pub-","pub-")
    tag='<meta name="google-adsense-account" content="ca-'+pub+'">'
    for path in SITE.rglob("*.html"):
        page=path.read_text(encoding="utf-8")
        if "</head>" not in page:raise ValueError("Missing HTML head on "+str(path))
        path.write_text(page.replace("</head>",tag+"</head>",1),encoding="utf-8")
    (SITE/"ads.txt").write_text("google.com, "+pub+", DIRECT, f08c47fec0942fa0\n")
    return True # verification only, no active Google ad requests

def main():
    active,total=campaigns()
    install_sponsors(active)
    make_rss()
    verified=adsense_verification()
    print("Sponsor campaigns configured:",total,"live:",len(active),
          "| RSS ready | AdSense verification:",verified,"| ad scripts: zero")
if __name__=="__main__":
    main()

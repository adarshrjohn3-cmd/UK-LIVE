#!/usr/bin/env python3
"""Current UK political headlines and Google Trends UK search terms.

A news headline is always attributed to its original publisher.  Google
search interest is not evidence of a news event, and cannot be used to
assert a claim about a political person or party.
"""
import datetime as dt
import json
import urllib.parse
import xml.etree.ElementTree as ET

try:
    from . import fetch_news as core
except ImportError:
    import fetch_news as core

UTC = dt.timezone.utc
TRENDS_URL = "https://trends.google.com/trending/rss?geo=GB"
TRENDS_PAGE = "https://trends.google.com/trending?geo=GB"
POLITICS_RSS = (
    ("BBC News", "https://feeds.bbci.co.uk/news/politics/rss.xml"),
    ("The Guardian", "https://www.theguardian.com/politics/rss"),
)
PUBLISHER_HOSTS = {
    "BBC News": {"www.bbc.co.uk", "bbc.co.uk", "www.bbc.com", "bbc.com"},
    "The Guardian": {"www.theguardian.com", "theguardian.com"},
}


def _recent(value, now, hours):
    timestamp = core.date(value)
    if not timestamp:
        return None
    when = dt.datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    age = (now - when).total_seconds()/3600
    return timestamp if -1 <= age <= hours else None


def official_politics(now):
    """Read official GOV.UK government news; clearly label government claims."""
    rows=[]
    for org,label in (
        ("prime-ministers-office-10-downing-street", "Prime Minister's Office"),
        ("cabinet-office", "Cabinet Office"),
    ):
        query = urllib.parse.urlencode({
          "filter_organisations":org,
          "filter_content_store_document_type":["news_story","press_release"],
          "count":45,
          "order":"-public_timestamp",
          "fields":["title","description","link","public_timestamp"],
        },doseq=True)
        raw=json.loads(core.fetch("https://www.gov.uk/api/search.json?"+query))
        for item in raw.get("results",[]):
            if not isinstance(item,dict):continue
            title=core.tidy(item.get("title"))
            published=_recent(item.get("public_timestamp"),now,14*24)
            path=item.get("link") or ""
            url=("https://www.gov.uk"+path) if path.startswith("/government/news/") else path
            if not (title and published and url.startswith("https://www.gov.uk/government/news/")):
                continue
            row={"title":title,"url":url,"source":"GOV.UK / "+label,
                 "category":"Politics","published_at":published,
                 "kind":"Official government announcement",
                 "note":"This is the government's published position, not independent verification of each claim."}
            desc=core.tidy(item.get("description"))
            if desc:row["abstract"]=desc
            rows.append(row)
    return rows


def publisher_politics(now):
    """Only RSS titles and original links: never copy article bodies or photos."""
    rows=[]
    for publisher,feed in POLITICS_RSS:
        try:
            root=ET.fromstring(core.fetch(feed))
        except (OSError,ValueError,ET.ParseError) as exc:
            print("Politics feed unavailable",publisher,type(exc).__name__)
            continue
        for item in root.findall("./channel/item")[:35]:
            title=core.tidy(item.findtext("title"))
            url=(item.findtext("link") or "").strip()
            published=_recent(item.findtext("pubDate"),now,14*24)
            host=urllib.parse.urlsplit(url).hostname
            if (not title or not published or host not in PUBLISHER_HOSTS[publisher]
                    or not url.startswith("https://")):continue
            rows.append({"title":title,"url":url,"source":publisher,
                "category":"Politics","published_at":published,
                "kind":"Publisher headline",
                "note":"Credited headline only; the complete report is owned by the original publisher."})
    return rows


def trending_uk(now):
    """Google Trends UK feed: search topics, not independently verified news."""
    root=ET.fromstring(core.fetch(TRENDS_URL))
    ht="{https://trends.google.com/trending/rss}"
    items=[]
    seen=set()
    for node in root.findall("./channel/item")[:45]:
        title=core.tidy(node.findtext("title"))[:105]
        published=_recent(node.findtext("pubDate"),now,36)
        volume=core.tidy(node.findtext(ht+"approx_traffic"))[:25]
        key=title.casefold()
        if not title or not published or key in seen:
            continue
        seen.add(key)
        items.append({"title":title,"published_at":published,
                      "source":"Google Trends · United Kingdom",
                      "approx_searches":volume if volume else None,
                      "url":TRENDS_PAGE})
        if len(items)>=15:break
    return items

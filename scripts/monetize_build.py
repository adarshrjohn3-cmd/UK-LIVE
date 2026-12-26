#!/usr/bin/env python3
"""Static sponsor booking slots, expiring campaigns, RSS and optional AdSense verification."""
import datetime as dt
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.parse import urlsplit, quote
from xml.etree import ElementTree as ET
from email.utils import format_datetime
try:
    from .photo_rights import is_reviewed_photo
except ImportError:
    from photo_rights import is_reviewed_photo

MEDIA_NS="http://search.yahoo.com/mrss/"
ET.register_namespace("media", MEDIA_NS)

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
TODAY=dt.datetime.now(dt.timezone.utc).date()
HOST="https://www.uklivebrief.co.uk/"
CATS={"immigration":"Immigration","uk-news":"UK News","business":"Business",
      "rule-changes":"Rule Changes","traffic":"Traffic","entertainment":"Entertainment","politics":"Politics"}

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
    local_image=""
    supplied=c.get("image_path","")
    if supplied:
        if not isinstance(supplied,str) or not re.fullmatch(r"assets/sponsor-creatives/[a-z0-9-]+\.(?:png|jpg|jpeg|webp)", supplied):
            raise ValueError("Sponsor image must be a local, reviewed image file")
        file=SITE/supplied
        if not file.is_file() or file.stat().st_size>2_000_000:
            raise ValueError("Sponsor image must be a published file under 2 MB")
        local_image='<img class="ad-placement__image" src="/'+escape(supplied,quote=True)+'" alt="'+text("name",90)+' advertisement image" loading="lazy" decoding="async">'
    return ('<aside class="ad-placement container" aria-label="Advertisement">'
        '<span class="ad-placement__label">ADVERTISEMENT · PAID SPONSORSHIP</span>'
        +local_image+
        '<h2>'+text("headline",130)+'</h2><p>'+text("description",290)+'</p>'
        '<p>Advertiser: '+text("name",90)+'</p>'
        '<a href="'+url+'" rel="sponsored noopener noreferrer" target="_blank">VISIT ADVERTISER ↗</a></aside>')

def replace_once(path,needle,addition):
    doc=path.read_text(encoding="utf-8")
    if needle not in doc:raise ValueError("Cannot locate sponsor position on "+str(path))
    path.write_text(doc.replace(needle,addition+"\n"+needle,1),encoding="utf-8")

def house_ad_html(placement,category=None):
    """A genuine price-led enquiry slot; does not imply a paid advert or promise traffic."""
    packages={
        "home":("Homepage display","£15","£39","home"),
        "category":("Targeted category banner","£9","£25","category"),
        "article":("Article-page banner","£19","£49","articles")
    }
    title,week,month,key=packages[placement]
    params="placement="+key+"&duration=7"
    if category:
        params+="&category="+quote(category)
    link=("advertise.html" if placement=="home" else "../advertise.html")
    if placement=="article":
        link="../advertise.html"
    href=escape(link+"?"+params+"#request-quote",quote=True)
    description=("Reach readers browsing "+category+" updates." if category else
        "Introduce your business alongside independent, source-linked UK news.")
    return ('<aside class="ad-placement ad-placement--house container" '
            'aria-label="Advertising space available">'
            '<div><span class="ad-placement__label">ADVERTISING SPACE AVAILABLE · UK LIVE BRIEF</span>'
            '<h2>'+title+' · from '+week+' for 7 days</h2>'
            '<p>'+escape(description)+' 28 days: '+month+
            '. No guaranteed views or sales. All ads require editorial separation and review.</p>'
            '</div><a href="'+href+'">ENQUIRE ABOUT THIS SPACE ↗</a></aside>')


def install_sponsors(active):
    home=[ad_html(c) for c in active if c["placement"]=="home"]
    if not home:
        home=[house_ad_html("home")]
    replace_once(SITE/"index.html",'<section class="today-rules-section"',"\n".join(home))

    for path in (SITE/"categories").glob("*.html"):
        cat=CATS.get(path.stem)
        if not cat:
            continue
        matches=[ad_html(c) for c in active if c["placement"]=="category" and
                 (not c.get("category") or c["category"]==cat)]
        if not matches:
            matches=[house_ad_html("category",cat)]
        replace_once(path,'<section class="container category-results"',"\n".join(matches))

    # A booked article banner runs site-wide; otherwise show one house enquiry slot
    # below the article. Never mix house and paid article campaigns in the same slot.
    matches=[ad_html(c) for c in active if c["placement"]=="article" and not c.get("category")]
    if not matches:
        matches=[house_ad_html("article")]
    for path in (SITE/"stories").glob("*.html"):
        replace_once(path,"</main>","\n".join(matches))


def generate_payment_links():
    """Make Stripe-hosted checkout links visible only after explicit configuration."""
    raw=json.loads((ROOT/"config/payment-links.json").read_text(encoding="utf-8"))
    rows=raw.get("links",[])
    if not isinstance(rows,list):raise ValueError("Invalid payment links configuration")
    entries=[];seen=set()
    for row in rows:
        if not isinstance(row,dict):raise ValueError("Invalid payment link")
        package=row.get("package")
        days=row.get("days")
        url=row.get("url","")
        if package not in ("category","home","articles") or days not in (7,28):
            raise ValueError("Unknown payment package")
        if (package,days) in seen:raise ValueError("Duplicate payment package")
        seen.add((package,days))
        if not isinstance(url,str):raise ValueError("Invalid payment URL")
        parsed=urlsplit(url)
        if (parsed.scheme!="https" or parsed.hostname!="buy.stripe.com" or
            parsed.username or parsed.password or parsed.query or parsed.fragment or not parsed.path.strip("/")):
            raise ValueError("Only a plain buy.stripe.com Stripe Payment Link is allowed")
        if row.get("active") is True:
            entries.append({"package":package,"days":days,"url":url,"active":True})
    (SITE/"data/payment-links.json").write_text(json.dumps({"links":entries},indent=2)+"\n",encoding="utf-8")
    return len(entries)

def build_review_pages(active):
    """Generate non-indexed public review links for actual approved paid campaigns."""
    folder=SITE/"advertiser-reviews"
    folder.mkdir(exist_ok=True)
    reviews=[]
    for entry in active:
        identifier=entry["id"]
        if not re.fullmatch("[a-z0-9-]{3,55}",identifier):continue
        live_url=HOST+"advertiser-reviews/"+identifier+".html"
        approval_subject=quote("UK Live Brief - advert approved - "+identifier)
        revision_subject=quote("UK Live Brief - correction requested - "+identifier)
        approval_body=quote("I approve the advertisement currently published at "+live_url+"\n\nMy name: ")
        revision_body=quote("Please make these changes to my advertisement at "+live_url+"\n\nCorrections: ")
        review=(
            '<!doctype html><html lang="en-GB"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex,nofollow">'
            '<title>Review your advertisement | UK Live Brief</title>'
            '<link rel="stylesheet" href="../assets/styles.css">'
            '<link rel="stylesheet" href="../assets/monetization.css"></head>'
            '<body><main class="container ad-review-block">'
            '<p><a href="../advertise.html">UK LIVE BRIEF · ADVERTISER REVIEW</a></p>'
            '<h1>Review your advertisement</h1>'
            '<p>Please check your brand name, wording, logo and destination URL. '
            'Reply to approve or request corrections. This page contains no private account information.</p>'
            +ad_html(entry)+
            '<div class="ad-review-actions">'
            '<a href="mailto:uklivebrief@gmail.com?subject='+approval_subject+'&body='+approval_body+'">'
            'APPROVE THIS ADVERTISEMENT ↗</a>'
            '<a href="mailto:uklivebrief@gmail.com?subject='+revision_subject+'&body='+revision_body+'">'
            'REQUEST AN EDIT ↗</a></div>'
            '<p>Reasonable corrections are included during your agreed booking. '
            'Substantial changes may need a further suitability review.</p>'
            '</main></body></html>')
        (folder/(identifier+".html")).write_text(review,encoding="utf-8")
        rev=entry.get("creative_revision",1)
        if type(rev) is not int or rev<1 or rev>999:
            raise ValueError("Creative revision must be a positive integer")
        reviews.append({"id":identifier,"url":live_url,"revision":rev})
    (SITE/"data/sponsor-reviews.json").write_text(
        json.dumps({"campaigns":reviews},indent=2)+"\n",encoding="utf-8")
    return len(reviews)

def make_rss():
    doc=json.loads((SITE/"data/news.json").read_text())
    root=ET.Element("rss",version="2.0")
    channel=ET.SubElement(root,"channel")
    for k,v in (("title","UK Live Brief"),("link",HOST),
                ("description","UK news briefs explained clearly, with original sources."),
                ("language","en-gb")):ET.SubElement(channel,k).text=v
    limit=0
    # Only syndicate evidence-backed articles. Routine public notices, listings,
    # traffic snapshots and publisher-link briefs should not masquerade as news.
    editorial=[row for row in doc.get("items",[]) if row.get("editorial_ready") is True]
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
        # Media RSS is additive: stable GUIDs and original publication dates stay unchanged.
        # Only add verified, attributable image records, never unreviewed feed media.
        if is_reviewed_photo(row):
            media_url=row["image_url"]
            local=row.get("image_local","")
            if local and (SITE/local).is_file():
                media_url=HOST+local
                ET.SubElement(item,"enclosure",url=media_url,type="image/webp",length=str((SITE/local).stat().st_size))
            content=ET.SubElement(item,"{"+MEDIA_NS+"}content",url=media_url,medium="image")
            ET.SubElement(content,"{"+MEDIA_NS+"}credit",role="photographer").text=row["image_credit"]
            ET.SubElement(content,"{"+MEDIA_NS+"}description",type="plain").text=(row.get("editorial_photo_caption") or "Illustrative archive photograph, not event evidence.")+" Photo: "+row["image_credit"]+" · "+row["image_license"]+" · "+row["image_source"]
            ET.SubElement(content,"{"+MEDIA_NS+"}license",href=row["image_license_url"]).text=row["image_license"]
            ET.SubElement(item,"{"+MEDIA_NS+"}thumbnail",url=media_url)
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
    checkout_count=generate_payment_links()
    review_count=build_review_pages(active)
    make_rss()
    verified=adsense_verification()
    print("Sponsor campaigns configured:",total,"live:",len(active),
          "| RSS ready | hosted checkouts:",checkout_count,"| advertiser review pages:",review_count,
          "| AdSense verification:",verified,"| ad scripts: zero")
if __name__=="__main__":
    main()

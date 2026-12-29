#!/usr/bin/env python3
"""Build original, readable UK Live Brief pages from public facts and licensed GOV.UK excerpts.

- GOV.UK content is licensed under OGL v3 except where stated.
- Film-News.co.uk content is copyright; never republish beyond permitted title / first sentence.
- Each story has a separate local page, distinct verified abstract, date and source provenance.
- Externally provided text is HTML-escaped; no third-party HTML is inserted into site.
"""
from __future__ import annotations
import concurrent.futures
import datetime as dt
import hashlib
from html import escape, unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import urllib.parse
import urllib.request
try:
    from .photo_enrich import FALLBACK_PHOTOS
    from .photo_rights import reviewed_photo, is_reviewed_photo, replace_photo, cached_path, source_file
except ImportError:
    from photo_enrich import FALLBACK_PHOTOS
    from photo_rights import reviewed_photo, is_reviewed_photo, replace_photo, cached_path, source_file


ROOT=Path(__file__).resolve().parents[1]
FEED=ROOT/"site"/"data"/"news.json"
OUT=ROOT/"site"/"stories"
CATS=ROOT/"site"/"categories"
BASE="https://www.uklivebrief.co.uk/"
OGL="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"
TOPICS={"Immigration":"immigration","UK News":"uk-news","Rule Changes":"rule-changes","Entertainment":"entertainment","Traffic":"traffic","Business":"business","Politics":"politics"}
TITLES={"Immigration":"UK Immigration & Visa News","UK News":"Latest UK News","Rule Changes":"UK Law & Rule Changes","Entertainment":"UK Entertainment News","Traffic":"London Traffic Updates, Road Closures and Roadworks","Business":"UK Business News & Founders","Politics":"UK Politics, Parliament & Government News"}
CATEGORY_HEADINGS={
    "Immigration":"Latest UK immigration and visa updates",
    "UK News":"Latest UK news and official updates",
    "Rule Changes":"Latest UK legislation and rule changes",
    "Entertainment":"Recent entertainment and film news",
    "Traffic":"Latest London traffic and travel reports",
    "Business":"Latest UK business and founder news",
    "Politics":"Latest UK politics, Parliament and government headlines"
}
CATEGORY_DESCRIPTIONS={
    "Immigration":"Latest UK immigration and visa news, including official rule changes and Home Office updates. Clear summaries, publication dates and original sources.",
    "UK News":"Read the latest UK news from official sources, including government updates and national statistics. Plain-English briefs with original links.",
    "Rule Changes":"Follow UK law and government rule changes, from published legislation to new proposals. Check effective dates, exceptions and original sources.",
    "Entertainment":"UK entertainment news and film headlines in concise, attributed briefs. Check the publisher's original report for full details.",
    "Traffic":"Check London traffic, road closures and roadworks by street or borough, including the A1080 in Haringey. Confirm conditions with TfL before leaving.",
    "Business":"UK business news, small-business updates, founder stories and government announcements. Practical context with links to original sources.",
    "Politics":"Recent UK political and parliamentary news from attributed publishers and official government releases. Check sources and publication dates."
}
CATEGORY_INTROS={
    "Immigration":"Read updates on UK immigration, visas, settlement and new Home Office guidance. We link to original publications and distinguish a rule being announced from a rule taking effect. Check the relevant official guidance for eligibility and application decisions.",
    "UK News":"Browse the latest UK news reported in official announcements and national statistics releases. Each news brief explains the verified headline in plain English, with the source and its publication date so you can check further details.",
    "Rule Changes":"Find summaries of UK legislation, proposed policy changes and newly published government rules. Publication does not always mean a change has taken effect: look for commencement dates, exceptions and the nations covered.",
    "Entertainment":"Explore original UK Live Brief film reporting, cinema releases and box-office updates, with clearly attributed sources.",
    "Traffic":"Review recent London traffic and travel updates from Transport for London, including closures, roadworks and incidents. Conditions can change quickly. Confirm the latest information with TfL before setting off.",
    "Business":"Follow UK business news, government announcements, small-business opportunities and founder stories. We distinguish an official announcement from independent business advice and link to the underlying sources.",
    "Politics":"Follow Westminster, Parliament and political developments through official announcements and credited independent publisher headlines. Government statements are attributed, and source dates are shown."
}
HEADERS={"User-Agent":"UKLiveBrief/2.1 (https://www.uklivebrief.co.uk/; government content under OGL)",
         "Accept":"application/json"}
class Paragraphs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks=[];self.parts=[];self.depth=0;self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ("script","style","nav","svg","form"):self.skip+=1
        if tag in ("p","li","h2","h3") and self.skip==0:
            self.depth+=1;self.parts=[]
        if tag=="br" and self.depth and not self.skip:self.parts.append(" ")
    def handle_endtag(self,tag):
        if tag in ("script","style","nav","svg","form") and self.skip:self.skip-=1
        if tag in ("p","li","h2","h3") and self.depth:
            val=re.sub(r"\s+"," ","".join(self.parts)).strip()
            if len(val)>40 and not any(c in val.lower() for c in ("cookie policy","subscribe to","print this page")):
                self.blocks.append(val[:820])
            self.parts=[];self.depth=max(0,self.depth-1)
    def handle_data(self,s):
        if self.depth and not self.skip:self.parts.append(s)
def text(s,limit=1600):
    raw=re.sub(r"<[^>]*>"," ",str(s or ""))
    return re.sub(r"\s+"," ",unescape(raw)).strip()[:limit]
def slug(entry):
    title=re.sub(r"[^a-z0-9]+","-",text(entry.get("title",""),120).lower()).strip("-")[:74].strip("-")
    sig=hashlib.sha256((entry.get("url","")+entry.get("title","")+("Business" if entry.get("category")=="Business" else "")).encode()).hexdigest()[:10]
    return (title or "update")+"-"+sig
def _informative_source_paragraph(value, lead=""):
    """Choose useful facts, not navigation, geographic indexes or editor boilerplate."""
    value=text(value,680)
    low=value.lower()
    if any(mark in value for mark in ("“","”",chr(34))) or re.search(r"\b(copyright|all rights reserved|quoted from|permission of)\b",low):
        return False
    if len(value)<78 or (lead and low==text(lead,680).lower()):
        return False
    if low.startswith(("the metropolitan boroughs within","the counties of ","the districts of ",
                       "the administrative counties of ","the unitary authorities of ",
                       "the traffic area includes ","find out more about ","sign up for ",
                       "print this page","the following areas ","this guidance applies to")):
        return False
    if any(x in low for x in ("cookie policy","click here to","share this page",
                              "all content is available under","you can change your cookie settings",
                              "press office contact","notes to editors","media enquiries only",
                              "follow us on social media")):
        return False
    # A long comma-separated list of localities is not a news event.
    if value.count(",")>=5 and len(re.findall(r"\b(will|has|have|said|announced|received|agreed|confirmed|increased|reduced|published|must|are|is)\b",low))==0:
        return False
    return True


def source_read(entry):
    """Enrich factual reporting with substantive GOV.UK body text, where available."""
    url=str(entry.get("url",""))
    parts=urllib.parse.urlsplit(url)
    if parts.hostname not in ("www.gov.uk","gov.uk") or not parts.path:return {}
    url="https://www.gov.uk/api/content"+parts.path
    try:
        req=urllib.request.Request(url,headers=HEADERS)
        with urllib.request.urlopen(req,timeout=9) as f:
            data=json.loads(f.read(320000))
        if not isinstance(data,dict):return {}
        details=data.get("details") or {}
        if not isinstance(details,dict):details={}
        desc=text(data.get("description") or entry.get("abstract"),460)
        body=details.get("body") or ""
        if not body and isinstance(details.get("parts"),list):
            body="".join(str(x.get("body","")) for x in details["parts"] if isinstance(x,dict))
        parser=Paragraphs()
        parser.feed(body[:135000])
        unique=[];seen=set()
        for para in parser.blocks:
            para=text(para,680)
            if not _informative_source_paragraph(para,desc):continue
            key=para.lower()
            if key in seen:continue
            seen.add(key)
            unique.append(para)
            if len(unique)>=9:break
        return {"abstract":desc,"official_extracts":unique[:7],
                "gov_content_type":data.get("document_type",""),
                "updated_at":data.get("public_updated_at")}
    except Exception as exc:
        print("Source content unavailable:",parts.path[:85],type(exc).__name__)
        return {}


def load_evidence(entries):
    """Enrich actual news first so high-volume guidance feeds cannot crowd it out."""
    eligible=[x for x in entries if x.get("source","").startswith("GOV.UK")
              and x.get("url","").startswith("https://www.gov.uk/")]
    first=[x for x in eligible if urllib.parse.urlsplit(x["url"]).path.startswith("/government/news/")]
    other=[x for x in eligible if x not in first]
    selected=(first+other)[:125]
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        result=list(pool.map(source_read,selected))
    for entry,metadata in zip(selected,result):
        if not metadata:continue
        if metadata.get("abstract") and entry.get("category")!="Business":
            entry["abstract"]=metadata["abstract"]
        if entry.get("category")=="Business" and metadata.get("abstract"):
            entry["official_description"]=text(metadata["abstract"],390)
        entry["official_extracts"]=metadata.get("official_extracts") or []
        entry["gov_content_type"]=metadata.get("gov_content_type") or ""
        entry["source_last_updated"]=metadata.get("updated_at")


def editorial_ready(e):
    """Only full GOV.UK news releases with substantive evidence become indexed articles.

    Guidance, registers, recurring notices, legislation listings, transport
    snapshots and third-party single-sentence feeds stay useful source notices,
    not synthetic reporting designed to rank in Google.
    """
    if re.match(r"^(have your say|call for evidence|consultation[: ])",str(e.get("title","")),re.I):
        return False
    if e.get("category") not in ("UK News","Immigration","Business","Politics"):
        return False
    url=str(e.get("url",""))
    path=urllib.parse.urlsplit(url).path
    if not path.startswith("/government/news/") or urllib.parse.urlsplit(url).hostname not in ("www.gov.uk","gov.uk"):
        return False
    abstract=text(e.get("official_description") or e.get("abstract"),480)
    paragraphs=e.get("official_extracts") or []
    return bool(len(abstract)>=65 and
                any(_informative_source_paragraph(para,abstract) for para in paragraphs))


def snippet(entry):
    category=entry.get("category","UK News")
    abstract=text(entry.get("abstract"),460)
    note=text(entry.get("note"),370)
    if category=="Business":
        official=text(entry.get("official_description"),190)
        return ("GOV.UK summary: "+official) if official else (note or "An official UK business announcement. Check the publisher’s source for the full details.")
    if entry.get("rule_detail"):return text(entry.get("rule_detail"),460)
    if category=="Traffic":return text(entry.get("traffic_detail"),460) or note or "TfL has listed a disruption; check live travel status."
    if category=="Politics" and entry.get("kind")=="Publisher headline":
        return "UK Live Brief's short political briefing based on a report from " + text(entry.get("source"),75) + ". Source and publication date are credited."
    if category=="Entertainment":return text(entry.get("brief"),350) or "The publisher has listed this story. Read its original report for the full details."
    if abstract:return abstract
    if category=="Rule Changes":return "A legislative document has been published. Its publication date is not necessarily when its rules take effect."
    return note or "This news item appears in an official feed. The original source is linked below."
def date_label(value):
    try:
        when=dt.datetime.fromisoformat(str(value).replace("Z","+00:00"))
        return when.strftime("%-d %B %Y")
    except (TypeError,ValueError):return "Date not provided"
def seo_browser_title(raw):
    """Short browser title for traffic snapshots; leave full factual H1 intact."""
    full=text(raw,180)
    if not full.lower().startswith("london traffic:"):
        limit=60-len(" | UK Live Brief")
        if len(full)<=limit:
            return full
        # Keep the beginning and the distinguishing end of long headlines.
        # Two official stories may share their first 45 characters but report
        # different developments; cutting only the start creates duplicate SEO titles.
        words=full.split()
        tail=" ".join(words[-3:])
        if len(tail)>limit//2:tail=" ".join(words[-2:])
        if len(tail)>limit//2:tail=words[-1][-min(len(words[-1]),limit//2):]
        space=max(12,limit-len(tail)-2)
        beginning=full[:space].rsplit(" ",1)[0].rstrip(",:; -")
        return (beginning+"… "+tail)[:limit]
    traffic=full.split(":",1)[1].strip()
    subject=traffic.split(" — ",1)[0].strip()
    issue=traffic.rsplit(" — ",1)[-1].strip() if " — " in traffic else "Update"
    # Postcodes and multiple boroughs belong in the story body, not the browser tab.
    road=re.sub(r"\s*\([^)]*\)","",subject).strip()
    road=re.sub(r"\s+"," ",road).title()
    issue=issue[:20].strip()
    short=f"{road}: {issue}"
    max_length=60-len(" | UK Live Brief")
    if len(short)>max_length:
        road_max=max(16,max_length-len(issue)-2)
        road=road[:road_max].rsplit(" ",1)[0] if len(road)>road_max else road
        short=f"{road}: {issue}"
    return short[:max_length].strip(" -:")

STORY_RESPONSIVE_CSS = """
/* Shared article layout, loaded after the newspaper theme. */
body.news-story-page main{width:100%;min-width:0}
body.news-story-page .primary-nav__inner,body.news-story-page .edition-quick-nav__inner{min-width:0;max-width:100%;overflow-x:auto;justify-content:flex-start}
body.news-story-page #main>.container,body.news-story-page #main>.article-shell{width:min(1120px,calc(100% - 64px));max-width:1120px;margin-inline:auto;min-width:0}
body.news-story-page #main .article-header,body.news-story-page #main .story-breadcrumb,body.news-story-page #main .article-figure{width:100%;max-width:900px;margin-inline:auto;min-width:0}
body.news-story-page #main .article-header h1{font-size:clamp(32px,4.5vw,60px);line-height:1.12;overflow-wrap:break-word;text-align:left}
body.news-story-page #main .article-deck{max-width:100%;text-align:left}
body.news-story-page #main .article-figure img{display:block;width:100%;max-width:100%;height:clamp(220px,38vw,430px);object-fit:cover}
body.news-story-page #main .article-layout{display:block;width:100%;min-width:0}
body.news-story-page #main .article-body,body.news-story-page #main .ilr-report__body{width:100%;max-width:780px;margin-inline:auto;min-width:0;text-align:left}
body.news-story-page #main .article-sidebar{position:static;max-width:780px;margin:32px auto 0;min-width:0}
body.news-story-page #main .article-body h2,body.news-story-page #main .ilr-report__body h2{font-size:clamp(25px,3vw,34px);line-height:1.2;overflow-wrap:break-word}
body.news-story-page #main .article-body p,body.news-story-page #main .ilr-report__body p{line-height:1.8;overflow-wrap:break-word}
body.news-story-page #main a{overflow-wrap:anywhere}
body.news-story-page #main img,body.news-story-page #main svg{max-width:100%}
body.news-story-page #main .article-related{max-width:900px;margin-inline:auto;min-width:0}
@media(max-width:850px){
 body.news-story-page #main>.container,body.news-story-page #main>.article-shell{width:calc(100% - 40px);padding-inline:0}
 body.news-story-page #main .article-header,body.news-story-page #main .article-figure,body.news-story-page #main .article-body,body.news-story-page #main .ilr-report__body{max-width:none;width:100%;margin-inline:auto}
 body.news-story-page #main .article-header h1{font-size:clamp(31px,8.5vw,43px)}
 body.news-story-page #main .article-body p,body.news-story-page #main .ilr-report__body p{font-size:15px;line-height:1.75}
}
@media(max-width:480px){body.news-story-page #main>.container,body.news-story-page #main>.article-shell{width:calc(100% - 32px)}}
"""

def template(title,description,body,css="../assets/",canonical=None,social_image=None,article_schema=None,indexable=True):
    meta=escape(text(description,155),quote=True)
    url=f'<link rel="canonical" href="{escape(canonical,quote=True)}">' if canonical else ""
    og_url=f'<meta property="og:url" content="{escape(canonical,quote=True)}">' if canonical else ""
    og_type="article" if canonical and "/stories/" in canonical else "website"
    image_meta=""
    approved_editorial_preview = (canonical == BASE + FAMILY_AI_ARTICLE and social_image == BASE + FAMILY_AI_PATH)
    if approved_editorial_preview or (isinstance(social_image,str) and urllib.parse.urlsplit(social_image).hostname in ("upload.wikimedia.org","thumb.wikimedia.org") and social_image.startswith("https://")):
        image_meta='<meta property="og:image" content="'+escape(social_image,quote=True)+'"><meta name="twitter:image" content="'+escape(social_image,quote=True)+'">'
    card="summary_large_image" if image_meta else "summary"
    robots="index,follow,max-image-preview:large" if indexable else "noindex,follow"
    schema_html=""
    if isinstance(article_schema,dict) and canonical and "/stories/" in canonical:
        # Encode untrusted source metadata as JSON, not injected markup or script.
        safe_json=json.dumps(article_schema,ensure_ascii=True,separators=(",",":")).replace("<","\\u003c")
        schema_html='<script type="application/ld+json">'+safe_json+'</script>'
    story_page = bool(canonical and "/stories/" in canonical)
    story_class = " news-story-page" if story_page else ""
    responsive_style = "<style>"+STORY_RESPONSIVE_CSS+"</style>" if story_page else ""
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#29251f"><meta name="robots" content="{robots}"><title>{escape(seo_browser_title(title))} | UK Live Brief</title>
<meta name="description" content="{meta}">
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{escape(title,quote=True)}">
<meta property="og:description" content="{meta}">{og_url}{image_meta}
<meta name="twitter:card" content="{card}"><meta name="twitter:title" content="{escape(title,quote=True)}">
<meta name="twitter:description" content="{meta}">{url}{schema_html}
<link rel="icon" href="{css}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&amp;family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600;6..72,700&amp;family=Playfair+Display:wght@600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{css}styles.css"><link rel="stylesheet" href="{css}coverage.css"><link rel="stylesheet" href="{css}story.css"><link rel="stylesheet" href="{css}editorial.css"><link rel="stylesheet" href="{css}newsroom.css"><link rel="stylesheet" href="{css}monetization.css"><link rel="stylesheet" href="{css}newspaper.css"><link rel="stylesheet" href="{css}edition-pro.css"><link rel="stylesheet" href="{css}trending.css">
<script defer src="{css}uk-clock.js"></script>
<link rel="alternate" type="application/rss+xml" title="UK Live Brief news RSS" href="{css}../feed.xml">
{responsive_style}</head><body class="newspaper-edition{story_class}"><a class="skip" href="#main">Skip to article</a><div class="utility"><div class="container utility__inner"><span class="eyebrow utility__editorial">INDEPENDENT UK NEWS DESK</span><span>ORIGINAL SOURCES · VERIFIED DATES</span></div></div>
<header class="site-header"><div class="container masthead">
<div class="masthead__edition"><strong>UNITED KINGDOM EDITION</strong><small>Independent digital newspaper<br>Established 2026</small></div><a class="wordmark wordmark--newspaper" href="../" aria-label="UK Live Brief homepage"><span class="newspaper-wordmark__name">UK LIVE BRIEF</span><span class="newspaper-wordmark__strap">THE NEWS. THE FACTS. THE SOURCE.</span></a><a class="header-link" href="../contact.html">CONTACT THE NEWSROOM ↗</a>
</div></header><nav class="primary-nav" aria-label="Main navigation"><div class="container primary-nav__inner">
 <a class="primary-nav__home" href="../">HOME</a>
 <a href="../#headlines">HEADLINES</a><a href="../#latest">ALL STORIES</a>
 <a href="../categories/uk-news.html">UK NEWS</a>
  <a href="../categories/politics.html">POLITICS</a><a href="../categories/trending.html">TRENDING TODAY</a>
 <details class="nav-dropdown"><summary>IMMIGRATION <span aria-hidden="true">⌄</span></summary>
 <div class="nav-dropdown__menu">
 <a href="../categories/immigration.html#immigration-news">Immigration news</a>
 <span class="nav-dropdown__label">VISA &amp; SETTLEMENT GUIDES</span>
 <a href="../students.html">Student &amp; Graduate visas</a>
 <a href="https://www.gov.uk/skilled-worker-visa" target="_blank" rel="noopener noreferrer">Skilled Worker visa</a>
 <a href="https://www.gov.uk/uk-family-visa" target="_blank" rel="noopener noreferrer">Family visas</a>
 <a href="https://www.gov.uk/indefinite-leave-to-remain" target="_blank" rel="noopener noreferrer">ILR &amp; settlement</a>
 <a href="https://www.gov.uk/guidance/online-immigration-status-evisa" target="_blank" rel="noopener noreferrer">eVisas &amp; UKVI accounts</a>
 </div></details>
 <a href="../categories/business.html">BUSINESS</a>
 <a href="../categories/rule-changes.html">RULE CHANGES</a>
 <a href="../weather.html">WEATHER</a>
 <a href="../categories/traffic.html">TRAVEL</a>
 <a href="../categories/entertainment.html">ENTERTAINMENT</a>
 <a href="../submit-news.html">SEND A STORY</a>
 </div></nav>
<nav class="mobile-site-nav" aria-label="Mobile site navigation"><div class="container mobile-site-nav__inner">
 <a class="mobile-site-nav__latest" href="../#latest">ALL STORIES</a>
 <details><summary>BROWSE SECTIONS <span aria-hidden="true">☰</span></summary>
 <div class="mobile-site-nav__links">
 <a href="../">HOME</a>
 <a href="../categories/uk-news.html">UK NEWS</a>
 <span class="mobile-site-nav__label">IMMIGRATION &amp; VISAS</span>
 <a class="mobile-site-nav__sub" href="../categories/immigration.html#immigration-news">Immigration news</a>
 <a class="mobile-site-nav__sub" href="../categories/immigration.html#visa-guides">Visa &amp; settlement guides</a>
 <a class="mobile-site-nav__sub" href="../students.html">Student &amp; Graduate</a>
 <a class="mobile-site-nav__sub" href="https://www.gov.uk/skilled-worker-visa" target="_blank" rel="noopener noreferrer">Skilled Worker</a>
 <a class="mobile-site-nav__sub" href="https://www.gov.uk/uk-family-visa" target="_blank" rel="noopener noreferrer">Family visa</a>
 <a class="mobile-site-nav__sub" href="https://www.gov.uk/indefinite-leave-to-remain" target="_blank" rel="noopener noreferrer">ILR / settlement</a>
 <a class="mobile-site-nav__sub" href="https://www.gov.uk/guidance/online-immigration-status-evisa" target="_blank" rel="noopener noreferrer">eVisa / UKVI</a>
 <span class="mobile-site-nav__label">MORE NEWS</span>
 <a href="../categories/politics.html">POLITICS</a><a href="../categories/trending.html">TRENDING</a>
 <a href="../categories/business.html">BUSINESS</a>
 <a href="../categories/rule-changes.html">RULE CHANGES</a>
 <a href="../weather.html">WEATHER &amp; WARNINGS</a>
 <a href="../categories/traffic.html">TRAVEL</a>
 <a href="../categories/entertainment.html">ENTERTAINMENT</a>
 <a href="../advertise.html">ADVERTISE</a><a href="../submit-news.html">SEND A STORY</a><a href="../contact.html">CONTACT</a>
 </div></details></div></nav>
<nav class="edition-quick-nav" aria-label="Quick access to news sections"><div class="container edition-quick-nav__inner">
<a href="../">FRONT PAGE</a>
<a href="../categories/uk-news.html">UK NEWS</a>
<a href="../categories/immigration.html">IMMIGRATION</a>
<a href="../categories/business.html">BUSINESS</a>
<a href="../categories/rule-changes.html">UK RULES</a>
  <a href="../categories/politics.html">POLITICS</a><a href="../categories/trending.html">TRENDING</a>
<a href="../weather.html">WEATHER</a>
<a href="../categories/traffic.html">TRAVEL</a>
<a href="../categories/entertainment.html">CULTURE</a>
<a href="../#latest">LATEST REPORTS</a>
</div></nav>
<main id="main">{body}</main>
<footer class="footer"><div class="container"><p>UK Live Brief · Independent source-linked news and information. No immigration legal advice. Not affiliated with the UK Government, TfL or publishers.</p><div class="story-footer-links"><a href="../">Homepage</a><a href="../advertise.html">Advertise</a><a href="../submit-news.html">Send news</a><a href="../contact.html">Corrections / contact</a><a href="../privacy.html">Privacy</a></div></div></footer>
</body></html>"""
def editorial_illustration(e):
    """Original symbolic art; never treat it as documentary footage or event evidence."""
    title=text(e.get("title",""),220).lower()
    category=e.get("category","UK News")
    if re.search(r"\b(rail|railway|train|station|transport|traffic|flight|road|bus|airport)\b",title):
        return "traffic"
    if re.search(r"\b(visa|immigration|asylum|migrant|passport|border|settlement)\b",title):
        return "immigration"
    if re.search(r"\b(court|criminal|fraud|convict|jail|prison|sentence|judg|legislation|law|rule)\b",title):
        return "rule-changes"
    if category=="Entertainment":return "entertainment"
    if category=="Business" or re.search(r"\b(economy|funding|enterprise|business|investment)\b",title):
        return "business"
    return {"Immigration":"immigration","Rule Changes":"rule-changes",
            "Traffic":"traffic","UK News":"uk-news"}.get(category,"uk-news")


def illustration_figure(e):
    art=editorial_illustration(e)
    return ('<figure class="article-figure article-figure--ai">'
            '<img src="../assets/editorial/'+art+'.svg" '
            'alt="AI-generated symbolic editorial illustration of the news topic, '
            'not an image of the reported event" loading="lazy">'
            '<figcaption>AI-generated editorial illustration — conceptual artwork only, '
            'not a photograph or evidence of the event.</figcaption></figure>')


# An exact, story-scoped exception to the Commons-only photo policy.
# Direct permission from Wiltshire Police Press Office received 22 December 2026.
CUSTODY_PHOTO_PATH = "assets/editorial/philip-young-wiltshire-police.jpg"
CUSTODY_ARTICLE_PATH = "stories/philip-young-life-sentence-24-year-minimum-december-2026.html"
CUSTODY_PHOTO_SOURCE = "https://www.wiltshire.police.uk/news/wiltshire/news/2026/november-2026/four-men-found-guilty-of-raping-or-sexually-assaulting-joanne-young/"

def approved_custody_photo(e):
    return (e.get("article_path") == CUSTODY_ARTICLE_PATH
            and e.get("image_local") == CUSTODY_PHOTO_PATH
            and e.get("image_url") == "https://www.uklivebrief.co.uk/" + CUSTODY_PHOTO_PATH
            and e.get("image_source") == CUSTODY_PHOTO_SOURCE
            and e.get("image_credit") == "Wiltshire Police"
            and e.get("image_license") == "Used with permission")

FAMILY_AI_PATH = "assets/editorial/uk-spouse-visa-credibility-20261227.jpg"
FAMILY_AI_ARTICLE = "stories/uk-spouse-visa-income-credibility-january-2027.html"
FAMILY_AI_CREDIT = "AI-generated editorial illustration of passports, wedding rings and financial documents, with a fictional couple in London. Not a documentary photograph or evidence of any visa decision. Illustration: UK Live Brief."

def approved_family_ai(e):
    return (e.get("article_path") == FAMILY_AI_ARTICLE
            and e.get("image_local") == FAMILY_AI_PATH
            and e.get("image_url") == BASE + FAMILY_AI_PATH
            and e.get("image_source") == BASE + FAMILY_AI_PATH
            and e.get("image_credit") == "UK Live Brief"
            and e.get("image_license") == "Original AI-generated editorial illustration"
            and e.get("image_ai_generated") is True
            and e.get("image_rights_verified") is True)

def display_photo(e):
    """Replace all photo metadata together, never mix credits with another file."""
    if approved_custody_photo(e) or approved_family_ai(e):
        return e
    photo=reviewed_photo(e) or FALLBACK_PHOTOS.get(e.get("category"),FALLBACK_PHOTOS["UK News"])
    return replace_photo(dict(e),photo)

def photo_src(e,prefix="../"):
    if approved_family_ai(e):
        return prefix+FAMILY_AI_PATH
    if approved_custody_photo(e):
        return prefix+CUSTODY_PHOTO_PATH
    e=display_photo(e)
    if e.get("image_local")==cached_path(e["image_url"]):
        return prefix+e["image_local"]
    return e["image_url"]

def photo_credit_markup(e):
    if approved_family_ai(e):
        return escape(FAMILY_AI_CREDIT)
    e=display_photo(e)
    if approved_custody_photo(e):
        return "Official custody photograph: Wiltshire Police — used with permission."
    artist=escape(e["image_credit"])
    licence=escape(e["image_license"])
    source=escape(e["image_source"],quote=True)
    terms=escape(e["image_license_url"],quote=True)
    name=escape(source_file(e['image_source']).replace('_',' '))
    return ('Illustrative photograph — not a photograph of this incident · '+artist+' · <a href="'+terms+'" rel="noopener noreferrer" target="_blank">'+licence+
            '</a> · <a href="'+source+'" rel="noopener noreferrer" target="_blank">image source and licence</a> · '+name+' · '+escape(e["image_changes"]))

def restricted_publisher(e):
    host=urllib.parse.urlsplit(str(e.get("url") or "")).hostname or ""
    return host in {"film-news.co.uk","www.film-news.co.uk","filmoria.co.uk","www.filmoria.co.uk",
                    "theguardian.com","www.theguardian.com","bbc.co.uk","www.bbc.co.uk","bbc.com","www.bbc.com"} or str(e.get("source") or "").casefold() in {"film-news.co.uk","filmoria"}

# Keep source selection aligned with app.js's front-page allowlist. An original
# interview available through syndication is approved only at its exact URL.
FRONT_SOURCE_HOSTS=frozenset(["gov.uk","www.gov.uk","assets.publishing.service.gov.uk","www.ofcom.org.uk","ofcom.org.uk","legislation.gov.uk","www.legislation.gov.uk","tfl.gov.uk","www.tfl.gov.uk","www.ons.gov.uk","ons.gov.uk","ico.org.uk","www.ico.org.uk","www.parliament.uk","bills.parliament.uk","commonslibrary.parliament.uk","committees.parliament.uk"])
FRONT_EXACT_SOURCES=frozenset(["https://apnews.com/article/avengers-doomsday-box-office-7b9788518b04a9642e8fc959bfa364e9","https://www.sacnilk.com/quicknews/King_2026_Box_Office_Collection_Day_6","https://www.netflix.com/tudum/articles/narnia-release-date","https://weather.metoffice.gov.uk/forecast/uk?playlistVideoId=6264452258001","https://www.nationalrail.co.uk/dolphinjunction/","https://www.psni.police.uk/latest-news/appeal-information-whereabouts-man-derrylondonderry","https://reporting.psni.police.uk/appeals","https://trafficwatchni.com/twni/traffic-news","https://www.psni.police.uk/latest-news/police-confirm-name-man-who-died-carrickfergus-collision","https://news.met.police.uk/news/kidnap-gang-jailed-for-more-than-30-years-516530","https://news.met.police.uk/news/victim-named-in-croydon-fatal-collision-as-detectives-renew-appeal-516536","https://www.psni.police.uk/latest-news/reminder-keep-your-home-protected-christmas","https://news.met.police.uk/news/independent-investigation-launched-following-fatal-collision-516537","https://news.met.police.uk/news/arrest-made-in-greenwich-murder-investigation-516538","https://www.psni.police.uk/latest-news/police-scene-dunmurry-house-fire","https://www.reuters.com/business/media-telecom/clint-eastwood-famed-tough-guy-actor-oscar-winning-director-dies-96-2026-12-23/","https://www.psni.police.uk/latest-news/man-aged-60s-sadly-dies-following-carrickfergus-collision","https://www.psni.police.uk/latest-news/man-charged-following-reports-armed-men-coalisland","https://guildhe.ac.uk/news-and-policy-insights/guildhe-raises-concerns-around-earned-settlement-reforms-joint-sector","https://www.president.gov.ua/en/news/vdalosya-uzgoditi-pripinennya-vognyu-na-tri-periodi-rizdvo-n-107821","https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/12/Statistical-commentary-November-2026-SQ21fr.pdf","https://www.aol.com/articles/reform-ban-visas-migrant-crime-220000000.html","https://www.wiltshire.police.uk/news/wiltshire/news/2026/november-2026/four-men-found-guilty-of-raping-or-sexually-assaulting-joanne-young/"])

def allowed_front_source(url):
    if not isinstance(url,str):return False
    try:
        parsed=urllib.parse.urlsplit(url)
        return parsed.scheme=="https" and (parsed.hostname in FRONT_SOURCE_HOSTS or url in FRONT_EXACT_SOURCES)
    except ValueError:
        return False

def signed_author_html(prefix="../", detail="Chief Editor", name_text="Adarsh Reni John"):
    """The approved real portrait for personally signed editorials/reports only."""
    return ('<div class="chief-editor-byline" style="display:flex;align-items:center;gap:14px;min-width:0;margin:16px 0;text-align:left">'
            '<img src="'+escape(prefix,quote=True)+'assets/editorial/adarsh-reni-john.webp" alt="Adarsh Reni John, Chief Editor" width="88" height="88" '
            'style="display:block;box-sizing:border-box;width:88px;height:88px;max-width:100%;object-fit:cover;object-position:center 30%;border-radius:50%;border:1px solid #d7d0c6;flex:0 0 88px">'
            '<div style="min-width:0;line-height:1.4"><a href="https://adarshrenijohn.co.uk/" style="font-weight:700;color:inherit;text-decoration:none">'+escape(name_text)+'</a>'
            '<span style="display:block;font-size:13px">'+escape(detail)+'</span></div></div>')

def photo_html(e):
    if approved_family_ai(e):
        return ('<figure class="article-figure article-figure--ai"><img src="../'+FAMILY_AI_PATH+'" alt="'+escape(e["image_alt"],quote=True)+'" width="1672" height="941" loading="lazy"><figcaption>'+photo_credit_markup(e)+'</figcaption></figure>')
    if approved_custody_photo(e):
        return ('<figure class="article-figure"><img src="../'+CUSTODY_PHOTO_PATH+'" alt="Official custody photograph of Philip Young supplied by Wiltshire Police" width="515" height="671" style="display:block;max-width:min(100%,515px);height:auto;object-fit:contain;margin-inline:auto" loading="lazy"><figcaption>Official custody photograph: Wiltshire Police — used with permission.</figcaption></figure>')
    e=display_photo(e)
    link=e.get("image_source","");img=e.get("image_url","")
    host=urllib.parse.urlsplit(img).hostname
    origin=urllib.parse.urlsplit(link).hostname
    if host not in ("upload.wikimedia.org","thumb.wikimedia.org") or origin!="commons.wikimedia.org" or not e.get("image_license"):
        return ""
    title=escape(text(e.get("image_alt"),180),quote=True)
    return f'<figure class="article-figure"><img src="{escape(photo_src(e),quote=True)}" alt="{title}" loading="lazy"><figcaption>{photo_credit_markup(e)}.</figcaption></figure>'
def article(e,related=()):
    """Readable, source-backed news narrative — never a templated assignment."""
    if restricted_publisher(e):
        return template("Publication withheld","Publisher permission requires review.","<p>Publication withheld pending copyright permission.</p>",indexable=False)
    title=text(e.get("title"),180)
    category=e.get("category","UK News")
    if category=="Traffic" and "westbury avenue" in title.lower() and "a1080" in title.lower():
        title="Westbury Avenue road closure updates and A1080 works in Haringey"
    desc=snippet(e)
    source=text(e.get("source"),100)
    published=date_label(e.get("published_at"))
    indexable=editorial_ready(e)
    source_url=str(e.get("url",""))
    good_hosts={
        "www.gov.uk","gov.uk","assets.publishing.service.gov.uk",
        "www.legislation.gov.uk","legislation.gov.uk",
        "www.film-news.co.uk","film-news.co.uk",
        "tfl.gov.uk","www.tfl.gov.uk","www.ons.gov.uk","ons.gov.uk",
        "www.theguardian.com","theguardian.com"
    }
    safeurl=(source_url.startswith("https://") and
             urllib.parse.urlsplit(source_url).hostname in (good_hosts|{"www.filmoria.co.uk","filmoria.co.uk"}))
    film_news=(source=="Film-News.co.uk" and urllib.parse.urlsplit(source_url).hostname in ("www.film-news.co.uk","film-news.co.uk"))
    filmoria=(source=="Filmoria" and urllib.parse.urlsplit(source_url).hostname in ("www.filmoria.co.uk","filmoria.co.uk"))
    source_cta=("Read the full article at Film-News.co.uk" if film_news else
                "Read the full story at Filmoria: "+title if filmoria else
                "View the original publication")
    # Neither noreferrer nor noopener blocks a followed editorial attribution link.
    source_a=('<a href="'+escape(source_url,quote=True)+
              '" target="_blank" rel="noopener noreferrer">'+escape(source_cta)+' ↗</a>'
              if safeurl else "")
    share_url=BASE+"stories/"+slug(e)+".html"
    share_title=title+" — UK Live Brief"
    twitter="https://twitter.com/intent/tweet?"+urllib.parse.urlencode({"text":share_title,"url":share_url})
    whatsapp="https://api.whatsapp.com/send?"+urllib.parse.urlencode({"text":share_title+" "+share_url})
    linkedin="https://www.linkedin.com/sharing/share-offsite/?"+urllib.parse.urlencode({"url":share_url})
    email="mailto:?"+urllib.parse.urlencode({"subject":share_title,"body":"Read this sourced update: "+share_url},
                                             quote_via=urllib.parse.quote)
    share_html=(
        '<nav class="article-share" aria-label="Share this UK Live Brief report">'
        '<strong>SHARE THIS REPORT</strong>'
        '<a href="'+escape(whatsapp,quote=True)+'" target="_blank" rel="noopener noreferrer">WhatsApp ↗</a>'
        '<a href="'+escape(linkedin,quote=True)+'" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a>'
        '<a href="'+escape(twitter,quote=True)+'" target="_blank" rel="noopener noreferrer">X ↗</a>'
        '<a href="'+escape(email,quote=True)+'">Email ↗</a>'
        '</nav>')
    is_gov=source_url.startswith("https://www.gov.uk/")
    label="NEWS / SOURCE-VERIFIED" if indexable else (
        "POLITICS / UK LIVE BRIEF SOURCE-ATTRIBUTED SUMMARY" if category=="Politics" else
        "TRANSPORT UPDATE" if category=="Traffic" else
        "OFFICIAL DOCUMENT" if category=="Rule Changes" or is_gov else
        "PUBLISHER BRIEF")
    lead=text(e.get("official_description") or e.get("abstract") or desc,550)
    if category=="Politics" and not indexable:
        lead=("A UK Live Brief political briefing based on a "
              +("government announcement" if is_gov else "report from "+source)
              +" dated "+published+". We distinguish the credited headline "
              "from independently established facts.")
    if category=="Traffic":
        lead=text(e.get("traffic_detail") or lead,500)
    if category=="Entertainment":
        lead=text(e.get("brief") or lead,350)
    if not lead or lead.lower().startswith(("this news item appears","an official uk business announcement")):
        lead=text(title,210)
    sections=[
       '<nav class="story-breadcrumb" aria-label="Breadcrumb"><a href="../">Home</a><span>›</span>'
       '<a href="../categories/'+TOPICS.get(category,"uk-news")+'.html">'+escape(category)+
       '</a><span>›</span>'+('News' if indexable else 'Source update')+'</nav>',
       '<header class="article-header"><div class="article-meta"><span>'+escape(category.upper())+
       '</span><span>SOURCE DATE: '+escape(published.upper())+'</span><span>'+escape(source.upper())+
       '</span></div><p class="story-format">'+label+'</p>'
       '<h1>'+escape(title)+'</h1>'
       '<p class="article-deck">'+escape(lead)+'</p>'
       '<div class="article-byline">UK Live Brief editorial desk · Source: '+escape(source)+
       ' · Source listing <time>'+escape(published)+'</time></div></header>',
       photo_html(e),share_html,
       '<div class="article-layout"><div class="article-body">',
    ]
    if indexable:
        extracts=[text(p,680) for p in (e.get("official_extracts") or [])
                  if _informative_source_paragraph(p,lead)]
        sections.append('<div class="article-narrative">')
        if extracts:
            # GOV.UK is open-licensed. Paragraphs are short attributed factual
            # source details; never fabricate quotations or unsupported consequences.
            sections.append('<p class="article-attribution">'+escape(source)+
                            ' sets out the following details in its published announcement.</p>')
            for para in extracts[:5]:
                sections.append('<p>'+escape(para)+'</p>')
        sections.append('</div>')
        # Only run a supplementary section when the feed genuinely supports it.
        status=text(e.get("rule_status") or e.get("rule_detail"),360)
        if status:
            sections.append('<section class="article-development"><h2>Policy status</h2><p>'+
                            escape(status)+'</p></section>')
        sections.append('<p class="article-edition-note">The date above identifies the original source publication. '
                        'It does not by itself establish when any proposed policy takes effect.</p>'
                        if category=="Immigration" and status else "")
    else:
        sections.append('<div class="article-narrative article-narrative--notice">')
        if is_gov and "/guidance/" in source_url and "notice" in title.lower():
            sections.append('<p>This is an official, regularly updated notices and decisions '
                            'register, not a report that a specific operator has received a new licence. '
                            'The register and its linked notices contain the individual applications and decisions.</p>')
        elif category=="Rule Changes":
            sections.append('<p>This is an official legislation listing. Its publication does '
                            'not in itself establish a commencement date, a new legal obligation or '
                            'an immediate change for everyone.</p>')
        elif category=="Traffic":
            if "westbury avenue" in title.lower():
                sections.append('<p><a href="../categories/traffic.html">Is Westbury Avenue closed? Check the latest London traffic updates and TfL links.</a></p>')
            sections.append('<p>This is a Transport for London service-status snapshot, '
                            'not a permanent news story. Road and service conditions may change '
                            'after the source update.</p>')
        elif category=="Politics":
            # UK Live Brief editorial framing, never a reproduced or invented
            # third-party article. These limited notices remain noindex.
            sections.append('<section class="politics-brief">'
                            '<h2>What has been reported</h2><p>'+
                            escape(source)+' published a political headline on '+
                            escape(published)+'. Its reported subject is: <strong>'+
                            escape(title)+'</strong>.</p>'
                            '<h2>What we can verify</h2><p>UK Live Brief has '
                            'identified the credited publication and source date. '
                            'This briefing does not independently establish the '
                            'underlying allegations, responses, policy outcomes '
                            'or whether any proposed measure is in force.</p>'
                            '<h2>Why attribution matters</h2><p>Government '
                            'announcements reflect the issuing body’s position. '
                            'Independent news publishers report their own findings. '
                            'Neither should be mistaken for a separately verified '
                            'conclusion by UK Live Brief. The cited source is '
                            'available below for readers to check.</p></section>')
        elif category=="Entertainment":
            sections.append('<p>This short entertainment update uses information permitted by '
                            'the credited publisher. The complete report remains on its website.</p>')
        elif is_gov:
            sections.append('<p>This GOV.UK page is a government source update or reference, '
                            'not a separately verified news announcement. Read the official '
                            'document for the detailed policy, conditions or individual decisions.</p>')
        sections.append('</div>')
    sections.append(
        '<section class="article-source-citation"><span class="article-eyebrow">SOURCE &amp; DOCUMENTS</span>'
        '<h2>Original reporting and official records</h2>'
        '<p>Source: <strong>'+escape(source)+'</strong>. Publication date shown by that source: '+
        escape(published)+'.</p>'+source_a+'</section>')
    sections.append(
        '</div><aside class="article-sidebar"><div class="article-source-box">'
        '<small>CHECK THE PRIMARY SOURCE</small><h3>'+("Original announcement" if indexable else "Official source")+
        '</h3><p>'+escape(source)+' · '+escape(published)+'</p>'+source_a)
    if is_gov:
        sections.append(
            '<p class="article-license">Contains source material from GOV.UK under the '
            '<a href="'+OGL+'" target="_blank" rel="noopener noreferrer">'
            'Open Government Licence v3.0</a>, except where stated.</p>')
    elif category=="Rule Changes":
        sections.append('<p class="article-license">Crown copyright and database right material '
                        're-used under the <a href="'+OGL+'" target="_blank" rel="noopener noreferrer">'
                        'Open Government Licence v3.0</a>, where applicable. Check source notices for exceptions.</p>')
    elif category=="UK News" and source=="Office for National Statistics":
        sections.append('<p class="article-license">Contains public sector information licensed under the '
                        '<a href="'+OGL+'" target="_blank" rel="noopener noreferrer">Open Government Licence v3.0</a>, '
                        'except where otherwise stated.</p>')
    elif category=="Traffic":
        sections.append('<p class="article-license"><a href="https://tfl.gov.uk/info-for/open-data-users" '
                        'target="_blank" rel="noopener noreferrer">Powered by TfL Open Data</a>. '
                        'Data may change; always check TfL before travelling. No affiliation with TfL.</p>')
    elif category=="Entertainment":
        sections.append('<p class="article-license">Entertainment text remains copyrighted by its publisher. '
                        'Film-News headlines and first sentences are credited and linked to their source; '
                        'Filmoria requires an approved feed key and followed source links. '
                        'No third-party news photographs are reproduced.</p>')
    sections.append('<a href="../contact.html" class="article-correct">Send a correction ↗</a>'
                    '</div></aside></div>')
    body='<div class="article-shell container">'+''.join(sections)+related_reading(e,related)+'</div>'
    e=display_photo(e)
    cover=(str(e.get("image_url")) if
           urllib.parse.urlsplit(str(e.get("image_url",""))).hostname in ("upload.wikimedia.org","thumb.wikimedia.org") and
           urllib.parse.urlsplit(str(e.get("image_source",""))).hostname=="commons.wikimedia.org" and
           e.get("image_license") else None)
    structured=None
    if indexable:
        structured={
            "@context":"https://schema.org","@type":"Article",
            "headline":title,"description":text(lead,155),
            "mainEntityOfPage":share_url,"url":share_url,
            "isBasedOn":source_url if safeurl else BASE+"categories/"+TOPICS.get(category,"uk-news")+".html",
            "author":{"@type":"Organization","name":"UK Live Brief","url":BASE},
            "publisher":{"@type":"Organization","name":"UK Live Brief","url":BASE},
            "articleSection":category,"inLanguage":"en-GB","isAccessibleForFree":True
        }
        if cover:structured["image"]=[cover]
    return template(title,lead,body,canonical=share_url,social_image=cover,
                    article_schema=structured,indexable=indexable)


def thumbnail_html(e,href):
    if approved_custody_photo(e):
        return ('<a class="category-thumb category-thumb--UK-News" href="'+escape(href,quote=True)+'" aria-label="Read '+escape(text(e.get("title"),100),quote=True)+'"><img loading="lazy" src="'+escape(photo_src(e),quote=True)+'" alt="Official custody photograph of Philip Young"></a>')
    e=display_photo(e)
    category=text(e.get("category","UK News"),55)
    classname=re.sub(r"[^a-zA-Z0-9]+","-",category).strip("-")
    img=str(e.get("image_url",""));origin=str(e.get("image_source",""))
    if urllib.parse.urlsplit(img).hostname in ("upload.wikimedia.org","thumb.wikimedia.org") and urllib.parse.urlsplit(origin).hostname=="commons.wikimedia.org" and e.get("image_license"):
        visual='<img loading="lazy" src="'+escape(photo_src(e),quote=True)+'" alt="Real illustrative photograph accompanying this story">'
    else:
        visual=('<img loading="lazy" src="../assets/editorial/'+
                editorial_illustration(e)+'.svg" '
                'alt="AI-generated illustration of the news topic, not the event">')
    return ('<a class="category-thumb category-thumb--'+classname+'" href="'+escape(href,quote=True)+
            '" aria-label="Read '+escape(text(e.get("title"),100),quote=True)+'">'+visual+'</a>')

def category_image_credit(e):
    return '<p class="category-image-credit">'+photo_credit_markup(e)+'</p>'

IMMIGRATION_GUIDES = """<section class="immigration-hub container" id="visa-guides" aria-labelledby="visa-guides-heading">
  <div class="immigration-hub__header"><div><span class="section-kicker">IMMIGRATION / GUIDES</span><h2 id="visa-guides-heading">Visa &amp; settlement guides</h2></div><p>Choose your route. Each guide links to official UK government information; check eligibility and effective dates before acting.</p></div>
  <div class="immigration-hub__grid">
    <a href="../students.html"><span>01 / STUDY &amp; GRADUATE</span><h3>Student &amp; Graduate visas</h3><p>Student rules and the Graduate Route (PSW).</p></a>
    <a href="https://www.gov.uk/skilled-worker-visa" target="_blank" rel="noopener noreferrer"><span>02 / WORK</span><h3>Skilled Worker visa</h3><p>Sponsorship, jobs and pay requirements.</p></a>
    <a href="https://www.gov.uk/uk-family-visa" target="_blank" rel="noopener noreferrer"><span>03 / FAMILY</span><h3>Family visas</h3><p>Partners, children and qualifying relatives.</p></a>
    <a href="https://www.gov.uk/indefinite-leave-to-remain" target="_blank" rel="noopener noreferrer"><span>04 / SETTLEMENT</span><h3>ILR &amp; settlement</h3><p>Routes and residence requirements.</p></a>
    <a href="https://www.gov.uk/guidance/online-immigration-status-evisa" target="_blank" rel="noopener noreferrer"><span>05 / DIGITAL STATUS</span><h3>eVisas &amp; UKVI accounts</h3><p>View and prove immigration status.</p></a>
    <a href="https://www.gov.uk/government/collections/immigration-rules-statement-of-changes" target="_blank" rel="noopener noreferrer"><span>06 / CHANGING RULES</span><h3>Immigration rule changes</h3><p>Statements of Changes and commencement dates.</p></a>
  </div></section>"""

BUSINESS_DESK = """<div class="container category-results">
  <article class="category-row" id="founders"><span>Founder spotlight</span><div><small>FOUNDERS &amp; ACHIEVEMENTS</small>
    <h2>Nick Broadbent and Tailfin: a Bristol venture earns two King’s Awards</h2>
    <p>Engineer and product designer Nick Broadbent founded Bristol cycling-equipment company Tailfin. In May 2026, the Department for Business and Trade named it as the company recognised with two King’s Awards for Enterprise that year: Innovation and International Trade.</p>
    <h3>A lesson for a first launch</h3>
    <p>Start with a problem you can watch customers struggle with. Test a small version with the people who face it, then ask what they would actually pay for. That’s our takeaway, not a quote from Broadbent or a promise of similar results.</p>
    <p><a href="https://www.gov.uk/government/news/british-businesses-celebrated-as-the-kings-awards-for-enterprise-mark-their-60th-anniversary">DBT announcement</a> · <a href="https://www.thegazette.co.uk/sites/public/document/kings-award-enterprise-2026-official-press-book-v2.pdf">Official award citations</a> · <a href="https://www.mvcgroup.com/en/mvc-group-acquires-tailfin-entering-the-premium-bikepacking-sector">MVC Group on the founder and company</a></p>
  </div></article>
  <article class="category-row" id="opportunities"><span>New ventures</span><div><small>FUNDING &amp; SUPPORT</small>
    <h2>Find support for your next step</h2>
    <p>Use the official directories to look for grants, loans and local business support. An award recognises a particular achievement; a directory listing is not a recommendation or regulatory approval. Check deadlines, eligibility and costs with the provider.</p>
    <p><a href="https://www.gov.uk/business-finance-support">Find business finance and support</a> · <a href="https://www.gov.uk/kings-awards-for-enterprise">King’s Awards official guidance</a></p>
  </div></article>
  <article class="category-row" id="share-an-idea"><span>Reader ideas</span><div><small>SHARE A VENTURE OR LESSON</small>
    <h2>Pitch a business idea or founder story</h2>
    <p>Tell us the problem, who it affects, what you've tried and what another founder could learn. For an award, launch or other milestone, include a link we can check. We review pitches before deciding what to feature; nothing is automatically published on UK Live Brief.</p>
    <p>Send submissions privately by email, including permission-cleared information and links we can verify. We decide what qualifies as independent editorial coverage; a pitch does not guarantee publication.</p>
    <p><a class="category-read" href="../submit-news.html">READ OUR STORY SUBMISSION GUIDELINES ↗</a></p>
  </div></article>
</div>"""

def westbury_guide(rows):
    reports=[e for e in rows if e.get("source")=="Transport for London"
             and "westbury avenue" in e.get("title","").lower() and e.get("traffic_detail")]
    details="".join('<p><strong>TfL snapshot, '+escape(str(e.get("published_at","")).replace("T"," ").replace("Z"," UTC"))+
                    '</strong><br>'+escape(text(e["traffic_detail"],500))+'</p>' for e in reports)
    if not details:
        details="<p>Our latest feed has no matching notice. That alone cannot confirm the road is open.</p>"
    return ('<section class="container category-results"><h2>Is Westbury Avenue closed?</h2>'+
            details+'<p>For Westbury Avenue road closure updates in Haringey, search for the A1080 on '
            '<a href="https://tfl.gov.uk/traffic/status/">TfL’s traffic map</a>. Check the direction and the junctions listed before choosing a route. '
            'If you are travelling by bus, check your route number on the <a href="https://tfl.gov.uk/bus/status/">TfL bus status page</a> for skipped stops.</p>'
            '<p><a href="../weather.html">Check UK weather warnings before travelling</a></p></section>')

def category_page(category,rows):
    """Separate actual reporting from notices and third-party source listings."""
    rows=[e for e in rows if not restricted_publisher(e)]
    title=TITLES[category]
    news=[e for e in rows if editorial_ready(e)]
    sources=[e for e in rows if not editorial_ready(e)]
    def news_card(e):
        href="../stories/"+slug(e)+".html"
        return (
            '<article class="category-row category-row--news"><span>'+escape(date_label(e.get("published_at")))+
            '</span>'+thumbnail_html(e,href)+
            '<div class="category-row__copy"><small>'+escape(text(e.get("source"),70))+
            '</small><h3><a href="'+escape(href,quote=True)+'">'+
            escape(text(e.get("title"),210))+'</a></h3><p>'+escape(snippet(e))+
            '</p>'+category_image_credit(e)+'<a class="category-read" href="'+escape(href,quote=True)+
            '">READ THE FULL SOURCED REPORT ↗</a></div></article>')
    cards=[news_card(e) for e in news]
    first="".join(cards[:12])
    older=('<details class="archive-more"><summary>SHOW '+str(len(cards)-12)+
           ' MORE REPORTS ↓</summary><div class="archive-more__items">'+
           ''.join(cards[12:])+'</div></details>') if len(cards)>12 else ""
    news_markup=(first+older) if cards else (
        '<p class="category-empty">No new independently written article has yet met our '
        'source-detail standard in this section. You can still browse the verified '
        'original-source updates below.</p>')
    heading=CATEGORY_HEADINGS[category]
    intro=CATEGORY_INTROS[category]
    guides=IMMIGRATION_GUIDES if category=="Immigration" else ""
    if category=="Traffic":
        guides=westbury_guide(rows)
    news_id=' id="immigration-news"' if category=="Immigration" else ""
    body=(f'<div class="category-header"><div class="container"><span>UK LIVE BRIEF / {escape(category.upper())}</span>'
          f'<h1>{escape(title)}<b>.</b></h1><p>{escape(intro)}</p></div></div>'+
          guides+
          f'<section class="container category-results"{news_id}><h2 class="category-news-heading">{escape(heading)}</h2>'
          f'<p class="category-count">{len(news)} SOURCE-VERIFIED IN-DEPTH REPORTS</p>{news_markup}</section>')
    if category=="Traffic":
        body+=('<p class="container category-source-credit">Traffic and public transport information: '
               '<a href="https://tfl.gov.uk/info-for/open-data-users" target="_blank" rel="noopener noreferrer">'
               'Powered by TfL Open Data</a>. Live status may change; check TfL directly.</p>')
    if sources:
        heading=("Publisher headlines & official announcements" if category=="Politics" else
                 "Publisher headlines & original reports" if category=="Entertainment" else
                 "Current service snapshots" if category=="Traffic" else
                 "Official publications, notices & source updates")
        docs=[]
        for e in sources:
            link=str(e.get("url",""))
            if not link.startswith("https://"):continue
            publisher=str(e.get("source",""))
            cta=("Read the full article at Film-News.co.uk" if publisher=="Film-News.co.uk" else
                 "Read the full story at Filmoria" if publisher=="Filmoria" else
                 "ORIGINAL SOURCE")
            # The reader reaches our own Politics briefing first, then has
            # an optional reference link to the attributed original inside it.
            on_site=category=="Politics"
            destination="../stories/"+slug(e)+".html" if on_site else link
            attrs="" if on_site else ' target="_blank" rel="noopener noreferrer"'
            if on_site: cta="READ UK LIVE BRIEF BRIEFING"
            docs.append(
                '<article class="source-index__item source-index__item--photo">'+
                thumbnail_html(e,destination)+
                '<div class="source-index__story"><small>'+
                escape(text(e.get("source"),70))+' · '+escape(date_label(e.get("published_at")))+
                '</small><h3><a href="'+escape(destination,quote=True)+attrs+'">'+
                escape(text(e.get("title"),200))+
                '</a></h3><p>'+escape(text(e.get('traffic_detail') or e.get('brief') or e.get('abstract') or '',260))+'</p>'+category_image_credit(e)+
                '</div><a class="source-index__open" href="'+escape(destination,quote=True)+attrs+'">'+escape(cta)+' ↗</a></article>')
        body+=(
           '<section class="container source-index" aria-label="'+escape(heading,quote=True)+'">'
           '<span class="section-kicker">SOURCE DESK / REFERENCE</span><h2>'+escape(heading)+'</h2>'
           '<p>For external notices, we link to the original rather than reproduce it here.</p>'+
           "".join(docs[:12])+
           ('<details class="archive-more"><summary>SHOW '+str(len(docs)-12)+
            ' MORE SOURCE UPDATES ↓</summary><div class="archive-more__items">'+
            ''.join(docs[12:])+'</div></details>' if len(docs)>12 else "")+
           '</section>')
    if category=="Business":
        body+=BUSINESS_DESK
    return template(title,CATEGORY_DESCRIPTIONS[category],body,css="../assets/",
                    canonical=BASE+"categories/"+TOPICS[category]+".html")
def topic_page(entries):
    """One reader-useful guide to the latest actually sourced news topics.

    Search exports supply topic *ideas*, not events, articles or rights.
    Never invent content or publish 250 thin keyword-targeted pages.
    """
    sections=[
      ("headlines","UK news today and national headlines",
       "Read the most recent UK government announcements and statistical releases. These are dated source-linked briefs, not a promise of comprehensive live coverage.",
       ("UK News",),None),
      ("benefits","Universal Credit, benefits and pensions",
       "Official UK Department for Work and Pensions updates on support, employment and pensions. Check the original guidance for your own eligibility.",
       ("UK News",),"Department for Work and Pensions"),
      ("statistics","UK statistics, economy and employment",
       "Recently published Office for National Statistics releases. A publication announcement does not itself state whether a figure has risen or fallen.",
       ("UK News",),"Office for National Statistics"),
      ("foreign-affairs","Ukraine, Iran and UK foreign affairs",
       "Official statements from the UK's Foreign, Commonwealth & Development Office. They show the UK government's position, not independent or complete world reporting.",
       ("UK News",),"Foreign, Commonwealth & Development Office"),
      ("uk-transport","Airport, rail and transport policy",
       "Official transport announcements, not live flight arrivals, train departures or airport disruption forecasts.",
       ("UK News",),"Department for Transport"),
      ("immigration","UK immigration, visas and rule changes",
       "Find new Home Office information on student visas, skilled work, settlement and changes that may affect applicants.",
       ("Immigration","Rule Changes"),None),
      ("business","UK business and founder news",
       "Official business announcements, innovation news and verified founder stories. Check deadlines and eligibility on the original source.",
       ("Business",),None),
      ("london-traffic","London traffic and transport disruption",
       "Transport for London updates and road incident reports. Conditions can change rapidly: recheck before travelling.",
       ("Traffic",),None),
      ("entertainment","UK entertainment and film news",
       "Selected dated headlines from credited film publishers; open their original reports for the full story.",
       ("Entertainment",),None),
    ]
    heading='<div class="category-header"><div class="container"><span>UK LIVE BRIEF / TOPICS</span><h1>UK news topics &amp; updates<b>.</b></h1><p>Browse real, dated UK news briefs by subject. This guide uses the stories we have actually verified from approved publishers; it does not reuse competitor news articles or claim live scores, lottery results or weather forecasts.</p></div></div>'
    live=[]
    for key,title,explanation,categories,source in sections:
        found=[e for e in entries if e.get("category") in categories
               and e.get("article_path")
               and (source is None or source in str(e.get("source","")))]
        # Prefer the latest date and do not show duplicated feed URLs within a topic.
        seen=set();unique=[]
        for e in sorted(found,key=lambda x:x.get("published_at",""),reverse=True):
            link=e.get("url","")
            identifier=(link,e.get("title","")) if e.get("category")=="Traffic" else link
            if identifier in seen:continue
            seen.add(identifier);unique.append(e)
            if len(unique)>=5:break
        if unique:live.append((key,title,explanation,unique))
    nav=('<nav class="news-topic-jump" aria-label="Available UK news subjects"><strong>JUMP TO:</strong> '
         + ' · '.join('<a href="#'+key+'">'+escape(title)+'</a>' for key,title,_,_ in live)
         +'</nav>') if live else ''
    sections_html=[]
    for key,title,explanation,items in live:
        cards=[]
        for e in items:
            url='../stories/'+slug(e)+'.html'
            date=date_label(e.get("published_at"))
            source=text(e.get("source"),76)
            headline=text(e.get("title"),210)
            brief=snippet(e)
            cards.append('<article class="category-row category-row--news">'
                +'<span>'+escape(date)+'</span><div class="category-row__copy">'
                +'<small>'+escape(source)+'</small>'
                +'<h3><a href="'+escape(url,quote=True)+'">'+escape(headline)+'</a></h3>'
                +'<p>'+escape(brief[:210])+'</p>'
                +'<a class="category-read" href="'+escape(url,quote=True)+'">READ THE SOURCE-LINKED BRIEF ↗</a>'
                +'</div></article>')
        sections_html.append('<section class="news-topic-section" id="'+key+'">'
            +'<h2>'+escape(title)+'</h2><p>'+escape(explanation)+'</p>'
            +''.join(cards)+'</section>')
    category_links='<p class="news-topic-always">Explore every news desk: '+(' · '.join(
        '<a href="../categories/'+escape(slugname,quote=True)+'.html">'+escape(TITLES[category])+'</a>'
        for category,slugname in TOPICS.items()))+'.</p>'
    if not live:
        sections_html.append('<p>No recent verified articles are available from our connected sources at this moment. Browse the permanent news sections or return later; we will not invent events to fill empty topics.</p>')
    outro=('<section class="news-topic-about"><h2>What this directory covers</h2>'
      '<p>These subjects were chosen because readers search for UK headlines, benefits, world events, travel, businesses and entertainment. Inclusion depends on a genuine dated item from a permitted source. '
      'Publication time is not always the time an event happened or a new rule began.</p>'
      '<p>We do not currently offer live Premier League scores, lottery draws, weather forecasts or airline flight status. '
      'Searching for a competitor newspaper or service does not mean its content is available here.</p>'
      '<p>Read more about <a href="../about.html">our editorial approach</a>.</p></section>')
    body=(heading+'<div class="container category-results news-topic-directory">'
          +nav+category_links+''.join(sections_html)+outro+'</div>')
    return template("UK news topics and latest updates",
        "Explore latest UK news by topic: benefits, immigration, business, official statistics, foreign affairs, transport and entertainment. Verified source links.",
        body,css="../assets/",canonical=BASE+"categories/topics.html")


def prerender_front_page(entries):
    """Write a truthful, crawlable first edition directly into static HTML.

    The client-side feed will refresh these blocks, but new visitors, slow
    connections, screen readers and search crawlers see real article links
    before JavaScript runs. This never invents news or uses external HTML.
    """
    home=ROOT/"site"/"index.html"
    if not home.exists() or not entries:
        return
    html=home.read_text(encoding="utf-8")
    ordered=sorted(
        (e for e in entries if e.get("category") in TOPICS and e.get("published_at") and editorial_ready(e)),
        key=lambda e: str(e.get("published_at")),reverse=True)
    if not ordered:
        return
    def href(e):
        return "stories/"+slug(e)+".html"
    def title_html(e,limit=170):
        return escape(text(e.get("title"),limit))
    def short(e,limit=190):
        description=text(e.get("abstract") or snippet(e),limit)
        return escape(description)
    def dateline(e):
        return escape(date_label(e.get("published_at")))
    lead=next((e for e in ordered if e.get("category") not in ("Traffic","Rule Changes") and
               not re.match(r"^(Guidance:|Form:|Collection:)",text(e.get("title")),re.I)),ordered[0])
    def swap(pattern,replacement):
        nonlocal html
        html,count=re.subn(pattern,lambda _:replacement,html,count=1,flags=re.S)
        if count != 1:
            raise RuntimeError("Missing expected homepage prerender marker: "+pattern[:85])
    swap(r'(<h2 id="lead-title">).*?(</h2>)',
         '<h2 id="lead-title"><a href="'+escape(href(lead),quote=True)+'">'+
         title_html(lead,180)+'</a></h2>')
    swap(r'(<p id="lead-summary">).*?(</p>)',
         '<p id="lead-summary">'+short(lead,270)+'</p>')
    swap(r'(<span class="lead-story__date" id="lead-date">).*?(</span>)',
         '<span class="lead-story__date" id="lead-date">SOURCE PUBLISHED '+dateline(lead).upper()+'</span>')
    swap(r'(<span class="lead-story__tag" id="lead-kind">).*?(</span>)',
         '<span class="lead-story__tag" id="lead-kind">'+escape(text(lead.get("category"),50).upper())+'</span>')
    swap(r'(<a id="lead-link" href=")[^"]+(")',
         '<a id="lead-link" href="'+escape(href(lead),quote=True)+'"')
    lead=display_photo(lead)
    primary_source=urllib.parse.urlsplit(str(lead.get("image_source","")))
    picture=urllib.parse.urlsplit(str(lead.get("image_url","")))
    if (picture.hostname in ("upload.wikimedia.org","thumb.wikimedia.org") and primary_source.hostname=="commons.wikimedia.org"
            and lead.get("image_license")):
        image=('<img src="'+escape(photo_src(lead,prefix=""),quote=True)+'" alt="'+
               escape(text(lead.get("image_alt") or "Illustrative photograph accompanying this report",145),quote=True)+
               '" decoding="async" fetchpriority="high">')
        swap(r'(<div class="lead-story__art" id="lead-story-art" aria-hidden="true">).*?(</div>)',
             '<div class="lead-story__art" id="lead-story-art" aria-hidden="true">'+image+'</div>')
        html=html.replace('<article class="lead-story" id="lead-story">',
                          '<article class="lead-story lead-story--photo" id="lead-story">',1)
        credit=photo_credit_markup(lead)
        html=html.replace('<div id="lead-photo-credit" class="lead-photo-credit"></div>',
                          '<div id="lead-photo-credit" class="lead-photo-credit">'+credit+'</div>',1)
    else:
        # A visible, labelled illustration is available even before JavaScript runs.
        img='<img src="assets/editorial/'+editorial_illustration(lead)+'.svg" '+\
            'alt="AI-generated symbolic illustration, not event photography" '+\
            'decoding="async" fetchpriority="high">'
        swap(r'(<div class="lead-story__art" id="lead-story-art" aria-hidden="true">).*?(</div>)',
             '<div class="lead-story__art" id="lead-story-art" aria-hidden="true">'+img+'</div>')
        html=html.replace('<article class="lead-story" id="lead-story">',
                          '<article class="lead-story lead-story--photo" id="lead-story">',1)
        html=html.replace('<div id="lead-photo-credit" class="lead-photo-credit"></div>',
                          '<div id="lead-photo-credit" class="lead-photo-credit">'
                          'AI-generated editorial illustration · Not a real event photograph</div>',1)
    rest=[e for e in ordered if e.get("url") != lead.get("url") and e.get("category")!="Traffic"]
    top=[]
    for item in rest[:4]:
        top.append('<article class="top-headline">'
                   '<span class="top-headline__thumb" aria-hidden="true"></span>'
                   '<div><span class="top-headline__meta">'+escape(text(item.get("category"),55).upper())+
                   ' / '+dateline(item)+'</span><h3><a href="'+escape(href(item),quote=True)+'">'+
                   title_html(item,155)+'</a></h3></div></article>')
    swap(r'<div id="top-headlines" class="top-headlines" aria-live="polite"><div class="headline-placeholder">.*?</div></div>',
         '<div id="top-headlines" class="top-headlines" aria-live="polite">'+''.join(top)+'</div>')
    desks=[
        ("01 / UK NEWS","National headlines","categories/uk-news.html",("UK News",)),
        ("02 / POLICY","Immigration &amp; rules","categories/immigration.html",("Immigration","Rule Changes")),
        ("03 / BUSINESS","Enterprise &amp; economy","categories/business.html",("Business",)),
        ("04 / MORE NEWS","More verified reports","categories/topics.html",("UK News","Immigration","Business")),
    ]
    picked=set()
    desk_html=[]
    for label,heading,link,categories in desks:
        candidates=[e for e in ordered if e.get("category") in categories and
                    e.get("url") not in picked][:2]
        cards=[]
        for item in candidates:
            picked.add(item.get("url"))
            cards.append('<article class="newspaper-desks__item"><span class="newspaper-desks__meta">'+
                         dateline(item)+' · '+escape(text(item.get("source"),60))+'</span>'
                         '<h4><a href="'+escape(href(item),quote=True)+'">'+title_html(item,150)+
                         '</a></h4></article>')
        desk_html.append('<section class="newspaper-desks__column">'
                         '<span class="newspaper-desks__label">'+label+'</span>'
                         '<h3><a href="'+link+'">'+heading+'</a></h3>'+
                         ''.join(cards)+
                         '<a class="newspaper-desks__more" href="'+link+'">MORE FROM THIS DESK ↗</a></section>')
    swap(r'(<div class="newspaper-desks__grid" id="desk-highlights" aria-live="polite">).*?(</div>)',
         '<div class="newspaper-desks__grid" id="desk-highlights" aria-live="polite">'+
         ''.join(desk_html)+'</div>')
    cards=[]
    for item in ordered[:12]:
        cards.append('<article class="story-card story-card--static"><div class="story-card__meta">'
                     '<span class="story-card__category">'+escape(text(item.get("category"),40).upper())+
                     '</span><span class="story-card__date">'+dateline(item)+'</span></div>'
                     '<h3><a href="'+escape(href(item),quote=True)+'">'+title_html(item,165)+
                     '</a></h3><p>'+short(item,200)+'</p>'
                     '<div class="story-card__foot"><span>'+escape(text(item.get("source"),75))+
                     '</span><span><a href="'+escape(href(item),quote=True)+
                     '">READ REPORT ↗</a></span></div></article>')
    swap(r'<div class="news-grid" id="news-grid" aria-live="polite"></div>',
         '<div class="news-grid" id="news-grid" aria-live="polite">'+''.join(cards)+'</div>')
    # CSS/JavaScript are unchanged: JS will hydrate using the newest feed.
    home.write_text(html,encoding="utf-8")
    print("Static front page populated from",len(ordered),"verified story records")


def related_reading(current,entries):
    """Useful category-specific links for on-site discovery without traffic claims."""
    if not entries:
        return ""
    published=[e for e in entries if editorial_ready(e)]
    same=[e for e in published if e is not current and e.get("category")==current.get("category")]
    others=[e for e in published if e is not current and e.get("category")!=current.get("category")]
    chosen=[]
    seen={current.get("url")}
    for item in same[:4]+others[:3]:
        if item.get("url") in seen:
            continue
        seen.add(item.get("url"))
        chosen.append(item)
        if len(chosen)==5:
            break
    if not chosen:
        return ""
    items=''.join('<li><span>'+escape(text(e.get("category"),35)).upper()+
                  ' · '+escape(date_label(e.get("published_at")))+'</span>'
                  '<a href="../stories/'+slug(e)+'.html">'+escape(text(e.get("title"),155))+
                  '</a></li>' for e in chosen)
    return '<section class="article-related" aria-labelledby="article-related-heading"><span class="article-related__kicker">CONTINUE READING</span><h2 id="article-related-heading">More from UK Live Brief</h2><ul>'+items+'</ul><a class="article-related__all" href="../categories/'+TOPICS.get(current.get("category"),"uk-news")+'.html">BROWSE THIS NEWS SECTION ↗</a></section>'

def sitemap(entries):
    urls=[BASE,BASE+"students.html",BASE+"contact.html",BASE+"submit-news.html",BASE+"privacy.html",BASE+"advertise.html",BASE+"weather.html",BASE+"media-kit.html",BASE+"advertiser-next-steps.html",BASE+"subscribe.html",BASE+"about.html"]
    urls += [BASE+"categories/"+v+".html" for v in TOPICS.values()]
    urls.append(BASE+"categories/topics.html")
    urls.append(BASE+"categories/trending.html")
    urls += [BASE+"stories/"+slug(e)+".html" for e in entries if editorial_ready(e)]
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+escape(u)+'</loc></url>\n' for u in urls)+'</urlset>\n'
def main():
    data=json.loads(FEED.read_text())
    entries=[e for e in data.get("items",[]) if e.get("category") in TOPICS and e.get("url") and e.get("title") and not restricted_publisher(e)]
    # Give featured rule changes their own on-site short brief before the original document.
    for rule in data.get("today_rule_changes",[]):
        if not isinstance(rule,dict) or not rule.get("title") or not rule.get("url") or restricted_publisher(rule):continue
        category=rule.get("category") if rule.get("category") in TOPICS else "Rule Changes"
        matching=next((e for e in entries if e.get("url")==rule["url"] and e.get("title")==rule["title"]),None)
        if matching is None:
            day=data.get("today_rule_date") or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
            host=urllib.parse.urlsplit(rule["url"]).hostname or ""
            source="GOV.UK" if host.endswith("gov.uk") else "Official publication"
            matching=dict(title=rule["title"],url=rule["url"],source=source,category=category,
                          published_at=day+"T12:00:00Z",kind="Featured rule briefing")
            entries.append(matching)
        matching["rule_status"]=rule.get("status","")
        matching["rule_detail"]=rule.get("detail","")
        rule["article_path"]="stories/"+slug(matching)+".html"
    data["items"]=entries
    if not entries:
        FEED.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print("No verified stories; rendering safe permanent news sections and topics")
        CATS.mkdir(exist_ok=True,parents=True)
        for category,path in TOPICS.items():
            (CATS/(path+".html")).write_text(category_page(category,[]),encoding="utf-8")
        (CATS/"topics.html").write_text(topic_page([]),encoding="utf-8")
        (ROOT/"site"/"sitemap.xml").write_text(sitemap([]),encoding="utf-8")
        return
    load_evidence(entries)
    for e in entries:
        replace_photo(e,reviewed_photo(e) or FALLBACK_PHOTOS.get(e.get("category"),FALLBACK_PHOTOS["UK News"]))
        e["article_path"]="stories/"+slug(e)+".html"
        e["editorial_ready"]=editorial_ready(e)
        e["abstract"]=snippet(e)
    OUT.mkdir(exist_ok=True,parents=True);CATS.mkdir(exist_ok=True,parents=True)
    expected=set()
    for e in entries:
        name=slug(e)+".html";expected.add(name)
        (OUT/name).write_text(article(e,entries),encoding="utf-8")
    for old in OUT.glob("*.html"):
        if old.name not in expected:old.unlink()
    for category,path in TOPICS.items():
        subset=[e for e in entries if e.get("category")==category]
        (CATS/(path+".html")).write_text(category_page(category,subset),encoding="utf-8")
    (CATS/"topics.html").write_text(topic_page(entries),encoding="utf-8")
    (ROOT/"site"/"sitemap.xml").write_text(sitemap(entries),encoding="utf-8")
    prerender_front_page(entries)
    FEED.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Created",len(entries),"source-linked pages;",
          sum(1 for e in entries if e["editorial_ready"]),"evidence-backed indexable news articles;",
          len(TOPICS),"category pages and quality-filtered sitemap")
if __name__=="__main__":main()


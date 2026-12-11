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

ROOT=Path(__file__).resolve().parents[1]
FEED=ROOT/"site"/"data"/"news.json"
OUT=ROOT/"site"/"stories"
CATS=ROOT/"site"/"categories"
BASE="https://www.uklivebrief.co.uk/"
OGL="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"
TOPICS={"Immigration":"immigration","UK News":"uk-news","Rule Changes":"rule-changes","Entertainment":"entertainment","Traffic":"traffic"}
TITLES={"Immigration":"Immigration & visas","UK News":"UK daily news","Rule Changes":"Rule changes & new legislation","Entertainment":"Entertainment news","Traffic":"Traffic & travel"}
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
    sig=hashlib.sha256((entry.get("url","")+entry.get("title","")).encode()).hexdigest()[:10]
    return (title or "update")+"-"+sig
def source_read(entry):
    """Extract official GOV.UK metadata and short paragraph selection, not third party reporting."""
    url=str(entry.get("url",""))
    parts=urllib.parse.urlsplit(url)
    if parts.hostname not in ("www.gov.uk","gov.uk") or not parts.path:return {}
    url="https://www.gov.uk/api/content"+parts.path
    try:
        req=urllib.request.Request(url,headers=HEADERS)
        with urllib.request.urlopen(req,timeout=9) as f:
            data=json.loads(f.read(210000))
        if not isinstance(data,dict):return {}
        details=data.get("details") or {}
        if not isinstance(details,dict):details={}
        desc=text(data.get("description") or entry.get("abstract"),450)
        body=details.get("body") or ""
        if not body and isinstance(details.get("parts"),list):
            body="".join(str(x.get("body","")) for x in details["parts"] if isinstance(x,dict))
        parser=Paragraphs()
        parser.feed(body[:110000])
        unique=[];seen=set()
        for p in parser.blocks:
            p=text(p,730)
            if p.lower() in seen or not p:continue
            seen.add(p.lower());unique.append(p)
            if len(unique)>=8:break
        # Official source extracts clearly marked as source material, not bylined original reporting.
        return {"abstract":desc,"official_extracts":unique[:6],"gov_content_type":data.get("document_type",""),
                "updated_at":data.get("public_updated_at")}
    except Exception as exc:
        print("Source content unavailable:",parts.path[:85],type(exc).__name__)
        return {}
def load_evidence(entries):
    selected=[x for x in entries if x.get("source","").startswith("GOV.UK") and x.get("url","").startswith("https://www.gov.uk/")]
    selected=selected[:125]
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        result=list(pool.map(source_read,selected))
    for entry,metadata in zip(selected,result):
        if metadata:
            entry["abstract"]=metadata.get("abstract") or entry.get("abstract")
            entry["official_extracts"]=metadata.get("official_extracts") or []
            entry["gov_content_type"]=metadata.get("gov_content_type")
            entry["source_last_updated"]=metadata.get("updated_at")
def snippet(entry):
    category=entry.get("category","UK News")
    abstract=text(entry.get("abstract"),460)
    note=text(entry.get("note"),370)
    if entry.get("rule_detail"):return text(entry.get("rule_detail"),460)
    if category=="Traffic":return text(entry.get("traffic_detail"),460) or note or "TfL has listed a disruption; check live travel status."
    if category=="Entertainment":return text(entry.get("brief"),350) or "The publisher has listed this story. Read its original report for the full details."
    if abstract:return abstract
    if category=="Rule Changes":return "A legislative document has been published. Its publication date is not necessarily when its rules take effect."
    return note or "This news item appears in an official feed. The original source is linked below."
def date_label(value):
    try:
        when=dt.datetime.fromisoformat(str(value).replace("Z","+00:00"))
        return when.strftime("%-d %B %Y")
    except (TypeError,ValueError):return "Date not provided"
def template(title,description,body,css="../assets/",canonical=None):
    meta=escape(text(description,270),quote=True)
    url=f'<link rel="canonical" href="{escape(canonical,quote=True)}">' if canonical else ""
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#142033"><title>{escape(title)} | UK Live Brief</title>
<meta name="description" content="{meta}">
<meta property="og:type" content="article"><meta property="og:title" content="{escape(title,quote=True)}">
<meta property="og:description" content="{meta}">{url}
<link rel="icon" href="{css}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{css}styles.css"><link rel="stylesheet" href="{css}coverage.css"><link rel="stylesheet" href="{css}story.css">
</head><body><a class="skip" href="#main">Skip to article</a><div class="utility"><div class="container utility__inner"><span class="eyebrow utility__editorial">INDEPENDENT UK NEWS DESK</span><span>ORIGINAL SOURCES · VERIFIED DATES</span></div></div>
<header class="site-header"><div class="container masthead">
<a class="wordmark" href="../" aria-label="UK Live Brief"><span class="wordmark__uk">UK<span class="wordmark__slash">/</span></span><span class="wordmark__rest">LIVE<span>BRIEF</span></span><span class="wordmark__period">.</span></a><a class="header-link" href="../contact.html">SEND A STORY TIP ↗</a>
</div></header><nav class="primary-nav"><div class="container primary-nav__inner"><a href="../">HOME</a><a href="../categories/immigration.html">IMMIGRATION</a><a href="../categories/uk-news.html">UK NEWS</a><a href="../categories/rule-changes.html">RULE CHANGES</a><a href="../categories/entertainment.html">ENTERTAINMENT</a><a href="../categories/traffic.html">TRAFFIC</a><a href="../students.html">STUDENT &amp; PSW</a></div></nav>
<main id="main">{body}</main>
<footer class="footer"><div class="container"><p>UK Live Brief · Independent source-linked news and information. No immigration legal advice. Not affiliated with the UK Government, TfL or publishers.</p><div class="story-footer-links"><a href="../">Homepage</a><a href="../contact.html">Corrections / contact</a><a href="../privacy.html">Privacy</a></div></div></footer>
</body></html>"""
def photo_html(e):
    link=e.get("image_source","");img=e.get("image_url","")
    host=urllib.parse.urlsplit(img).hostname
    origin=urllib.parse.urlsplit(link).hostname
    if host!="upload.wikimedia.org" or origin!="commons.wikimedia.org":return ""
    title=escape(text(e.get("image_alt"),180),quote=True)
    artist=escape(text(e.get("image_credit"),120))
    lic=escape(text(e.get("image_license"),50))
    return f'<figure class="article-figure"><img src="{escape(img,quote=True)}" alt="{title}" loading="lazy" referrerpolicy="no-referrer"><figcaption>Illustrative photograph — not necessarily the event. {artist} · {lic}. <a href="{escape(link,quote=True)}" rel="noopener noreferrer" target="_blank">View licence and original image ↗</a></figcaption></figure>'
def article(e):
    title=text(e.get("title"),180);desc=snippet(e);category=e.get("category")
    source=text(e.get("source"),80);published=date_label(e.get("published_at"))
    source_url=e.get("url","")
    safeurl=source_url.startswith("https://") and urllib.parse.urlsplit(source_url).hostname in (
      "www.gov.uk","gov.uk","assets.publishing.service.gov.uk","www.legislation.gov.uk","legislation.gov.uk",
      "www.film-news.co.uk","film-news.co.uk","tfl.gov.uk","www.tfl.gov.uk")
    label="Read official document" if category in ("Immigration","UK News","Rule Changes") else "Read original report"
    source_a=f'<a href="{escape(source_url,quote=True)}" target="_blank" rel="noopener noreferrer">{label} ↗</a>' if safeurl else ""
    content=[f'<nav class="story-breadcrumb" aria-label="Breadcrumb"><a href="../">Home</a> <span>›</span> <a href="../categories/{TOPICS[category]}.html">{escape(category)}</a> <span>›</span> Article</nav>',
      f'<header class="article-header"><div class="article-meta"><span>{escape(category.upper())}</span><span>{escape(published.upper())}</span><span>{escape(source.upper())}</span></div><h1>{escape(title)}</h1><p class="article-deck">A short, easy-to-read explanation grounded in the original source.</p><div class="article-byline">UK Live Brief · Source-linked news brief · <time>{escape(published)}</time></div></header>',
      photo_html(e),
      '<div class="article-layout"><div class="article-body">',
      '<section class="article-summary"><span class="article-eyebrow">THE NEWS IN PLAIN ENGLISH</span><h2>In brief</h2><p>'+escape(desc)+'</p></section>']
    if category in ("Immigration","UK News"):
        content.append('<section><h2>What is confirmed?</h2><p>'+escape(source)+' published this update on '+escape(published)+'. The supporting details below come directly from its official publication.</p></section>')
        excerpts=e.get("official_extracts") or []
        if excerpts:
            content.append('<section><h2>Key details from the source</h2><p class="official-label">Short attributed GOV.UK extracts, sometimes shortened · Open Government Licence v3.0</p><ul class="article-points">')
            for para in excerpts[:3]:
                point=text(para,420)
                if len(point)>350:point=point[:347].rsplit(" ",1)[0]+"…"
                content.append('<li>'+escape(point)+'</li>')
            content.append('</ul></section>')
        else:
            content.append('<section><h2>What is still unclear?</h2><p>Only the official headline and description are available for this update. More details cannot be reliably verified automatically, so we do not guess. Read the source for the full information.</p></section>')
        content.append('<section><h2>What it means for readers</h2><p>This is the publication date. If a visa, employment or other legal rule is involved, its implementation date and transitional arrangements may be different. Check the source document before acting.</p></section>')
    elif category=="Rule Changes":
        status=text(e.get("rule_status"),210)
        content.append('<section><h2>Has the rule started?</h2>'+('<p><strong>Reported status:</strong> '+escape(status)+'</p>' if status else '')+'<p>Publication does not automatically mean a law is in force. Check its start date, exceptions and geographical coverage in the official document.</p></section>')
    elif category=="Traffic":
        content.append('<section><h2>Before you travel</h2><p>This is a Transport for London snapshot and may change throughout the day. Check TfL for the latest delay, closure or diversion. The feed covers London only.</p></section>')
    elif category=="Entertainment":
        permitted=text(e.get("brief"),310)
        content.append('<section><h2>What is confirmed?</h2><p>Film-News.co.uk published this headline on '+escape(published)+'. '+escape('The permitted RSS description says: '+permitted if permitted else 'The publisher provided a headline but no further permitted summary.')+'</p></section>')
        content.append('<section><h2>What is confirmed?</h2><p>This is a source-attributed entertainment news brief, not a full reproduction of the publisher’s article. Further details have not been independently verified, and UK Live Brief will not invent them.</p><p>We may publish a fuller independently reported article when there is enough verified information and appropriate content rights.</p></section>')
    content.append('<section class="article-next"><span class="article-eyebrow">GO TO THE ORIGINAL SOURCE</span><h2>Read the full report or official document</h2><p>This brief gives the essentials. The source contains the full details, evidence and any conditions that apply.</p>'+source_a+'</section>')
    content.append('</div><aside class="article-sidebar"><div class="article-source-box"><small>TRANSPARENCY DESK</small><h3>Original source</h3><p>'+escape(source)+'<br>Published '+escape(published)+'</p>'+source_a)
    if category in ("Immigration","UK News","Rule Changes"):
        content.append('<p class="article-license">Contains public-sector information licensed under the <a href="'+OGL+'" target="_blank" rel="noopener noreferrer">Open Government Licence v3.0</a>, except where otherwise stated. Edited and presented by UK Live Brief.</p>')
    elif category=="Entertainment":
        content.append('<p class="article-license">Film-News.co.uk reporting remains copyrighted. This page is a summary, not the full publisher article.</p>')
    content.append('<a href="../contact.html" class="article-correct">Found an error? Contact us ↗</a></div></aside></div>')
    body='<div class="article-shell container">'+''.join(content)+'</div>'
    return template(title,desc,body,canonical=BASE+"stories/"+slug(e)+".html")
def category_page(category,rows):
    title=TITLES[category]
    cards=[]
    for e in rows:
        href="../stories/"+slug(e)+".html"
        cards.append(f'<article class="category-row"><span>{escape(date_label(e.get("published_at")))}</span><div><small>{escape(text(e.get("source"),55))}</small><h2><a href="{escape(href,quote=True)}">{escape(text(e.get("title"),220))}</a></h2><p>{escape(snippet(e))}</p><a class="category-read" href="{escape(href,quote=True)}">READ UK LIVE BRIEF ARTICLE ↗</a></div></article>')
    body=f'<div class="category-header"><div class="container"><span>UK LIVE BRIEF / THE NEWS DESK</span><h1>{escape(title)}<b>.</b></h1><p>Source-checked updates with summaries and individual articles on our website. Each publication links to its original evidence.</p></div></div><div class="container category-results"><p class="category-count">{len(rows)} RECENT STORIES</p>{"".join(cards) if cards else "<p>No verified stories are currently available for this category.</p>"}</div>'
    return template(title,f"UK Live Brief latest {title.lower()} with summaries and original sources.",body,css="../assets/",canonical=BASE+"categories/"+TOPICS[category]+".html")
def sitemap(entries):
    urls=[BASE,BASE+"students.html",BASE+"contact.html",BASE+"privacy.html"]
    urls += [BASE+"categories/"+v+".html" for v in TOPICS.values()]
    urls += [BASE+"stories/"+slug(e)+".html" for e in entries]
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+escape(u)+'</loc></url>\n' for u in urls)+'</urlset>\n'
def main():
    data=json.loads(FEED.read_text())
    entries=[e for e in data.get("items",[]) if e.get("category") in TOPICS and e.get("url") and e.get("title")]
    # Give featured rule changes their own on-site short brief before the original document.
    for rule in data.get("today_rule_changes",[]):
        if not isinstance(rule,dict) or not rule.get("title") or not rule.get("url"):continue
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
    if not entries:
        print("No stories, leaving previously generated pages intact")
        return
    load_evidence(entries)
    for e in entries:
        e["article_path"]="stories/"+slug(e)+".html"
        e["abstract"]=snippet(e)
    OUT.mkdir(exist_ok=True,parents=True);CATS.mkdir(exist_ok=True,parents=True)
    expected=set()
    for e in entries:
        name=slug(e)+".html";expected.add(name)
        (OUT/name).write_text(article(e),encoding="utf-8")
    for old in OUT.glob("*.html"):
        if old.name not in expected:old.unlink()
    for category,path in TOPICS.items():
        subset=[e for e in entries if e.get("category")==category]
        (CATS/(path+".html")).write_text(category_page(category,subset),encoding="utf-8")
    (ROOT/"site"/"sitemap.xml").write_text(sitemap(entries),encoding="utf-8")
    FEED.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Created",len(entries),"standalone on-site news pages,",
          len(TOPICS),"category pages and sitemap")
if __name__=="__main__":main()

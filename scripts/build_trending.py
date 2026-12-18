#!/usr/bin/env python3
"""Build transparent, current UK search-trends and source-backed news pages.

Google Trends terms are NOT news reports or facts about an event.  News cards
only describe dated, attributed stories from the verified publishing feed.
If the Trends service fails, say so rather than publishing fabricated trends.
"""
import datetime as dt
from html import escape
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

try:
    from . import build_articles as news
except ImportError:
    import build_articles as news

SITE=Path(__file__).resolve().parents[1]/"site"
URL="https://www.uklivebrief.co.uk/categories/trending.html"
LOCAL=ZoneInfo("Europe/London")


def fresh_terms(data,now):
    chosen=[];seen=set()
    for term in data.get("trending_searches",[]):
        if not isinstance(term,dict):continue
        title=term.get("title")
        if not isinstance(title,str) or not title.strip() or len(title)>110:continue
        if term.get("source")!="Google Trends · United Kingdom":continue
        if title.casefold() in seen:continue
        try:
            when=dt.datetime.fromisoformat(term.get("published_at","").replace("Z","+00:00"))
            age=(now-when).total_seconds()/3600
            if not (0<=age<=36):continue
        except (ValueError,TypeError):continue
        seen.add(title.casefold())
        chosen.append(term)
    return chosen[:10]


def current_headlines(data,now):
    selected=[]
    for story in data.get("items",[]):
        if not isinstance(story,dict) or story.get("category") not in ("Politics","UK News"):
            continue
        if not (isinstance(story.get("title"),str) and isinstance(story.get("url"),str)):
            continue
        host=urlsplit(story["url"]).hostname
        if host not in ("www.gov.uk","www.bbc.co.uk","www.bbc.com",
                        "www.theguardian.com","theguardian.com"):continue
        try:
            when=dt.datetime.fromisoformat(story.get("published_at","").replace("Z","+00:00"))
            age=(now-when).total_seconds()/3600
            if not (0<=age<=72):continue
        except (ValueError,TypeError):continue
        selected.append(story)
    selected.sort(key=lambda x:x["published_at"],reverse=True)
    politics=[e for e in selected if e["category"]=="Politics"][:8]
    general=[e for e in selected if e["category"]=="UK News"][:4]
    return politics+general


def select_reports(data,terms,now,site):
    """Use search interest to select existing reporting only. Never publish raw queries."""
    def words(value):
        return re.findall(r"[a-z0-9]+",value.casefold().replace("television","tv"))
    keywords=[words(t["title"]) for t in terms]
    pool=[]
    seen=set()
    for item in data.get("items",[]):
        path=item.get("article_path","")
        if not (item.get("editorial_ready") is True and item.get("category")!="Traffic"
                and isinstance(path,str) and re.fullmatch(r"stories/[a-z0-9-]+\.html",path)
                and (site/path).is_file() and item.get("abstract") and item.get("title")):
            continue
        try:
            age=(now-dt.datetime.fromisoformat(item["published_at"].replace("Z","+00:00"))).total_seconds()/3600
        except (ValueError,TypeError,KeyError,AttributeError):
            continue
        title=words(item["title"])
        if age<0 or age>168 or path in seen or tuple(title[:8]) in seen:continue
        seen.update([path,tuple(title[:8])])
        overlap=any(len(q)>=2 and ' '+' '.join(q)+' ' in ' '+' '.join(title)+' ' for q in keywords)
        pool.append((age,item,overlap))
    pool.sort(key=lambda r:r[0])
    if len(pool)>2:pool=pool[min(7,len(pool)//2):]
    matches=[e for age,e,hit in pool if hit and age<=96][:10]
    # Select different desks, favouring stories outside the opening slides.
    options=[e for _,e,_ in pool if e not in matches]
    picks=[]
    for item in options[4:]+options[:4]:
        if all(other["category"]!=item["category"] for other in picks):
            picks.append(item)
    for item in options:
        if item not in picks:picks.append(item)
    return matches,picks[:max(0,12-len(matches))]

def headline_cards(items,site=SITE,prefix="../"):
    out=[]
    for item in items:
        path=item.get("article_path","")
        if not (isinstance(path,str) and re.fullmatch(r"stories/[a-z0-9-]+\.html",path) and (site/path).is_file()):continue
        href=prefix+path
        image=news.thumbnail_html(item,href).replace('src="../assets/','src="'+prefix+'assets/')
        out.append('<article class="report-tile">'+image+'<div><small>'+
                   escape(item["category"])+' · '+escape(news.date_label(item["published_at"]))+' · '+
                   escape(item["source"])+'</small><h3><a href="'+href+'">'+escape(item["title"])+'</a></h3>'+
                   '<p>'+escape(item.get("abstract") or item.get("brief") or "")+'</p>'+
                   '<a class="report-open" href="'+href+'">Read story ↗</a>'+news.category_image_credit(item)+'</div></article>')
    if not out:return '<p>No recent UK Live Brief reports in this section.</p>'
    return '<div class="report-tiles">'+"".join(out)+'</div>'

STYLE="""<style>
#main .report-shelf{padding-block:20px;margin-block:0}
#main .report-shelf h1,#main .report-shelf h2{font:700 clamp(26px,3vw,40px)/1.1 Newsreader,Georgia,serif;margin:0 0 15px}
#main .report-shelf h2{font-size:26px;margin-top:20px}
#main .report-tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,285px),1fr));gap:22px}
#main .report-tile{min-width:0;border-top:3px solid #a5302b;background:#fffcf7;color:#231f1c;overflow-wrap:anywhere}
#main .report-tile>div{padding:14px}
#main .report-tile .category-thumb{display:block;width:100%;height:auto;aspect-ratio:2/1;overflow:hidden;border-radius:0}
#main .report-tile img{display:block;width:100%;height:100%;object-fit:cover}
#main .report-tile h3{font:700 clamp(22px,2vw,28px)/1.13 Newsreader,Georgia,serif;margin:9px 0}
#main .report-tile h3 a{color:inherit;text-decoration:none}
#main .report-tile h3 a:hover{text-decoration:underline}
#main .report-tile p{font:400 16px/1.52 'DM Sans',sans-serif;margin:0 0 12px}
#main .report-tile .category-image-credit{font-size:11px;line-height:1.35;margin:8px 0;color:#56504b}#main .report-tile small{display:block;font-size:11px;line-height:1.4}
#main .report-open{display:block;color:#92251f;font-weight:700;margin-bottom:8px}
</style>"""

def build(site=SITE,now=None):
    now=now or dt.datetime.now(dt.timezone.utc)
    if now.tzinfo is None:raise ValueError("Expected aware UTC time")
    feed=site/"data/news.json"
    doc=json.loads(feed.read_text(encoding="utf-8"))
    terms=fresh_terms(doc,now)
    matches,picks=select_reports(doc,terms,now,site)
    headlines=matches+picks
    doc["trending_reports"]=[e["article_path"] for e in headlines]
    doc["trend_matches"]=[e["article_path"] for e in matches]
    feed.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    if not headlines:
        picks=current_headlines(doc,now)
        headlines=picks
    body='<section class="container report-shelf"><h1>'+('Trending UK news' if matches else 'Top UK stories')+'</h1>'
    if matches:body+=headline_cards(matches,site,"../")
    if picks:
        if matches:body+='<h2>More from the newsroom</h2>'
        body+=headline_cards(picks,site,"../")
    body+='<p><a href="politics.html">UK politics ↗</a> · <a href="uk-news.html">Latest UK news ↗</a></p></section>'
    page=news.template("Trending UK news and top stories","Read the latest UK Live Brief coverage of public services, politics, money and immigration.",body,css="../assets/",canonical=URL,indexable=True)
    (site/"categories").mkdir(parents=True,exist_ok=True)
    (site/"categories/trending.html").write_text(page.replace("</head>",STYLE+"</head>",1),encoding="utf-8")
    home=('<section class="container report-shelf" id="trending-today"><h2>Stories to follow</h2>'+
          headline_cards(headlines[:6],site,"")+'<p><a href="categories/trending.html">More stories ↗</a></p></section>')
    home="<noscript>"+home+"</noscript>"
    index=site/"index.html"
    source=index.read_text(encoding="utf-8").replace("</head>",STYLE+"</head>",1)
    marker='<section class="container newspaper-desks"'
    if source.count(marker)!=1 or 'id="trending-today"' in source:
        raise ValueError("Cannot safely place daily trending section on homepage")
    # Put dated editions in a browsable archive after the current feed.
    editions=[]
    def archive(match):
        editions.append(match.group().replace("New <em>headlines.</em>","In this edition"))
        return ""
    source=re.sub(r'<section class="container (?:morning|evening|late)-edition newspaper-desks"[^>]*>.*?</section>',archive,source,flags=re.S)
    archive_html=('<details class="container edition-archive"><summary>Previous editions and special reports</summary>'+
                  "".join(editions)+'</details>') if editions else ''
    anchor='<section class="container about"'
    if anchor in source:
        source=source.replace(anchor,archive_html+anchor,1)
    else:
        source=source.replace('</main>',archive_html+'</main>',1)
    index.write_text(source.replace(marker,home+"\n"+marker,1),encoding="utf-8")
    print("Daily trending section:",len(terms),"recent verified Google UK search terms;",
          len(headlines),"linked stories.")


if __name__=="__main__":
    build()
    import build_local
    build_local.main()

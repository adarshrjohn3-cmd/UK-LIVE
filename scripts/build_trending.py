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


def list_terms(terms,compact=False):
    if not terms:
        return '<p class="trending-none">The Google Trends UK feed could not supply recent verified search terms. We will retry during the next scheduled update; nothing has been invented.</p>'
    out=['<ol class="trending-terms'+(' trending-terms--compact' if compact else '')+'">']
    for item in terms[:5 if compact else 10]:
        volume=str(item.get("approx_searches") or "")
        anchor='' if compact else ' id="trend-'+escape(item["title"].strip(),quote=True)+'"'
        out.append('<li'+anchor+'><strong>'+escape(item["title"])+'</strong>'+
                   ('<span>Google approximate search volume: '+escape(volume[:20])+'</span>' if volume and not compact else '')+
                   '</li>')
    out.append('</ol>')
    return "".join(out)


def headline_cards(data,site=SITE):
    """Link exclusively to UK Live Brief's published reports and short briefs.

    We never fall back to sending a reader straight to an outside publisher
    when a local page has not actually been generated.
    """
    out=[]
    for e in data:
        path=e.get("article_path")
        if not (isinstance(path,str) and re.fullmatch(r"stories/[a-z0-9-]+[.]html",path)
                and (site/path).is_file()):
            continue
        href="../"+path
        date=escape(news.date_label(e.get("published_at")))
        src=escape(str(e.get("source","")))
        kind="FULL REPORT" if e.get("editorial_ready") is True else "SOURCE-ATTRIBUTED BRIEF"
        out.append('<article class="trending-headline"><small>'+
                   escape(e["category"])+' · '+date+' · '+src+' · '+kind+
                   '</small><h3><a href="'+escape(href,quote=True)+'">'+
                   escape(e["title"])+'</a></h3></article>')
    return "".join(out) if out else (
        '<p>No recent UK Live Brief reports are available in this edition. '
        'The newsroom will update this page after verifying new source material.</p>')


def build(site=SITE,now=None):
    now=now or dt.datetime.now(dt.timezone.utc)
    if now.tzinfo is None:raise ValueError("Expected aware UTC time")
    now=now.astimezone(dt.timezone.utc)
    doc=json.loads((site/"data/news.json").read_text(encoding="utf-8"))
    terms=fresh_terms(doc,now)
    headlines=current_headlines(doc,now)
    date=now.astimezone(LOCAL).strftime("%-d %B %Y")
    intro=('Latest data from the Google Trends United Kingdom RSS feed. '
           'Trending search terms are topics people are looking up, not verified '
           'claims, political endorsements or a ranking of our site traffic.')
    body=(
      '<div class="category-header"><div class="container"><span>UK LIVE BRIEF / DISCOVERY</span>'
      '<h1>Trending in the UK <b>today.</b></h1><p>'+escape(intro)+'</p></div></div>'
      '<section class="container trending-page" aria-labelledby="trend-searches-title">'
      '<div class="trending-page__header"><span class="section-kicker">UNITED KINGDOM / GOOGLE SEARCH INTEREST</span>'
      '<h2 id="trend-searches-title">Trending searches · '+escape(date)+'</h2>'
      '<p>Google Trends shows heightened search interest, not independently verified news. '
      'The displayed approximate traffic is a Google Trends estimate, not readership of UK Live Brief.</p></div>'
      +list_terms(terms)+
      '<p class="trending-credit"><a href="https://trends.google.com/trending?geo=GB" '
      'target="_blank" rel="noopener noreferrer">View the original Google Trends UK feed ↗</a></p>'
      '</section><section class="container trending-page" aria-labelledby="politics-headlines-title">'
      '<div class="trending-page__header"><span class="section-kicker">VERIFIED SOURCE DATES / NEWS</span>'
      '<h2 id="politics-headlines-title">Latest politics &amp; UK headlines</h2>'
      '<p>Current headlines from attributed publishers and government releases. '
      'This is a latest-news list, not a claim that every story is statistically trending.</p></div>'
      +headline_cards(headlines,site)+
      '<p class="trending-credit"><a href="politics.html">Browse all UK politics coverage ↗</a></p></section>'
    )
    page=news.template(
      "UK trending searches and today's political headlines",
      "Current UK Google Trends searches and the latest source-attributed UK political headlines, with original publication dates.",
      body,css="../assets/",canonical=URL,indexable=True)
    (site/"categories").mkdir(parents=True,exist_ok=True)
    (site/"categories/trending.html").write_text(page,encoding="utf-8")
    home=(
      '<section class="container trending-home" id="trending-today" aria-labelledby="trending-home-heading">'
      '<div class="trending-home__intro"><div><span class="section-kicker">UPDATED FROM UK SEARCH DATA</span>'
      '<h2 id="trending-home-heading">Trending in the UK <em>today.</em></h2>'
      '<p>Search topics from Google Trends UK. These are search interests, not independently '
      'verified news or the most-read articles on this website.</p></div>'
      '<a href="categories/trending.html">ALL TRENDS &amp; POLITICAL NEWS ↗</a></div>'
      +list_terms(terms,compact=True)+
      '<div class="trending-home__links"><a href="categories/politics.html">Latest UK politics ↗</a>'
      '<span>Source: Google Trends · '+escape(date)+'</span></div></section>'
    )
    index=site/"index.html"
    source=index.read_text(encoding="utf-8")
    # The photo carousel now sits in the right-hand column of the lead area.
    # Keep the independent daily search-trends index below the main lead,
    # before the following newspaper desks, without moving the sidebar.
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
    index.write_text(source.replace('<section class="container topic-index"',home+'\n<section class="container topic-index"',1),encoding="utf-8")
    print("Daily trending section:",len(terms),"recent verified Google UK search terms;",
          len(headlines),"source-attributed political/UK headlines.")


if __name__=="__main__":build()

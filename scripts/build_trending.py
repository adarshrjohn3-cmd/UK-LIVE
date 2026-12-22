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
        if host not in ("www.gov.uk","gov.uk"):continue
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
        if not (item.get("editorial_ready") is True and item.get("category")!="Traffic" and item.get("opinion") is not True
                and isinstance(path,str) and re.fullmatch(r"stories/[a-z0-9-]+\.html",path)
                and (site/path).is_file() and item.get("abstract") and item.get("title")
                and news.allowed_front_source(item.get("url"))):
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

def add_reviewed_illustration(row, category, site):
    """Attach an exact registered archive photo to a manually written report."""
    row.update(news.FALLBACK_PHOTOS[category])
    local=news.cached_path(row["image_url"])
    if (site/local).is_file():
        row["image_local"]=local


def build(site=SITE,now=None):
    now=now or dt.datetime.now(dt.timezone.utc)
    if now.tzinfo is None:raise ValueError("Expected aware UTC time")
    feed=site/"data/news.json"
    doc=json.loads(feed.read_text(encoding="utf-8"))
    # Persistent original newsroom report, sourced from HC 791.
    report=json.loads("{\"title\":\"UK visa sponsorship blow: 32 occupations lose Temporary Shortage List access from January 2027\",\"category\":\"Immigration\",\"source\":\"Home Office\",\"url\":\"https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/impact-assessment-revision-of-the-temporary-shortage-list-for-work-routes-eligibility-accessible\",\"published_at\":\"2026-12-18T14:30:00Z\",\"abstract\":\"International graduates and sponsored workers face narrower employment options as 32 occupations lose temporary sponsorship access at the end of December.\",\"article_path\":\"stories/uk-visa-sponsorship-32-occupations-january-2027.html\",\"editorial_ready\":true}")
    add_reviewed_illustration(report,"Immigration",site)
    story=site/report["article_path"]
    story.parent.mkdir(parents=True,exist_ok=True)
    story.write_text(news.template(report["title"],report["abstract"],"<article class=\"container\" style=\"max-width:800px;margin:24px auto;overflow-wrap:anywhere\"><p>IMMIGRATION · 18 December 2026 · UK Live Brief</p><h1>UK visa sponsorship blow: 32 occupations lose Temporary Shortage List access from January 2027</h1>"+news.photo_html(report)+"<p><strong>International graduates and sponsored workers face narrower employment options as 32 occupations lose temporary sponsorship access at the end of December.</strong></p><p>The Home Office has confirmed that the interim Temporary Shortage List expires on 31 December. Its replacement retains 20 existing occupations and adds eight, leaving 32 former entries outside the revised list. The new list is due to expire on 31 July 2028.</p><h2>Which jobs are affected?</h2><p>Check the occupation code rather than relying on your job title. The following are abbreviated descriptions of the removed codes.</p><ul><li>1243 Logistics managers</li><li>1258 Consultancy directors</li><li>3111 Laboratory technicians</li><li>3115 Quality assurance technicians</li><li>3131 IT operations technicians</li><li>3132 IT support technicians</li><li>3412 Writers and translators</li><li>3414 Dancers and choreographers</li><li>3417 Photography and broadcasting technicians</li><li>3422 Fashion designers</li><li>3429 Other design occupations</li><li>3520 Legal associate professionals</li><li>3532 Brokers</li><li>3533 Insurance underwriters</li><li>3541 Procurement officers</li><li>3549 Other business associate professionals</li><li>3552 Business sales executives</li><li>3554 Marketing associate professionals</li><li>3571 HR officers</li><li>3573 Vocational trainers</li><li>4121 Credit controllers</li><li>4122 Bookkeepers and payroll staff</li><li>4129 Other financial administrators</li><li>4132 Pension and insurance clerks</li><li>5225 Refrigeration technicians</li><li>5231 Vehicle mechanics and electricians</li><li>5232 Vehicle body repairers</li><li>5233 Vehicle paint technicians</li><li>5244 Audio and video engineers</li><li>5245 IT engineers</li><li>5311 Steel erectors</li><li>8133 Routine inspectors and testers</li></ul><h2>What happens to existing visas?</h2><p>Current permission is not automatically cancelled. Workers relying on the expiring list may need sponsorship in another eligible occupation for their next application. Separate protections exist for eligible workers who entered the route before 22 July 2025 and certain Immigration Salary List workers. These protections are not a blanket extension for Temporary Shortage List entrants.</p><h2>What should graduates do?</h2><p>Check your occupation code and discuss sponsorship with your employer. The new rules apply to certificates issued from 1 January 2027; applications using certificates issued earlier are assessed under the previous rules. Obtain regulated immigration advice if your circumstances are uncertain.</p><h2>Why is the list changing?</h2><p>The government says it wants temporary overseas recruitment to focus on evidenced shortages while employers develop domestic recruitment and training.</p><h2>Official sources</h2><p><a href=\"https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/impact-assessment-revision-of-the-temporary-shortage-list-for-work-routes-eligibility-accessible\">Home Office impact assessment and full occupation list</a> · <a href=\"https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/explanatory-memorandum-to-the-statement-of-changes-in-immigration-rules-hc-791-10-december-2026-accessible\">Explanatory memorandum, HC 791</a></p><p><a href=\"../categories/immigration.html\">More immigration news</a></p></article>",css="../assets/",canonical="https://www.uklivebrief.co.uk/"+report["article_path"],indexable=True),encoding="utf-8")
    doc["items"]=[report]+[x for x in doc["items"] if x.get("article_path")!=report["article_path"]]
    editorial=json.loads("{\"title\":\"Editorial: Do Indians own London? The truth behind the viral property ownership claim\",\"category\":\"UK News\",\"source\":\"UK Live Brief · Editorial\",\"url\":\"https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/ethnicity/articles/ethnicgroupdifferencesinhealthemploymenteducationandhousingshowninenglandandwalescensus2021/2023-03-15\",\"published_at\":\"2026-12-18T14:30:00Z\",\"abstract\":\"Adarsh Reni John examines what census homeownership figures reveal — and what they cannot tell us about ownership of the capital.\",\"article_path\":\"stories/editorial-do-indians-own-london.html\",\"editorial_ready\":true}")
    add_reviewed_illustration(editorial,"Business",site)
    (site/editorial["article_path"]).write_text(news.template(editorial["title"],editorial["abstract"],"<article class=\"container\" style=\"max-width:800px;margin:24px auto;overflow-wrap:anywhere\"><p>EDITORIAL · 18 December 2026</p><h1>Do Indians own London? The truth behind the viral property ownership claim</h1>"+news.signed_author_html("../","Chief Editor · 18 December 2026","Investigated and written by Adarsh Reni John")+news.photo_html(editorial)+"<p>Adarsh Reni John examines what census homeownership figures reveal — and what they cannot tell us about ownership of the capital.</p><p>A claim circulating online suggests that people of Indian heritage own more property in London than White British residents. The evidence does not establish this.</p><h2>What the numbers say</h2><p>Positive Money's analysis of the 2021 Census found homeownership rates of 66% among Indian households and 59% among White British households in London, against 47% overall. These are rates within each group, not shares of all property titles.</p><h2>Nationality is not ethnicity</h2><p>British citizens of Indian heritage, Indian-born migrants and overseas investors are distinct populations. Census tenure figures do not count investment portfolios or establish the nationality of every property owner. Nor do they measure ownership of commercial property.</p><h2>The real housing question</h2><p>Across England, government figures for the two years to March 2023 show homeownership rates of 70% for White British households and 68% for Indian households. Geography, household resources and access to mortgages matter. The debate deserves evidence about affordability, supply and access to housing rather than assumptions about communities.</p><h2>Conclusion</h2><p>Indian households have a relatively high homeownership rate in London. That is not proof that Indians own most of the capital.</p><h2>Sources</h2><ul><li><a href=\"https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/ethnicity/articles/ethnicgroupdifferencesinhealthemploymenteducationandhousingshowninenglandandwalescensus2021/2023-03-15\">ONS Census 2021 housing analysis</a></li><li><a href=\"https://positivemoney.org/uk/update/how-does-the-housing-crisis-affect-different-ethnic-groups-in-london/\">Positive Money London census analysis</a></li><li><a href=\"https://www.ethnicity-facts-figures.service.gov.uk/housing/owning-and-renting/home-ownership/latest/\">Government homeownership statistics</a></li></ul></article>",css="../assets/",canonical="https://www.uklivebrief.co.uk/"+editorial["article_path"],indexable=True),encoding="utf-8")
    editorial["byline"]="Adarsh Reni John"
    doc["items"]=[editorial]+[x for x in doc["items"] if x.get("article_path")!=editorial["article_path"]]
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

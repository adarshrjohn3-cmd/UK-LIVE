"""Generate separate local editions. Only assign named places, and roll up, never down."""
import datetime as dt
import json,re,html,urllib.request,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from xml.etree import ElementTree as ET
from html import escape as esc
from zoneinfo import ZoneInfo
import build_articles as news

SITE=Path(__file__).resolve().parents[1]/"site"
BASE="https://www.uklivebrief.co.uk/"
NOW=dt.datetime.now(dt.timezone.utc)
UK=ZoneInfo("Europe/London")
AREAS={
"London":"Westminster|Croydon|Camden|Bromley|Haringey|Hackney|Southwark|Lambeth|Brent|Ealing|Hounslow|Harrow|Islington|Greenwich|Lewisham|Newham|Barnet|Enfield|Hillingdon|Redbridge|Tower Hamlets|Waltham Forest|Wandsworth|Hammersmith|Kensington|Barking and Dagenham|Havering|Bexley|Sutton|Merton|Richmond upon Thames|Kingston upon Thames",
"South East":"Surrey|Kent|Hampshire|East Sussex|West Sussex|Oxfordshire|Berkshire|Buckinghamshire|Isle of Wight|Brighton|Oxford|Reading|Southampton|Portsmouth|Guildford|Crawley|Canterbury|Milton Keynes|Epsom|Reigate|Redhill|Tadworth|Maidstone|Woking|Slough",
"South West":"Bristol|Bath|Cornwall|Devon|Dorset|Somerset|Wiltshire|Gloucestershire|Plymouth|Exeter|Bournemouth|Swindon|Gloucester|Cheltenham|Taunton|Torquay|Truro|Salisbury",
"East of England":"Norfolk|Suffolk|Essex|Hertfordshire|Bedfordshire|Cambridgeshire|Cambridge|Norwich|Ipswich|Peterborough|Luton|Watford|Chelmsford|Colchester|Southend",
"East Midlands":"Nottinghamshire|Leicestershire|Derbyshire|Lincolnshire|Northamptonshire|Rutland|Nottingham|Leicester|Derby|Lincoln|Northampton",
"West Midlands":"Birmingham|Coventry|Wolverhampton|Stoke-on-Trent|Solihull|Herefordshire|Staffordshire|Shropshire|Worcestershire|Warwickshire|Worcester|Hereford|Telford|Shrewsbury|Dudley|Walsall",
"North West":"Manchester|Liverpool|Lancashire|Cheshire|Cumbria|Merseyside|Greater Manchester|Preston|Chester|Blackpool|Carlisle|Bolton|Salford|Stockport|Warrington|Blackburn",
"North East":"Newcastle upon Tyne|Sunderland|Gateshead|Durham|Northumberland|Teesside|Middlesbrough|Darlington|Hartlepool|Tyne and Wear",
"Yorkshire and the Humber":"Leeds|Sheffield|Bradford|York|Hull|Huddersfield|Doncaster|Wakefield|Barnsley|Harrogate|North Yorkshire|South Yorkshire|West Yorkshire|East Yorkshire|Grimsby",
"Scotland":"Edinburgh|Glasgow|Aberdeen|Dundee|Inverness|Perth|Stirling|Falkirk|Paisley|Fife|Highlands|Scottish Borders|Ayrshire|Dumfries|Aberdeenshire|Orkney|Shetland|East Lothian|West Lothian",
"Wales":"Cardiff|Swansea|Newport|Wrexham|Carmarthenshire|Pembrokeshire|Gwynedd|Powys|Anglesey|Flintshire|Conwy|Merthyr Tydfil|Bridgend|North Wales|South Wales",
"Northern Ireland":"Belfast|Derry|Armagh|Lisburn|Newry|County Antrim|County Down|Fermanagh|Tyrone|Ballymena|Enniskillen|Omagh"}
AREAS={k:v.split("|") for k,v in AREAS.items()}
NATIONS=["England","Scotland","Wales","Northern Ireland"]
AREAS["England"]=list(AREAS)[:9]
parent={place:region for region,places in AREAS.items() for place in places}
parent.update(dict.fromkeys("Guildford Epsom Reigate Redhill Tadworth Woking".split(),"Surrey"))
places=list(dict.fromkeys(NATIONS+list(parent)))
def slug(s):return re.sub('[^a-z0-9]+','-',s.lower()).strip('-')
def url(s):return '/local/'+slug(s)+'.html'
def ancestors(place):
    while place:
        yield place
        place=parent.get(place)
def label(s):return "London Live" if s=="London" else s

def named(place,title):
    if place in ('Reading','Bath','Perth','Newport','York','Derby','Sutton','Brent','Richmond upon Thames','Durham','Lincoln','Harrow','Highlands','Stirling'):
        if not re.search(r'\b'+re.escape(place)+r'\b',title):return False
    if place=='York' and 'new york' in title.lower():return False
    if place=='London' and 'london, ontario' in title.lower():return False
    if place=='Newcastle upon Tyne':return bool(re.search(r'\bnewcastle\b(?![- ]under)',title,re.I))
    return bool(re.search(r'\b'+re.escape(place)+r'\b',title,re.I))
# Source-checked local assignment for hand-written police reports. Roll up only.
POLICE_LOCAL_AREAS={
  "stories/vincent-carberry-missing-person-appeal-derry-december-2026.html": ["Derry"],
  "stories/paddington-heathrow-rail-disruption-new-year-2026.html": ["London", "Slough", "Reading"],
  "stories/carrickfergus-fatal-road-collision-december-2026.html": [
    "County Antrim"
  ],
  "stories/coalisland-man-charged-december-2026.html": [
    "Tyrone"
  ],
  "stories/met-kidnap-gang-sentencing-december-2026.html": [
    "London",
    "Derby"
  ],
  "stories/croydon-fatal-collision-shakera-donegan-december-2026.html": [
    "Croydon"
  ],
  "stories/psni-christmas-home-security-december-2026.html": [
    "Northern Ireland"
  ],
  "stories/bromley-beckenham-police-car-fatal-collision-december-2026.html": [
    "Bromley"
  ],
  "stories/greenwich-archie-cruxton-murder-investigation-december-2026.html": [
    "Greenwich"
  ],
  "stories/mallusk-robbery-arrest-december-2026.html": ["County Antrim"],
  "stories/south-belfast-burglary-appeal-december-2026.html": ["Belfast"],
  "stories/dunmurry-house-fire-december-2026.html": [
    "Belfast"
  ]
}

def local_rows():
    # Publish only existing original reports from the newsroom feed.
    rows=[]
    data=json.loads((SITE/'data/news.json').read_text())
    for item in data['items']:
        if not item.get('article_path') or not item.get('editorial_ready') or not (SITE/item['article_path']).is_file():continue
        if item.get('source')=='UK Live Brief' and item['article_path'] in POLICE_LOCAL_AREAS and news.allowed_front_source(item.get('url')):
            if 0 <= (NOW-dt.datetime.fromisoformat(item['published_at'].replace('Z','+00:00'))).total_seconds()<7*86400:
                for area in POLICE_LOCAL_AREAS[item['article_path']]:
                    if area in places:
                        rows.append([area,item['title'],'/'+item['article_path'],item['published_at'],'UK Live Brief'])
            continue
        host=(urllib.parse.urlsplit(item.get('url','')).hostname or '').lower()
        if not (host=='gov.uk' or host.endswith('.gov.uk') or host in ('parliament.uk','www.parliament.uk','legislation.gov.uk','www.legislation.gov.uk','ons.gov.uk','www.ons.gov.uk','tfl.gov.uk','www.tfl.gov.uk','ofcom.org.uk','www.ofcom.org.uk')):continue
        title=item['title']
        if not 0 <= (NOW-dt.datetime.fromisoformat(item['published_at'].replace('Z','+00:00'))).total_seconds()<7*86400:continue
        for place in places:
            if place in ('North West','North East','South East','South West','Reading','Bath','Perth','Sutton','York','Newport','Derby','Brent','Durham','Highlands','Lincoln'):continue
            if named(place,title):
                rows.append([place,title,'/'+item['article_path'],item['published_at'],'UK Live Brief'])
    return rows

# Locally written service reports, with a fixed publication date and expiry.
SPECIAL=[
("Edinburgh","Hogmanay traffic restrictions start before New Year’s Eve","The street party traffic order runs from 27 December to 2 January. A separate order covers the torchlight procession on 29 December. Edinburgh residents planning a journey should check the order for their street and travel time, as restrictions vary across the city.","https://www.edinburgh.gov.uk/downloads/download/16145/roadworks-and-events-list","City of Edinburgh Council","2027-01-03"),
("Bristol","Bristol households must book Christmas tree collections by 6 January","The city’s free Christmas tree collection service requires a booking this winter. Bristol City Council asks residents to book by Wednesday 6 January 2027. Its collection calendar also lets households check their ordinary waste dates.","https://www.bristol.gov.uk/residents/bins-and-recycling/bins-and-recycling-collection-dates","Bristol City Council","2027-01-07"),
("Reigate","Reigate and Banstead bin dates change over Christmas","Crews will work on 28 December and on two Saturdays, 2 and 9 January, to catch up after the Christmas Day and New Year’s Day breaks. The borough says normal household collections resume on Monday 11 January. Check your address before putting bins out.","https://www.reigate-banstead.gov.uk/christmas-bins","Reigate & Banstead Borough Council","2027-01-12"),
("London","Will London fares rise by 4.2% in March? What TfL budget figures mean","A 4.2% fares increase in March 2027 is one of the assumptions in Transport for London’s budget submission flagged by City Hall on 14 December. The figure is a planning assumption. It does not confirm what an individual passenger will pay for a particular journey.","https://www.london.gov.uk/tfl-fares-increase-expected-soon","London City Hall","2026-12-26")]
CSS="""<style>
#area-switch{margin:8px auto 0;display:flex;align-items:center;gap:12px;flex-wrap:wrap;border-block:1px solid #c8bda9;padding-block:9px;font:700 14px/1.35 'DM Sans',Arial,sans-serif}
#area-switch a,.edition-links a{color:#28221f;text-decoration:none}
#area-switch a:first-child{color:#fff;background:#9a3027;padding:9px 13px;border-radius:4px}
#area-switch a:hover,.edition-links a:hover,.place-item a:hover{text-decoration:underline}
#area-switch select{margin-left:auto;max-width:100%;min-width:0;width:200px;flex-shrink:1;padding:8px;border:1px solid #b7aa99;background:white;color:#30251c;font:inherit}
.local-paper{margin-block:24px 52px;color:#221f1c;min-width:0;max-width:100%;box-sizing:border-box;overflow-wrap:anywhere}
.local-paper .place-mast{border-bottom:4px solid #a8332a;padding-bottom:18px}
.local-paper h1{font:700 clamp(32px,5vw,65px)/1.04 Georgia,serif;margin:10px 0;overflow-wrap:anywhere;letter-spacing:-.035em}
.local-paper h1 b,.local-paper small{color:#973027}
.local-paper h2{font:700 clamp(23px,2vw,32px)/1.18 Georgia,serif;margin:10px 0}
.local-paper p{font:400 17px/1.55 'DM Sans',Arial,sans-serif;color:#413932;margin:10px 0}
.local-paper small{font:700 12px/1.45 'DM Sans',Arial,sans-serif}
.edition-links{display:flex;gap:7px;flex-wrap:wrap;margin:15px 0}
.edition-links a{padding:8px 12px;border:1px solid #d4c9ba;border-radius:20px;font:600 14px/1.25 Arial,sans-serif;background:#fffdf9}
.local-paper .place-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 32px}
.local-paper .place-item{padding:18px 0;border-bottom:1px solid #cfc3b5;overflow-wrap:anywhere}
.local-paper .place-item:first-child{grid-column:1/-1}
.local-paper .place-item:first-child h2{font-size:clamp(27px,3.5vw,46px)}
.local-paper .place-item h2 a{color:#25211e;text-decoration:none}
.local-paper .place-item .read-local{color:#982e25;font:700 14px/1.4 Arial,sans-serif}
@media(max-width:1100px){#area-switch{gap:8px;font-size:13px}#area-switch select{flex:1;min-width:115px;font-size:16px}#area-switch a:nth-of-type(n+2){display:none}.local-paper .place-grid{grid-template-columns:100%}}
</style>"""
active=set()
def switch(current=""):
    common=['London','South East','South West','Scotland','Edinburgh','Wales','Northern Ireland']
    options=''.join('<option value="'+url(p)+'"'+(' selected' if p==current else '')+'>'+esc(label(p))+('' if p in active else ' — no recent stories')+'</option>' for p in sorted(places,key=lambda p:(p not in active,p)))
    return ('<nav class="container" id="area-switch" aria-label="Local news"><a href="/local/index.html">Local news ↗</a>'+
            ''.join('<a href="'+url(p)+'">'+esc(label(p))+'</a>' for p in common)+
            '<select aria-label="Choose your area" onchange="if(this.value)location.assign(this.value)"><option value="">Choose area</option><option value="/">UK front page</option>'+options+'</select></nav>')

def links(group):
    return '<div class="edition-links">'+''.join('<a href="'+url(p)+'">'+esc(label(p))+'</a>' for p in group)+'</div>'

def save(name,content,title,desc,visible=True):
    link="local/"+(slug(name) if name else 'index')+'.html'
    page=news.template(title,desc,'<div class="container local-paper">'+content+'</div>',canonical=BASE+link,indexable=visible)
    page=page.replace('</head>','''<style>
    body.newspaper-edition .primary-nav__inner,body.newspaper-edition .edition-quick-nav__inner,
    body.newspaper-edition .mobile-site-nav__inner{max-width:100%;min-width:0;overflow-x:auto;justify-content:flex-start;box-sizing:border-box}
    .local-paper .place-item img{max-width:100%;height:auto}
    @media(max-width:1150px){body.newspaper-edition .masthead{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
    body.newspaper-edition .masthead>*{max-width:100%;min-width:0;white-space:normal}
    body.newspaper-edition .utility__inner{flex-wrap:wrap}}
    </style></head>''',1)
    if name:page=page.replace('UNITED KINGDOM EDITION',esc(label(name).upper())+' EDITION',1)
    (SITE/link).write_text(page.replace("</head>",CSS+"</head>",1).replace('<main id="main">','<main id="main">'+switch(name),1),encoding='utf-8')
    return link

def main():
    (SITE/'local').mkdir(exist_ok=True)
    rows=local_rows()
    originals={'/'+r['article_path']:r for r in json.loads((SITE/'data/news.json').read_text())['items'] if r.get('article_path')}
    briefs={}
    for p,title,summary,href,src,until in SPECIAL:
        if "2026-12-18"<=NOW.date().isoformat()<until:
            story_path="stories/local-"+slug(title)+".html"
            (SITE/"stories").mkdir(exist_ok=True)
            content='<article class="container local-paper"><h1>'+esc(title)+'</h1><p>'+esc(summary)+'</p><p>Primary source: <a href="'+esc(href)+'">'+esc(src)+'</a></p><p><a href="'+url(p)+'">Back to local news</a></p></article>'
            (SITE/story_path).write_text(news.template(title,summary,content,canonical=BASE+story_path,indexable=True),encoding="utf-8")
            briefs["/"+story_path]=summary
            rows.append([p,title,"/"+story_path,"2026-12-18T11:45:00+00:00","UK Live Brief"])
    buckets={p:{} for p in places}
    for area,title,href,stamp,src in rows:
        if not href.startswith('/stories/'):continue
        key=re.sub(r'\W+',' ',title.lower()).strip()
        for p in ancestors(area):
            if any(entry[2]==href for entry in buckets[p].values()):continue
            buckets[p][key]=(area,title,href,stamp,src)
    active.clear()
    active.update(p for p in places if buckets[p])
    pages=[]
    directory='<header class="place-mast"><small>UK LIVE BRIEF / LOCAL</small><h1>Find your <b>local news</b></h1><p>Choose a nation, region, county or city.</p>'+links(NATIONS)+'</header>'
    for area in AREAS:
        if area=="England":continue
        directory+='<h2><a href="'+url(area)+'">'+esc(area)+'</a></h2>'+links(sorted(p for p in AREAS[area] if p in active))
    if active!=set(places):
        directory+='<details><summary>Areas awaiting recent stories</summary>'+links(sorted(set(places)-active))+'</details>'
    pages.append(save("",directory,"Local UK news by city, region and nation","Find UK Live Brief editions for England, Scotland, Wales and Northern Ireland."))
    for p,records in buckets.items():
        chosen=sorted(records.values(),key=lambda r:r[3],reverse=True)[:24]
        crumb=' / '.join('<a href="'+url(k)+'">'+esc(k)+'</a>' for k in reversed(list(ancestors(p))[1:]))
        body='<header class="place-mast"><small><a href="/">UK</a> / <a href="/local/index.html">LOCAL NEWS</a> '+crumb+'</small><h1>UK Live Brief <b>'+esc(label(p))+'</b></h1></header>'
        if p in AREAS:
            body+=('<details><summary style="padding:14px 0;cursor:pointer;font-weight:700">Choose an area in '+esc(p)+'</summary>'+links(AREAS[p])+'</details>')
        if not chosen:
            body+='<p>No recent local reports available for '+esc(p)+'.</p>'
            if p in parent:body+='<p><a href="'+url(parent[p])+'">Browse '+esc(parent[p])+' news ↗</a></p>'
        body+='<div class="place-grid">'
        for area,title,href,stamp,src in chosen:
            dtlabel=dt.datetime.fromisoformat(stamp.replace("Z","+00:00")).astimezone(UK).strftime('%d %b %Y')
            action='Read on UK Live Brief' if href.startswith('/') else ('View official notice' if href in briefs else 'Read at '+src)
            body+='<article class="place-item"><small>'+esc(area+' · '+dtlabel+' · '+src)+'</small><h2><a href="'+esc(href)+'">'+esc(title)+'</a></h2>'
            if href in originals:
                row=originals[href]
                body+=news.thumbnail_html(row,href)+news.category_image_credit(row)+'<p>'+esc(row.get('abstract') or '')+'</p>'
            if href in briefs:body+='<p>'+esc(briefs[href])+'</p>'
            body+='<a class="read-local" href="'+esc(href)+'">'+esc(action)+' ↗</a></article>'
        body+='</div>'
        link=save(p,body,label(p)+' news',p+' local news, public notices and regional updates. Read the latest stories affecting '+p+'.',bool(chosen))
        if chosen:pages.append(link)
    for path in SITE.rglob('*.html'):
        if path.parent.name=="local":continue
        page=path.read_text(encoding='utf-8')
        if 'id="area-switch"' in page:continue
        if '<main id="main">' in page:
            page=page.replace('<main id="main">','<main id="main">'+switch(),1).replace("</head>",CSS+"</head>",1)
            path.write_text(page,encoding='utf-8')
    sitemap=SITE/'sitemap.xml'
    xml=sitemap.read_text()
    more=''.join('<url><loc>'+BASE+x+'</loc></url>\n' for x in pages if BASE+x not in xml)
    sitemap.write_text(xml.replace('</urlset>',more+'</urlset>'))
    print('LOCAL EDITIONS',len(places),'active',len(pages)-1,'example counts',{k:len(buckets[k]) for k in NATIONS+['London','South East','South West','Edinburgh','Surrey']})
    print('LOCAL QUIET',','.join(k for k in places if not buckets[k]))
if __name__=='__main__':main()

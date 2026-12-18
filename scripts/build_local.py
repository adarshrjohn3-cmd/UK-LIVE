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

# Per-area sources. BBC headlines open at the original publisher.
feeds={
"London":"england/london","South East":"england/surrey england/kent england/sussex england/hampshire england/oxford england/berkshire",
"South West":"england/bristol england/devon england/cornwall england/somerset england/dorset england/wiltshire england/gloucestershire",
"East of England":"england/essex england/norfolk england/suffolk england/cambridgeshire england/beds_bucks_and_herts",
"East Midlands":"england/nottingham england/leicester england/derbyshire england/lincolnshire england/northamptonshire",
"West Midlands":"england/birmingham_and_black_country england/coventry_and_warwickshire england/stoke_and_staffordshire england/shropshire england/hereford_and_worcester",
"North West":"england/manchester england/merseyside england/lancashire england/cumbria",
"North East":"england/tyne england/tees england/wear",
"Yorkshire and the Humber":"england/leeds england/sheffield_and_south_yorkshire england/york_and_north_yorkshire england/humberside",
"Scotland":"scotland scotland/edinburgh_east_and_fife scotland/glasgow_and_west scotland/tayside_and_central scotland/north_east_orkney_and_shetland scotland/highlands_and_islands scotland/south_scotland",
"Wales":"wales wales/north_west_wales wales/south_east_wales wales/south_west_wales wales/north_east_wales wales/mid_wales",
"Northern Ireland":"northern_ireland northern_ireland/foyle_and_west"}
def named(place,title):
    if place in ('Reading','Bath','Perth','Newport','York','Derby','Sutton','Brent','Richmond upon Thames','Durham','Lincoln','Harrow','Highlands','Stirling'):
        if not re.search(r'\b'+re.escape(place)+r'\b',title):return False
    if place=='York' and 'new york' in title.lower():return False
    if place=='London' and 'london, ontario' in title.lower():return False
    if place=='Newcastle upon Tyne':return bool(re.search(r'\bnewcastle\b(?![- ]under)',title,re.I))
    return bool(re.search(r'\b'+re.escape(place)+r'\b',title,re.I))
def fetch(job):
    region,source=job
    address="https://feeds.bbci.co.uk/news/"+source+"/rss.xml"
    try:
        req=urllib.request.Request(address,headers={"User-Agent":"UKLiveBrief/1.0 (+https://www.uklivebrief.co.uk/contact.html)"})
        with urllib.request.urlopen(req,timeout=6) as r:
            root=ET.fromstring(r.read(1800000))
        out=[]
        for item in root.findall('./channel/item')[:60]:
            title=' '.join(html.unescape(item.findtext("title","")).split())
            link=item.findtext("link","").split('?')[0]
            if not re.match(r'https://www\.bbc\.(?:com|co\.uk)/news/',link) or not title:continue
            try:when=parsedate_to_datetime(item.findtext("pubDate","")).astimezone(dt.timezone.utc)
            except Exception:continue
            if not 0<=(NOW-when).total_seconds()<7*86400:continue
            summary=item.findtext("description","")
            targets=[p for p in AREAS[region] if named(p,title+" "+summary)]
            if not targets and source.split('/')[-1] in ('surrey','kent','devon','cornwall','somerset','dorset','wiltshire','gloucestershire','essex','norfolk','suffolk','cambridgeshire','derbyshire','lincolnshire','northamptonshire','shropshire','lancashire','cumbria'):
                targets=[source.split('/')[-1].title()]
            if not targets:targets=[region]
            for p in targets:out.append([p,title,link,when.isoformat(),'BBC News'])
        return out
    except Exception:return []


# Supplement quiet towns with dated public notices from UK public authorities.
def notices(group):
    query='('+' OR '.join('"'+p+'"' for p in group)+') site:gov.uk when:7d'
    link='https://news.google.com/rss/search?'+urllib.parse.urlencode(dict(q=query,hl='en-GB',gl='GB',ceid='GB:en'))
    out=[]
    try:
        with urllib.request.urlopen(link,timeout=5) as r:
            root=ET.fromstring(r.read(1500000))
        for item in root.findall('./channel/item'):
            src=item.find('source')
            if src is None or not src.text:continue
            host=urllib.parse.urlsplit(src.get('url','')).hostname or ''
            if not host.endswith('.gov.uk'):continue
            title=html.unescape(item.findtext('title','')).removesuffix(' - '+src.text).strip()
            href=item.findtext('link','')
            if not href.startswith('https://news.google.com/rss/articles/'):continue
            when=parsedate_to_datetime(item.findtext("pubDate","")).astimezone(dt.timezone.utc)
            if not 0<=(NOW-when).total_seconds()<7*86400:continue
            for place in group:
                if named(place,title) and (place not in ('Reading','Bath','Derby','Sutton','Newport','Perth','Lincoln','York','Brent','Durham') or slug(place) in host):
                    out.append([place,title,href,when.isoformat(),src.text])
    except Exception:pass
    return out

def local_rows():
    jobs=[(r,s) for r,ss in feeds.items() for s in ss.split()]
    with ThreadPoolExecutor(max_workers=6) as pool:
        rows=[x for group in pool.map(fetch,jobs) for x in group]
    covered={x[0] for x in rows}
    quiet=[p for p in places if p not in AREAS and p not in covered]
    with ThreadPoolExecutor(max_workers=4) as pool:
        notices_found=[x for group in pool.map(notices,[quiet[i:i+5] for i in range(0,len(quiet),5)]) for x in group]
    print('LOCAL additional public notices',len(notices_found))
    rows.extend(notices_found)
    print('Regional sources:',len(rows),'headlines')
    data=json.loads((SITE/'data/news.json').read_text())
    for item in data['items']:
        if not item.get('article_path') or not item.get('editorial_ready') or not (SITE/item['article_path']).is_file():continue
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
#area-switch select{margin-left:auto;max-width:100%;min-width:0;width:200px;padding:8px;border:1px solid #b7aa99;background:white;color:#30251c;font:inherit}
.local-paper{margin-block:24px 52px;color:#221f1c}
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
@media(max-width:760px){#area-switch{gap:8px;font-size:13px}#area-switch select{flex:1;min-width:115px;font-size:16px}#area-switch a:nth-of-type(n+2){display:none}.local-paper .place-grid{grid-template-columns:100%}}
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
            briefs[href]=summary
            rows.append([p,title,href,"2026-12-18T11:45:00+00:00",src])
    buckets={p:{} for p in places}
    for area,title,href,stamp,src in rows:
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
                body+=news.thumbnail_html(row,href)+'<p>'+esc(row.get('abstract') or '')+'</p>'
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

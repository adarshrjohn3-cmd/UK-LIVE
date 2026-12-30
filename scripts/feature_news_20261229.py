"""29 December edition: original, time-stamped public-service reporting."""
import json
from html import escape
from pathlib import Path
try:
    from . import build_articles as news
    from .photo_rights import registered_photo, cached_path
except ImportError:
    import build_articles as news
    from photo_rights import registered_photo, cached_path

SITE=Path(__file__).resolve().parents[1]/"site"
DATE="29 December 2026"
STORIES=[
{
"slug":"uk-new-year-weather-snow-ice-rain-december-2026",
"title":"Cold-health alert across England from 8pm as New Year weather turns colder",
"abstract":"The UK Health Security Agency has issued a yellow cold-health alert across every English region from 8pm on 30 December. The Met Office’s earlier outlook warns of a colder New Year with possible travel disruption.",
"category":"UK News","region":"United Kingdom","stamp":"2026-12-29T07:15:00Z",
"url":"https://weather.metoffice.gov.uk/forecast/uk?playlistVideoId=6264452258001",
"photo":"Wet_along_Drumbarley_Road_-_geograph.org.uk_-_8419237.jpg",
"caption":"Wet conditions on Drumbarley Road, Northern Ireland, in October 2026. Archive illustration, not today's weather or a forecast map.",
"updated":"2026-12-30T07:22:00Z",
"sections":[
("30 December update: nationwide cold-health alert in England","The UK Health Security Agency’s 29 December update announces a yellow cold-health alert for every region of England from 8pm on Wednesday 30 December. This is a health alert rather than a guarantee of widespread snowfall. UKHSA says cold conditions can particularly affect people aged 65 and over and those with existing health conditions. The agency urges people to check on vulnerable friends, relatives and neighbours. The published statement contains an inconsistent end-date label, so check the live alert dashboard for the latest expiry rather than relying on a fixed end time here."),
("A colder end to 2026","The Met Office’s national outlook issued at 4am on Tuesday 29 December indicates a change in conditions as the country approaches New Year. Tuesday is expected to bring intermittent sunshine and showers, with northern areas experiencing the more frequent rain and some snowfall on higher ground. Central parts of the UK could see a period of heavier rain later in the day as winds strengthen."),
("When conditions could deteriorate","Rain is forecast to move towards southern areas overnight into Wednesday, accompanied by stronger winds. Temperatures are expected to fall by morning. Wednesday’s outlook is colder, with showers turning wintry over northern hills and a possibility of frost and ice; western coastal areas may remain windy."),
("New Year’s Day: a risk, not a certainty","The three-to-five-day outlook includes the possibility of very wet and windy conditions on Friday 1 January, with significant snowfall and disruption in some places. The forecast does not establish which individual towns will experience snow or guarantee disruption. The position of any rain or snowfall can change as forecasts develop."),
("Before making a journey","People planning celebrations, airport trips or long drives should check the latest local forecast and official weather warnings immediately before departure. Build extra time into journeys if conditions deteriorate. Check the rail operator and road authority for actual disruption rather than assuming that a forecast amounts to a cancelled service. This is a dated forecast report, not a live warning service.")
],
"sources":[("UKHSA: official cold-health alert updated 29 December","https://www.gov.uk/government/news/ukhsa-issues-first-cold-health-alert-of-winter-202627"),("UKHSA: live weather-health alert dashboard","https://ukhsa-dashboard.data.gov.uk/weather-health-alerts"),("Met Office national outlook, issued 04:00 UTC on 29 December","https://weather.metoffice.gov.uk/forecast/uk?playlistVideoId=6264452258001"),("Met Office live weather warnings","https://weather.metoffice.gov.uk/warnings-and-advice/uk-warnings"),("Environment Agency: live flooding information for England","https://check-for-flooding.service.gov.uk/"),("National Rail: journey and service information","https://www.nationalrail.co.uk/")],
"note":"Originally published 29 December; updated 30 December with the UKHSA cold-health alert. Forecast and alert status may change. Check the latest official information before travel."
},
{
"slug":"paddington-heathrow-rail-disruption-new-year-2026",
"title":"No Paddington–Heathrow trains until New Year’s Eve: major rail changes continue",
"abstract":"Passengers travelling on 29 December face planned engineering work affecting Great Western Railway, Heathrow Express and the Elizabeth line, with some changes continuing through 3 January.",
"category":"Traffic","region":"London and Thames Valley","stamp":"2026-12-29T07:15:01Z",
"url":"https://www.nationalrail.co.uk/dolphinjunction/",
"photo":"GWR_Hitachi_train_at_Paddington_Station,_London.jpg",
"caption":"A Great Western Railway train at London Paddington, photographed in July 2023. Archive illustration, not evidence of today's service.",
"sections":[
("Why trains are affected","Network Rail is carrying out major work around Dolphin Junction near Slough over the festive period to improve reliability on the busy Thames Valley route. The programme includes new points equipment and overhead electrification work. National Rail's published timetable identifies significant service alterations from 27 December to 3 January inclusive."),
("Heathrow Airport passengers","On Tuesday 29 and Wednesday 30 December, Heathrow Express and Elizabeth line services between central London and Heathrow Airport are not scheduled to operate. The Piccadilly line is the available rail alternative under the published plan. Heathrow Express and Elizabeth line airport services are due to return on Thursday 31 December. Passengers should check their actual departure route and travel time, allowing more time for airport check-in."),
("Bristol, South Wales and the West of England","Great Western Railway trains cannot operate to or from London Paddington through 3 January. Some Bristol and South Wales services are being diverted to London Euston, with longer journey times. Many other long-distance services are due to start or finish at Reading. These diverted trains do not provide normal intermediate stops at Reading or Didcot Parkway; passengers should follow their operator’s specific itinerary."),
("Slough and Reading","Between 27 and 30 December the Elizabeth line is not operating between Paddington and Reading; replacement buses run on parts of the route via Ealing Broadway. The published plan changes again from New Year’s Eve, with replacement buses on sections west of Hayes & Harlington. Other options include services from London Waterloo to Reading and Chiltern services from Marylebone, depending on the destination and ticket acceptance."),
("Plan before you depart","This is scheduled engineering disruption, not a report of an unexpected incident. Check the National Rail journey planner and the operator’s advice for the date and route you intend to use. Accessible travel arrangements and replacement-bus boarding points should be confirmed before leaving.")
],
"sources":[("National Rail: Dolphin Junction upgrade and alternatives","https://www.nationalrail.co.uk/dolphinjunction/"),("National Rail: detailed engineering timetable, 26 December–3 January","https://www.nationalrail.co.uk/engineering-works/major-engineering-work-london-paddington-20261226/"),("Network Rail: Paddington station information","https://www.networkrail.co.uk/rail-travel/our-stations/london-paddington/"),("TfL journey planner","https://tfl.gov.uk/plan-a-journey/")],
"note":"Travel advice checked on 29 December. Planned services and live departures may differ."
},
{
"slug":"vincent-carberry-missing-person-appeal-derry-december-2026",
"title":"Police renew appeal for missing 21-year-old Vincent Carberry in Derry",
"abstract":"PSNI renewed its appeal on 28 December, asking anyone with information about Vincent Carberry’s whereabouts to contact officers. His family is anxious to know he is safe.",
"category":"UK News","region":"Northern Ireland","stamp":"2026-12-29T07:14:59Z",
"url":"https://www.psni.police.uk/latest-news/appeal-information-whereabouts-man-derrylondonderry",
"photo":"PSNI_Skoda_Octavia.jpg",
"caption":"An archive photograph of a PSNI vehicle from November 2023. It is not evidence of Vincent’s disappearance; the official appeal links to his photograph.",
"sections":[
("Police seek information","The Police Service of Northern Ireland renewed its appeal on Monday evening, 28 December, for information that could help establish the welfare of Vincent Carberry, aged 21. Police said he was last seen in the Fernabbey Court area of Derry/Londonderry at about 9.30pm on Wednesday 16 December."),
("Description supplied by officers","The latest public media appeal describes Vincent as having a slim build, short dark hair and a height of about 5ft 4in. At the time he was last seen, officers said he was wearing a dark-blue padded jacket, a white T-shirt, black cargo trousers and dark trainers. The police appeal page carries a photograph of Vincent; readers should use that official image rather than the illustrative picture on this article."),
("Family appeal","His mother told police that the family had been deeply worried throughout Christmas and hoped he would make contact to reassure them. The force is asking Vincent to get in touch if he can, and has requested information from anyone who might have seen him."),
("How to help","In its renewed appeal the PSNI also asked people in the Northern Estates area to look at their own sheds and outbuildings and report any signs of entry in recent days. Anyone with information should contact the police on 101, quoting reference 1473 of 17/12/26, or use the official witness appeal form. Please send information to officers, not public speculation on social media."),
("Status of the appeal","This report records the police appeal issued 28 December and checked on the morning of 29 December. No later resolution was located at that check. Missing-person appeals can change at short notice; check the latest official police information before sharing.")
],
"sources":[("PSNI original public appeal and photograph, 24 December","https://www.psni.police.uk/latest-news/appeal-information-whereabouts-man-derrylondonderry"),("Official witness appeal form","https://orlo.uk/yc3KY")],
"note":"Primary source: PSNI public media statement received directly by UK Live Brief at 18:34 on 28 December 2026. The official page linked below is the earlier public appeal. The supplied portrait is not reproduced while wider publication rights are unconfirmed."
}
]
def row_for(s,site):
    p=registered_photo(s["photo"])
    loc=cached_path(p["image_url"])
    if (site/loc).is_file():p["image_local"]=loc
    if s.get("updated"):p["updated_at"]=s["updated"]
    return dict(title=s["title"],category=s["category"],region=s["region"],source="UK Live Brief",
        url=s["url"],article_path="stories/"+s["slug"]+".html",published_at=s["stamp"],
        abstract=s["abstract"],brief=s["abstract"],editorial_ready=True,kind="Original source-checked news",
        editorial_photo_caption=s["caption"],**p)
def article(s,r):
    e=escape
    href=news.BASE+r["article_path"]
    cat="traffic" if s["category"]=="Traffic" else "uk-news"
    img=news.photo_html(r).replace("<figcaption>","<figcaption>"+e(s["caption"])+" ",1)
    body=('<div class="article-shell container"><nav class="story-breadcrumb"><a href="../">Home</a> › <a href="../categories/'+cat+'.html">'+e(s["category"])+'</a> › '+e(s["region"])+'</nav>'
        '<header class="article-header"><div class="article-meta"><span>'+e(s["region"].upper())+'</span><span>29 DECEMBER 2026</span></div><h1>'+e(r["title"])+'</h1><p class="article-deck">'+e(r["abstract"])+'</p><p class="article-byline">UK Live Brief editorial desk · 29 December 2026</p></header>'+img+
        '<div class="article-layout"><div class="article-body">'+''.join('<h2>'+e(h)+'</h2><p>'+e(p)+'</p>' for h,p in s["sections"])+
        '<section class="article-source-citation"><h2>Official sources and verification</h2><p>'+e(s["note"])+'</p><ul>'+''.join('<li><a href="'+e(url,quote=True)+'" target="_blank" rel="noopener noreferrer">'+e(label)+'</a></li>' for label,url in s["sources"])+'</ul></section><p>For corrections contact the <a href="../contact.html">newsroom</a>.</p></div></div></div>')
    schema={"@context":"https://schema.org","@type":"NewsArticle","headline":r["title"],"description":r["abstract"],"datePublished":r["published_at"],"dateModified":r.get("updated_at",r["published_at"]),"mainEntityOfPage":href,"author":{"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"},"image":r["image_url"],"isBasedOn":[u for _,u in s["sources"]]}
    if s.get("updated"):
        body=body.replace("UK Live Brief editorial desk · 29 December 2026","UK Live Brief editorial desk · Published 29 December 2026 · Updated 30 December 2026")
    return news.template(r["title"],r["abstract"],body,canonical=href,social_image=r["image_url"],article_schema=schema)
def panel(rows,prefix,ident,title):
    e=escape
    return '<section class="container morning-edition newspaper-desks" id="'+ident+'"><div class="newspaper-desks__heading"><h2>'+e(title)+'</h2></div><div class="newspaper-desks__grid">'+''.join('<article class="newspaper-desks__card"><a href="'+prefix+e(r["article_path"])+'"><img src="'+e(news.photo_src(r,prefix),quote=True)+'" alt="'+e(r["editorial_photo_caption"],quote=True)+'" loading="lazy" style="width:100%;aspect-ratio:16/9;object-fit:cover;display:block;margin-bottom:0.55rem"></a><p style="font-size:0.72rem">'+e(r["image_credit"])+' · <a href="'+e(r["image_license_url"],quote=True)+'">'+e(r["image_license"])+'</a> · <a href="'+e(r["image_source"],quote=True)+'">Archive image, not event evidence</a></p><span class="section-kicker">'+e(r["category"].upper())+'</span><h3><a href="'+prefix+e(r["article_path"])+'">'+e(r["title"])+'</a></h3><p>'+e(r["abstract"])+'</p></article>' for r in rows)+'</div></section>'
def publish(site=SITE):
    f=site/"data/news.json";d=json.loads(f.read_text(encoding="utf-8"))
    rows=[row_for(s,site) for s in STORIES]
    if site==SITE:
        try:
            from .feature_news_20261226 import cache_edition_photos
        except ImportError:
            from feature_news_20261226 import cache_edition_photos
        cache_edition_photos(rows)
    paths={r["article_path"] for r in rows};urls={r["url"].rstrip("/") for r in rows}
    for s,r in zip(STORIES,rows):
        dest=site/r["article_path"];dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(article(s,r),encoding="utf-8")
    d["items"]=sorted(rows,key=lambda x:x["published_at"],reverse=True)+[r for r in d.get("items",[]) if r.get("article_path") not in paths and str(r.get("url","")).rstrip("/") not in urls]
    f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sm=site/"sitemap.xml";xml=sm.read_text(encoding="utf-8")
    for r in rows:
        u=news.BASE+r["article_path"]
        if u not in xml:xml=xml.replace("</urlset>","<url><loc>"+escape(u)+"</loc></url>\n</urlset>",1)
    sm.write_text(xml,encoding="utf-8")
    for p,prefix,marker,selected,ident,title in [
        ("index.html","","<section class=\"container newspaper-desks\" id=\"news-desks\"",rows,"morning-edition-29-dec","29 December morning news"),
        ("categories/uk-news.html","../","<section class=\"container category-results\"",[r for r in rows if r["category"]=="UK News"],"morning-uk-29-dec","29 December UK news"),
        ("categories/traffic.html","../","<section class=\"container category-results\"",[r for r in rows if r["category"]=="Traffic"],"morning-travel-29-dec","29 December travel news"),
        ("weather.html","","<div class=\"weather-hub__grid\"",[rows[0]],"morning-weather-29-dec","Latest dated forecast report")
    ]:
        if not (site/p).is_file():continue
        h=(site/p).read_text(encoding="utf-8")
        if marker in h and 'id="'+ident+'"' not in h:
            (site/p).write_text(h.replace(marker,panel(selected,prefix,ident,title)+"\n"+marker,1),encoding="utf-8")
    print("Published 29 December source-checked reporting:",len(rows))
if __name__=="__main__":
    publish()

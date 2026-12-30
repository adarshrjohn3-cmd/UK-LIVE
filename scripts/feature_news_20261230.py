"""30 December desk: original source-checked news; consolidate duplicate official listings."""
import json
import re
from html import escape
from pathlib import Path
try:
    from . import feature_news_20261229 as morning
except ImportError:
    import feature_news_20261229 as morning

SITE=Path(__file__).resolve().parents[1]/'site'
STORIES=json.loads(r'''[
{
    "slug": "strangford-suspected-arson-police-appeal-december-2026",
    "title": "Police appeal after suspected arson causes extensive damage in Strangford",
    "abstract": "Police say an unoccupied property in the Downpatrick Road area was extensively damaged by a fire on Wednesday morning. Officers are seeking witnesses and footage.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-30T11:17:10Z",
    "url": "https://www.uklivebrief.co.uk/stories/strangford-suspected-arson-police-appeal-december-2026.html",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI police vehicle; it does not show the Strangford incident or any person connected with it.",
    "sections": [
      [
        "Police investigation",
        "The Police Service of Northern Ireland is investigating a fire at an unoccupied property in Strangford, County Down, on Wednesday 30 December. Firefighters were at the scene in the Downpatrick Road area when they contacted police. In its statement to UK Live Brief, the force described the damage as extensive and said it was treating the fire as arson."
      ],
      [
        "Witness appeal",
        "Local policing Sergeant Reid asked people who were in the area at around 1am on Wednesday to come forward if they noticed suspicious activity. Police also want any relevant CCTV or dashcam material."
      ],
      [
        "How to help",
        "Anyone with information can use the official PSNI witness appeal form or call police on 101, quoting reference 75 of 30/12/2026. Information can also be passed anonymously to Crimestoppers on 0800 555 111. The investigation is ongoing; no suspect or motive was confirmed in the release."
      ]
    ],
    "sources": [
      [
        "PSNI: official witness appeal reporting form",
        "https://reporting.psni.police.uk/appeals"
      ],
      [
        "PSNI: latest public news and appeals",
        "https://www.psni.police.uk/latest-news"
      ],
      [
        "Crimestoppers: report information anonymously",
        "https://crimestoppers-uk.org/"
      ]
    ],
    "note": "Primary source: PSNI official public media statement received directly by UK Live Brief at 10:42am on Wednesday 30 December 2026. No incident-specific public release URL was located at publication; the official reporting and news pages are linked. The canonical story URL is used for this direct-email report rather than treating the general appeal form as a unique source."
  },
  {
    "slug": "leverington-building-fire-cambridgeshire-december-2026",
    "title": "More than 20 firefighters tackle blaze in derelict Leverington building",
    "abstract": "Cambridgeshire Fire and Rescue Service says no injuries were reported after a fire spread to the roof of a vacant building on Roman Court. The cause is being investigated.",
    "category": "UK News",
    "region": "Cambridgeshire",
    "stamp": "2026-12-30T11:17:10Z",
    "url": "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026-12-29-building-fire-leverington",
    "photo": "Cambridge-TL-cab-2.jpg",
    "caption": "Cambridgeshire Fire and Rescue Service vehicle photographed in September 2006. Clearly labelled archive image, not an image of the Leverington incident.",
    "sections": [
      [
        "Emergency response",
        "Fire crews responded to a building fire on Roman Court in Leverington, near Wisbech, on the evening of Tuesday 29 December. Cambridgeshire Fire and Rescue Service said more than 20 firefighters were involved, with personnel from Wisbech, March and Chatteris supported by colleagues from King's Lynn in Norfolk."
      ],
      [
        "Building damaged; no injuries reported",
        "The fire service described the property as a derelict single-storey building and said the fire had reached its roof by the time crews arrived. Firefighters brought the blaze under control and extinguished it. The service reported no injuries, and crews had returned to their stations by 11:30pm."
      ],
      [
        "Cause under investigation",
        "An investigation is planned to establish what caused the fire. The incident update did not identify a cause, so it would be premature to speculate. UK Live Brief will update this report if a verified material development is released."
      ]
    ],
    "sources": [
      [
        "Cambridgeshire Fire and Rescue Service: official incident report",
        "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026-12-29-building-fire-leverington"
      ],
      [
        "Cambridgeshire Fire and Rescue Service: December incidents",
        "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026/12/"
      ]
    ],
    "note": "Primary source: Cambridgeshire Fire and Rescue Service public incident bulletin received by email at 10:01am on 30 December, independently checked against the service's official incident report. No incident photograph was supplied; the image is a public-domain archive photograph."
  },
  {
    "slug": "poundstretcher-administration-risk-jobs-december-2026",
    "title": "Poundstretcher faces administration with around 3,000 jobs at risk",
    "abstract": "The discount chain says it has taken a step towards appointing administrators while a sale process continues. Its stores were reported to be open as usual.",
    "category": "Business",
    "region": "United Kingdom",
    "stamp": "2026-12-30T07:20:00Z",
    "url": "https://www.reuters.com/world/uk/uk-retailer-poundstretcher-brink-administration-2026-12-29/",
    "photo": "Poundstretcher_-_geograph.org.uk_-_3813628.jpg",
    "caption": "A Poundstretcher shop in Kent photographed in November 2013. Archive photograph; not evidence of a current closure or of today's trading.",
    "sections": [
      [
        "What has happened",
        "Poundstretcher announced on 29 December that it had filed a notice of intention to appoint administrators. Reuters and ITV reported the company’s statement that its board was continuing efforts to protect shops and employment while seeking a sale. ITV put its workforce at approximately 3,000 people and the estate at around 300 stores."
      ],
      [
        "Why the distinction matters",
        "A notice of intention is a step towards a possible administration, not confirmation that an administrator has already been appointed. The retailer told ITV that shops were still trading normally. No verified nationwide closure programme or redundancy total was available in the statement. Employees and customers should not assume that any particular branch will shut."
      ],
      [
        "What happens next",
        "A buyer or restructuring arrangement could change the outcome. The next material development would be a confirmed sale, formal appointment or another statement from the company. Until then the position remains uncertain. We will update this report when a verified announcement changes the status."
      ]
    ],
    "sources": [
      [
        "Reuters: company statement and reported filing, 29 December",
        "https://www.reuters.com/world/uk/uk-retailer-poundstretcher-brink-administration-2026-12-29/"
      ],
      [
        "ITV News: company statement and reported store and workforce figures, 29 December",
        "https://www.itv.com/news/2026-12-29/poundstretcher-files-to-appoint-administrators-with-thousands-of-jobs-at-risk"
      ]
    ],
    "note": "Original report compiled 30 December from the retailer's statement as reported independently by Reuters and ITV. UK Live Brief has not obtained the filing directly; job losses and store closures are not confirmed."
  },
  {
    "slug": "uk-house-prices-fall-nationwide-december-2026",
    "title": "UK house prices record first annual fall since January 2024",
    "abstract": "Nationwide’s December index records prices 0.1% below a year earlier and down 0.4% from November on a seasonally adjusted basis.",
    "category": "Business",
    "region": "United Kingdom",
    "stamp": "2026-12-30T07:21:00Z",
    "url": "https://www.nationwide.co.uk/media/hpi/reports/annual-house-price-growth-grinds-to-a-halt-in-2026",
    "photo": "Close-up_of_the_key_with_house_keychain.jpg",
    "caption": "Illustrative photograph of house keys, not a photograph of a particular home or transaction.",
    "sections": [
      [
        "The December figures",
        "Nationwide published its monthly house price report on 30 December. Its representative house price was £270,693 for December, against £273,104 in November, before seasonal adjustment. The index’s adjusted monthly change was minus 0.4%; its annual change was minus 0.1%. The annual measure is the weakest since January 2024."
      ],
      [
        "Different markets, different results",
        "The national figure conceals substantial regional differences. Nationwide’s fourth-quarter comparison recorded the North region up 5.4% against the same period of 2025 and the East Midlands down 2.3%. The lender also reported that terraced homes were up 0.7% over the year while flats were down 1.2%."
      ],
      [
        "What this means for buyers and sellers",
        "This is a lender’s index based on its representative mortgage transactions, not a valuation of every British home. A small national decline should not be treated as a prediction for an individual property or proof of a housing crash. Nationwide forecasts roughly 1% price growth in 2027, but stresses that economic and market conditions could change."
      ]
    ],
    "sources": [
      [
        "Nationwide: December 2026 primary house price release",
        "https://www.nationwide.co.uk/media/hpi/reports/annual-house-price-growth-grinds-to-a-halt-in-2026"
      ],
      [
        "Nationwide: how the index is calculated",
        "https://www.nationwide.co.uk/house-price-index/methodology"
      ],
      [
        "Reuters: reporting on the December index",
        "https://www.reuters.com/world/uk/uk-house-prices-fell-annual-terms-during-december-nationwide-says-2026-12-30/"
      ]
    ],
    "note": "Original source-linked reporting from Nationwide's 30 December release. The lender's measures and forecasts are attributed; this article is not personalised financial guidance."
  },
  {
    "slug": "girish-ad-dileep-film-rumour-denial-december-2026",
    "title": "Girish AD says no film with Dileep is currently in development",
    "abstract": "The Malayalam filmmaker has told Cinema Express that a reported collaboration is not in the works, following unverified reports about his next film.",
    "category": "Entertainment",
    "region": "Malayalam cinema",
    "stamp": "2026-12-30T07:19:00Z",
    "url": "https://www.cinemaexpress.com/malayalam/news/2026/Dec/29/girish-ad-refutes-claims-of-collaboration-with-dileep",
    "photo": "Dileep_2016.jpg",
    "caption": "Malayalam actor Dileep photographed at a public appearance in April 2016. Archive portrait, not a film still or evidence of a meeting with Girish AD.",
    "sections": [
      [
        "What the filmmaker confirmed",
        "Cinema Express reported on 29 December that director Girish AD had directly addressed speculation suggesting Dileep would be the lead actor in his next project. The director told the outlet that no such project was being developed at present. Times of India subsequently reported the clarification on 30 December."
      ],
      [
        "No confirmed collaboration",
        "The clarification is limited to the current status of the reported project. It is not a statement that the pair will never work together. Girish has not formally announced his next film in the report. Readers should distinguish a circulated casting claim from an announcement by the filmmaker or a production company."
      ],
      [
        "What to watch for",
        "A formal announcement from a director, production house or the actor would be the appropriate basis for a further report. We have not reproduced any promotional stills, film clips or copyrighted music."
      ]
    ],
    "sources": [
      [
        "Cinema Express: direct clarification from Girish AD, 29 December",
        "https://www.cinemaexpress.com/malayalam/news/2026/Dec/29/girish-ad-refutes-claims-of-collaboration-with-dileep"
      ],
      [
        "Times of India: coverage of the clarification, 30 December",
        "https://timesofindia.indiatimes.com/entertainment/malayalam/movies/news/girish-ad-dismisses-rumors-of-collaboration-with-dileep-clarifies-no-project-is-currently-in-development/articleshow/137155484.cms"
      ]
    ],
    "note": "Original reporting based on the published direct clarification; UK Live Brief did not conduct the interview or independently obtain a film contract. Licensed archive photograph of Dileep only."
  },
  {
    "slug": "hmp-leyhill-97-new-prison-places-december-2026",
    "title": "Gloucestershire prison gains 97 new places in government expansion",
    "abstract": "The Ministry of Justice says HMP Leyhill has added 97 places as part of a wider programme to increase prison capacity across England and Wales.",
    "category": "UK News",
    "region": "Gloucestershire",
    "stamp": "2026-12-30T07:18:00Z",
    "url": "https://www.gov.uk/government/news/100-places-added-to-south-west-prison-to-keep-streets-safe",
    "photo": "Leyhill_prison_-_geograph.org.uk_-_343694.jpg",
    "caption": "HMP Leyhill photographed in February 2007. Archive photograph, not a view of the new cells.",
    "sections": [
      [
        "What has been delivered",
        "The Ministry of Justice announced on 30 December that 97 rapid-deployment cell places have been added to HMP Leyhill. The Gloucestershire prison is marking 80 years since it opened in 1946. The department said that the additional accommodation is part of its prison-capacity programme."
      ],
      [
        "How the expansion fits into national plans",
        "The department says more than 3,600 additional places have been delivered nationally since July 2024. Its stated ambition is to provide 14,000 additional places by 2031. Other projects are under way in Devon and Wiltshire, according to the announcement. The 2031 number is a target rather than completed capacity."
      ],
      [
        "Beyond extra accommodation",
        "According to the Ministry of Justice, three serving prisoners took part in the construction work at Leyhill through temporary-release arrangements, gaining practical experience. The governor described employment skills and preparation for release as part of the prison’s work. Adding accommodation is a capacity measure; the release does not establish that the new places alone will reduce crime."
      ]
    ],
    "sources": [
      [
        "Ministry of Justice: official release, 30 December",
        "https://www.gov.uk/government/news/100-places-added-to-south-west-prison-to-keep-streets-safe"
      ]
    ],
    "note": "Original, attributed reporting from the official announcement. The number is 97 places, not 100 completed places; quoted policy objectives are distinguished from verified delivery."
  }
]''')
WEATHER_PATH='stories/uk-new-year-weather-snow-ice-rain-december-2026.html'
COLD_URL='https://www.gov.uk/government/news/ukhsa-issues-first-cold-health-alert-of-winter-202627'

def redirect(site,path,target):
    # Keep any previously indexed automated URL usable via an explicit canonical link.
    # Avoid timed navigations while responsive checks or assistive technology read the page.
    if path==target or not re.fullmatch(r'stories/[a-z0-9-]+\.html',path or ''):
        return
    if not (site/path).is_file():
        return
    canonical=escape(morning.news.BASE+target,quote=True)
    relative=escape(target.split('/')[-1],quote=True)
    body=f'<div class="article-shell container"><h1>Report updated</h1><p>Read the <a href="{relative}">updated UK Live Brief report</a>.</p></div>'
    page=morning.news.template("Report updated","This story has been consolidated into our updated report.",body,canonical=morning.news.BASE+target,indexable=False)
    (site/path).write_text(page,encoding='utf-8')

def publish(site=SITE):
    feed=site/'data/news.json'; data=json.loads(feed.read_text(encoding='utf-8'))
    rows=[morning.row_for(s,site) for s in STORIES]
    if site==SITE:
        try: from .feature_news_20261226 import cache_edition_photos
        except ImportError: from feature_news_20261226 import cache_edition_photos
        cache_edition_photos(rows)
    targets={r['url'].rstrip('/'):r['article_path'] for r in rows}
    if (site/WEATHER_PATH).is_file():
        targets[COLD_URL.rstrip('/')]=WEATHER_PATH
    paths={r['article_path'] for r in rows}
    redundant=set()
    for old in data.get('items',[]):
        path=old.get('article_path')
        target=targets.get(str(old.get('url','')).rstrip('/'))
        old_title=str(old.get('title','')).lower()
        old_date=str(old.get('published_at',''))[:10]
        if old_date in ('2026-12-29','2026-12-30'):
            if 'strangford' in old_title and ('fire' in old_title or 'arson' in old_title):
                target='stories/strangford-suspected-arson-police-appeal-december-2026.html'
            elif 'leverington' in old_title and ('fire' in old_title or 'blaze' in old_title):
                target='stories/leverington-building-fire-cambridgeshire-december-2026.html'
        if target and path and path!=target:
            redirect(site,path,target)
            redundant.add(path)
    for s,r in zip(STORIES,rows):
        dest=site/r['article_path'];dest.parent.mkdir(parents=True,exist_ok=True)
        h=morning.article(s,r).replace('29 DECEMBER 2026</span>','30 DECEMBER 2026</span>').replace('editorial desk · 29 December 2026','editorial desk · 30 December 2026')
        if s['category'] in ('Entertainment','Business'):
            h=h.replace('› <a href="../categories/uk-news.html">', '› <a href="../categories/'+s['category'].lower()+'.html">', 1).replace('Official sources and verification','Sources and verification')
        dest.write_text(h,encoding='utf-8')
    data['items']=sorted(rows,key=lambda r:r['published_at'],reverse=True)+[r for r in data.get('items',[]) if r.get('article_path') not in paths and r.get('article_path') not in redundant and str(r.get('url','')).rstrip('/') not in targets]
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    sm=site/'sitemap.xml';xml=sm.read_text(encoding='utf-8')
    for path in redundant:
        url=escape(morning.news.BASE+path)
        xml=re.sub(r'<url>\s*<loc>'+re.escape(url)+r'</loc>.*?</url>','',xml,flags=re.S)
    for r in rows:
        u=morning.news.BASE+r['article_path']
        if u not in xml:xml=xml.replace('</urlset>','<url><loc>'+escape(u)+'</loc></url>\n</urlset>',1)
    sm.write_text(xml,encoding='utf-8')
    panels=[
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','news-desk-30-dec','30 December news desk',rows),
        ('categories/business.html','../','<section class="container category-results"','business-30-dec','Business · 30 December',[r for r in rows if r['category']=='Business']),
        ('categories/entertainment.html','../','<section class="container category-results"','entertainment-30-dec','Entertainment · 30 December',[r for r in rows if r['category']=='Entertainment']),
        ('categories/uk-news.html','../','<section class="container category-results"','uk-news-30-dec','UK news · 30 December',[r for r in rows if r['category']=='UK News'])]
    for filename,prefix,marker,ident,title,selected in panels:
        p=site/filename
        if not p.exists():continue
        h=p.read_text(encoding='utf-8')
        if redundant:
            h=re.sub(r'<article class="category-row[^"]*">.*?</article>',lambda m:'' if any(prefix+path in m.group(0) for path in redundant) else m.group(0),h,flags=re.S)
        if marker in h and 'id="'+ident+'"' not in h:
            panel=morning.panel(selected,prefix,ident,title).replace('object-fit:cover;','object-fit:contain;background:#10161f;')
            h=h.replace(marker,panel+'\n'+marker,1)
        p.write_text(h,encoding='utf-8')
    print('Published six original news-desk reports and consolidated duplicate official listings.')
if __name__=='__main__':publish()

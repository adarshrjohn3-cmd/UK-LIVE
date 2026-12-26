"""Original source-checked reporting published 26 December 2026.
Permanent update to the existing Carrickfergus story; no third-party photos
unless they are in the reviewed photo register. All facts are attributed.
"""
import json
import re
from pathlib import Path
from html import escape
try:
    from . import build_articles as news
    from .photo_rights import registered_photo
except ImportError:
    import build_articles as news
    from photo_rights import registered_photo

SITE = Path(__file__).resolve().parents[1] / "site"
STAMP = "2026-12-26T06:50:10Z"
DATE = "26 December 2026"
STORIES = json.loads(r'''[
  {
    "slug": "carrickfergus-fatal-road-collision-december-2026",
    "title": "James McDowell named after fatal Carrickfergus collision",
    "abstract": "Police have named James McDowell, 63, from Ballycarry, who died after a single-vehicle collision outside Carrickfergus.",
    "url": "https://www.psni.police.uk/latest-news/police-confirm-name-man-who-died-carrickfergus-collision",
    "publisher": "Police Service of Northern Ireland",
    "released": "24 December 2026",
    "region": "Northern Ireland",
    "published": "2026-12-23T20:29:00Z",
    "paragraphs": [
      "Police have named the man who died following a road collision outside Carrickfergus on 22 December as James McDowell, aged 63, from the Ballycarry area.",
      "The Police Service of Northern Ireland said the single-vehicle collision occurred in the Killyglass Road area at about 2.50pm. Emergency services attended, but Mr McDowell died in hospital from his injuries. The police had previously confirmed that he was a back-seat passenger.",
      "The Collision Investigation Unit is seeking witnesses and relevant recordings. Anyone who can help can call 101 or submit information using the PSNI witness appeal form, quoting reference 1002 22/12/26. Crimestoppers can also be contacted anonymously on 0800 555 111."
    ],
    "links": [
      [
        "PSNI witness appeal form",
        "https://reporting.psni.police.uk/appeals"
      ],
      [
        "Initial police statement, 23 December",
        "https://www.psni.police.uk/latest-news/man-aged-60s-sadly-dies-following-carrickfergus-collision"
      ]
    ],
    "photo": "Liberty_Road,_Carrickfergus_-_geograph.org.uk_-_1730059.jpg",
    "caption": "Archive view of Liberty Road, Carrickfergus, taken in 2010. This is a different road, not the collision scene."
  },
  {
    "slug": "met-kidnap-gang-sentencing-december-2026",
    "title": "Five men jailed for more than 30 years in kidnapping case",
    "abstract": "Five men received a combined 31 years in prison after a Metropolitan Police investigation into a kidnapping in 2024.",
    "url": "https://news.met.police.uk/news/kidnap-gang-jailed-for-more-than-30-years-516530",
    "publisher": "Metropolitan Police",
    "released": "23 December 2026",
    "region": "London and East Midlands",
    "paragraphs": [
      "Five men were sentenced at Inner London Crown Court on 22 December after a man was kidnapped near Waterloo in May 2024 and held against his will in Derby. The Metropolitan Police announced the sentences the following day.",
      "Police said the man was held for three days before officers rescued him. The case arose from a dispute over what the men believed was a drug transaction. Investigators said the victim's family had been asked for money.",
      "Four defendants were convicted of conspiracy to kidnap and conspiracy to commit false imprisonment on 14 December. A fifth had pleaded guilty. The Met reported a combined sentence of 31 years. The case was investigated by the Flying Squad with support from other police forces."
    ],
    "photo": "Royal_Courts_of_Justice_exterior_-_05.jpg",
    "caption": "Archive exterior of the Royal Courts of Justice in London; this is not Inner London Crown Court or a photograph of the case."
  },
  {
    "slug": "croydon-fatal-collision-shakera-donegan-december-2026",
    "title": "Shakera Donegan named in fatal Croydon collision appeal",
    "abstract": "Detectives have renewed an appeal after a 32-year-old woman died following a collision in Croydon on 21 December.",
    "url": "https://news.met.police.uk/news/victim-named-in-croydon-fatal-collision-as-detectives-renew-appeal-516536",
    "publisher": "Metropolitan Police",
    "released": "24 December 2026",
    "region": "London",
    "paragraphs": [
      "Police have named Shakera Donegan, 32, from Croydon as the pedestrian who died after a collision involving a car on 21 December. Emergency services attended the junction of Clyde Road and Lower Addiscombe Road; she died in hospital later that evening.",
      "The Metropolitan Police said the driver did not remain at the scene. Detectives said in their 24 December update that they wished to speak to a man in connection with their investigation. This is an appeal for information, not a finding of responsibility.",
      "Anyone with relevant information can contact the police on 101, quoting CAD 5690/21DEC26. The official appeal contains details of the person officers wish to speak to. Specialist officers are supporting Ms Donegan's family."
    ]
  },
  {
    "slug": "psni-christmas-home-security-december-2026",
    "title": "PSNI urges households to secure homes over the festive period",
    "abstract": "Police say more than a quarter of properties entered illegally had been left unsecured and are encouraging residents to check home security.",
    "url": "https://www.psni.police.uk/latest-news/reminder-keep-your-home-protected-christmas",
    "publisher": "Police Service of Northern Ireland",
    "released": "24 December 2026",
    "region": "Northern Ireland",
    "paragraphs": [
      "The Police Service of Northern Ireland has issued a festive-season home security reminder. According to statistics cited in its Christmas Eve release, more than one in four properties entered illegally had not been secured. The release did not specify the reporting period for the figure.",
      "Police encourage householders to check doors, windows, garages and sheds before leaving, keep valuables out of sight and consider using lights on timers when the property is empty. They also recommend checking callers before opening the door.",
      "Superintendent Yvonne McManus encouraged people to share practical safety advice with relatives and neighbours, particularly those who may benefit from help. Suspicious activity can be reported to police on 101, or 999 in an emergency."
    ],
    "links": [
      [
        "PSNI home security guidance",
        "https://www.psni.police.uk/safety-and-support/keeping-safe/protecting-your-home"
      ]
    ]
  },
  {
    "slug": "bromley-beckenham-police-car-fatal-collision-december-2026",
    "title": "IOPC investigation begins after fatal Beckenham collision involving police car",
    "abstract": "An 18-year-old pedestrian died following a collision involving a police vehicle on Hayes Lane in Beckenham, the Met said.",
    "url": "https://news.met.police.uk/news/independent-investigation-launched-following-fatal-collision-516537",
    "publisher": "Metropolitan Police",
    "released": "24 December 2026",
    "region": "London",
    "paragraphs": [
      "The Independent Office for Police Conduct (IOPC) has begun an investigation after an 18-year-old man died in a collision involving a police car in Beckenham on 23 December.",
      "The Metropolitan Police said two marked vehicles were responding to an emergency when one was involved in a collision with a pedestrian on Hayes Lane. Officers and ambulance staff provided treatment, but the young man died at the scene. His family has been informed.",
      "The force referred the incident to the IOPC through its professional standards directorate. The driver of the police vehicle was taken to hospital and did not sustain serious injuries, according to the Met. The circumstances remain subject to independent investigation; no conclusion about fault has been announced."
    ]
  },
  {
    "slug": "greenwich-archie-cruxton-murder-investigation-december-2026",
    "title": "Police announce arrest in investigation into death of Greenwich teenager",
    "abstract": "The Metropolitan Police named 17-year-old Archie Cruxton and said a 19-year-old man had been arrested on suspicion of murder.",
    "url": "https://news.met.police.uk/news/arrest-made-in-greenwich-murder-investigation-516538",
    "publisher": "Metropolitan Police",
    "released": "24 December 2026",
    "region": "London",
    "paragraphs": [
      "Detectives investigating the death of a teenager in Greenwich announced an arrest on 24 December. Police identified the teenager as Archie Cruxton, aged 17.",
      "Officers and ambulance staff had attended the Yorkshire Grey roundabout on Eltham Road on 22 December after a report of a road collision. Archie was found with stab wounds and died at the scene. His family is receiving specialist police support.",
      "The Met said a 19-year-old man was arrested on suspicion of murder on Christmas Eve. An arrest is not a finding of guilt, and this report makes no allegation beyond the official police statement.",
      "Detectives have requested information from witnesses. The public can contact police on 101 with reference CAD162/22DEC, or Crimestoppers anonymously on 0800 555 111."
    ]
  },
  {
    "slug": "dunmurry-house-fire-december-2026",
    "title": "One person taken to hospital after Dunmurry house fire",
    "abstract": "Police and other emergency services attended a house fire in the Glasvey Crescent area on Christmas Eve.",
    "url": "https://www.psni.police.uk/latest-news/police-scene-dunmurry-house-fire",
    "publisher": "Police Service of Northern Ireland",
    "released": "24 December 2026",
    "region": "Northern Ireland",
    "paragraphs": [
      "Emergency services responded to a house fire in the Glasvey Crescent area of Dunmurry on Thursday, 24 December, the Police Service of Northern Ireland said.",
      "One person was taken to hospital for treatment. Police said no other person was inside the property when the fire occurred. The release did not give further details about the person's condition.",
      "Enquiries into the circumstances were ongoing at the time of the police statement. No cause was announced."
    ]
  },
  {
    "slug": "clint-eastwood-dies-aged-96-december-2026",
    "title": "Clint Eastwood, Hollywood actor and director, dies aged 96",
    "abstract": "The Oscar-winning filmmaker and actor died on 22 December in California, his family spokesperson confirmed to news agencies.",
    "url": "https://www.reuters.com/business/media-telecom/clint-eastwood-famed-tough-guy-actor-oscar-winning-director-dies-96-2026-12-23/",
    "publisher": "Reuters and Associated Press",
    "released": "23 December 2026",
    "region": "Entertainment",
    "category": "Entertainment",
    "paragraphs": [
      "Clint Eastwood, whose career encompassed Westerns, crime films and award-winning work behind the camera, has died at the age of 96. Reuters and the Associated Press reported that his family spokesperson confirmed he died of natural causes at his ranch in Carmel, California, on 22 December.",
      "Born in San Francisco in 1930, Eastwood established himself internationally in the 1960s Westerns directed by Sergio Leone, and later played police inspector Harry Callahan in Dirty Harry. His career developed beyond acting into producing and directing.",
      "His directing work received major Academy Award recognition for Unforgiven and Million Dollar Baby. He continued making films into his nineties, directing Juror No. 2 in 2024.",
      "For audiences and filmmakers, Eastwood leaves a body of work spanning several generations of American cinema."
    ],
    "links": [
      [
        "Associated Press obituary",
        "https://apnews.com/article/71c7109f48464406a64c1347ecdfbb63"
      ]
    ],
    "photo": "Clint_Eastwood_at_2010_New_York_Film_Festival.jpg",
    "caption": "Archive portrait of Clint Eastwood at the New York Film Festival, as identified by Wikimedia Commons. Cropped from the original group photograph."
  }
]''')
OLD_CARRICK = "https://www.psni.police.uk/latest-news/man-aged-60s-sadly-dies-following-carrickfergus-collision"

def row_for(s):
    row = dict(title=s["title"], category=s.get("category","UK News"), source="UK Live Brief",
               url=s["url"], article_path="stories/"+s["slug"]+".html",
               published_at=s.get("published",STAMP), date_modified=STAMP,
               abstract=s["abstract"], brief=s["abstract"], editorial_ready=True,
               kind="Original source-checked news", region=s["region"])
    if "photo" in s:
        row.update(registered_photo(s["photo"]))
    return row

def article(s,row):
    e=escape
    canonical=news.BASE+row["article_path"]
    cat=row["category"]
    category_path="entertainment" if cat=="Entertainment" else "uk-news"
    image=news.photo_html(row) if row.get('image_url') else ''
    if image:
        image=image.replace("<figcaption>","<figcaption>"+e(s["caption"])+" ",1)
    publication="Originally published 23 December 2026 · Updated "+DATE if s.get("published") else "Published "+DATE
    body=('<div class="article-shell container"><nav class="story-breadcrumb"><a href="../">Home</a> › '
          '<a href="../categories/'+category_path+'.html">'+e(cat)+'</a> › '+e(s["region"])+'</nav>'
          '<header class="article-header"><div class="article-meta"><span>'+e(s["region"].upper())+
          '</span><span>'+DATE.upper()+'</span></div><h1>'+e(row["title"])+'</h1><p class="article-deck">'+e(row["abstract"])+
          '</p><p class="article-byline">UK Live Brief editorial desk · '+publication+'</p></header>'+image+
          '<div class="article-layout"><div class="article-body">'+''.join('<p>'+e(p)+'</p>' for p in s["paragraphs"])+
          '<section class="article-source-citation"><h2>Sources</h2><p>'+e(s["publisher"])+
          ' · published '+e(s["released"])+'. Independently written by UK Live Brief.</p><p><a href="'+e(row["url"],quote=True)+
          '" rel="noopener noreferrer">Read the source report ↗</a></p>'+
          ''.join('<p><a href="'+e(url,quote=True)+'" rel="noopener noreferrer">'+e(label)+' ↗</a></p>' for label,url in s.get("links",[]))+
          '</section><p>For corrections, please <a href="../contact.html">contact the newsroom</a>.</p></div></div></div>')
    schema={"@context":"https://schema.org","@type":"NewsArticle","headline":row["title"],"description":row["abstract"],
            "datePublished":row["published_at"],"dateModified":STAMP,"mainEntityOfPage":canonical,"isBasedOn":row["url"],
            "author":{"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"}}
    if row.get("image_url"):
        schema["image"]=row["image_url"]
    return news.template(row["title"],row["abstract"],body,canonical=canonical,social_image=row.get("image_url"),article_schema=schema)

def panel(rows,prefix,ident,label):
    return ('<section class="container holiday-edition newspaper-desks" id="'+ident+'" aria-label="'+escape(label)+'">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">26 DECEMBER 2026 / REPORTING DESK</span>'
            '<h2>'+escape(label)+'<em>.</em></h2></div></div><div class="newspaper-desks__grid">'+
            ''.join('<article class="newspaper-desks__card"><h3><a href="'+prefix+escape(row["article_path"])+
                    '">'+escape(row["title"])+'</a></h3><p>'+escape(row["abstract"])+'</p><p><a href="'+
                    prefix+escape(row["article_path"])+'">READ REPORT ↗</a></p></article>' for row in rows)+
            '</div></section>')

def publish(site=SITE):
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    rows=[row_for(s) for s in STORIES]
    paths={r["article_path"] for r in rows}
    urls={r["url"].rstrip("/") for r in rows}|{OLD_CARRICK}
    data["items"]=rows+[r for r in data.get("items",[]) if r.get("article_path") not in paths and
                       str(r.get("url","")).rstrip("/") not in urls]
    for s,row in zip(STORIES,rows):
        dest=site/row["article_path"]
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(article(s,row),encoding="utf-8")
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sitemap=site/"sitemap.xml"
    xml=sitemap.read_text(encoding="utf-8")
    for row in rows:
        url=news.BASE+row["article_path"]
        if url not in xml:
            xml=xml.replace("</urlset>","<url><loc>"+escape(url)+"</loc></url>\n</urlset>",1)
    sitemap.write_text(xml,encoding="utf-8")
    for path,prefix,marker,selected,ident,label in (
        (site/"index.html","","<section class=\"container newspaper-desks\" id=\"news-desks\"",rows[1:],"dec26-news-desk","Latest reports"),
        (site/"categories/uk-news.html","../","<section class=\"container category-results\"",[r for r in rows[1:] if r["category"]=="UK News"],"dec26-uk-news-desk","UK news reports"),
        (site/"categories/entertainment.html","../","<section class=\"container category-results\"",[r for r in rows if r["category"]=="Entertainment"],"dec26-entertainment-desk","Entertainment reports"),
    ):
        html=path.read_text(encoding="utf-8")
        # The earlier panel still links to the same stable Carrickfergus article;
        # update its on-page headline/deck, instead of adding a duplicate card.
        html=html.replace("Man dies after collision near Carrickfergus",escape(rows[0]["title"]))
        html=html.replace("Police in Northern Ireland are appealing for witnesses after a passenger in his 60s died following a single-vehicle collision.",escape(rows[0]["abstract"]))
        if 'id="'+ident+'"' not in html:
            if marker not in html:
                raise RuntimeError("Could not find edition marker in "+str(path))
            html=html.replace(marker,panel(selected,prefix,ident,label)+"\n"+marker,1)
        path.write_text(html,encoding="utf-8")
    print("Published 7 original reports and updated existing Carrickfergus article.")

if __name__ == "__main__":
    publish()

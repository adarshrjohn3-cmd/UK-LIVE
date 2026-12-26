"""Original source-checked reporting published 26 December 2026.
Permanent update to the existing Carrickfergus story; no third-party photos
unless they are in the reviewed photo register. All facts are attributed.
"""
import json
import re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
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
MODIFIED = "2026-12-26"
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
      "James McDowell, a 63-year-old man from the Ballycarry area, has been identified by the Police Service of Northern Ireland as the person who died following a road collision outside Carrickfergus two days before Christmas.",
      "Police said they received a report of a single-vehicle collision in the Killyglass Road area at approximately 2.50pm on Tuesday, 22 December. Mr McDowell, who was travelling as a rear-seat passenger, was taken to hospital after emergency services responded. He subsequently died from his injuries.",
      "The PSNI initially announced the death on 23 December without naming the man. On Christmas Eve the force confirmed his identity. The Collision Investigation Unit is continuing its enquiries; the police statements do not establish what caused the collision.",
      "Investigators want to hear from people who witnessed the collision or were travelling in the area and may have recordings that could help establish what happened. Drivers with relevant dashcam footage are being asked to make it available to officers.",
      "Anyone with information can contact police on 101, quoting reference 1002 22/12/26, or submit material through the PSNI's online witness appeal form. Information can also be passed anonymously to Crimestoppers on 0800 555 111."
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
    "caption": "Archive view of Liberty Road, Carrickfergus, taken in 2010. This is a different road, not the collision scene.",
    "subheads": {
      "2": "Police update and continuing enquiry",
      "3": "How witnesses can assist"
    }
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
      "Five men have been jailed for a combined 31 years following a Metropolitan Police investigation into the kidnapping and false imprisonment of a man in 2024. Sentences were handed down at Inner London Crown Court on 22 December 2026.",
      "The Met said the victim was taken near Waterloo on 29 May 2024 and held against his will in Derby for three days. Investigators said the men believed he was connected to a drug-related dispute and a £57,000 ransom was demanded from his family. Police rescued him on 1 June.",
      "The Flying Squad's investigation drew on evidence including CCTV footage, telephone records and forensic work, alongside assistance from other police forces. Four defendants were convicted on 14 December of conspiracy to kidnap and conspiracy to commit false imprisonment. The fifth had previously admitted the offences.",
      "Przemyslaw Wojcik was sentenced to six years and four months. Photis Ioannou, Elindijon Bokciu and Andrezej Mnich were each sentenced to six years. Rilian Pashkaj received six years and eight months.",
      "Detective Chief Inspector Laura Hillier, who spoke on behalf of the Met following the sentencing, acknowledged the severe impact on the victim and his family and the work of the officers involved. The 23 December police statement confirmed the outcome of the prosecution."
    ],
    "photo": "Inner_London_Crown_Court_-_geograph.org.uk_-_3117455.jpg",
    "caption": "Archive photograph of Inner London Crown Court, where the sentences were handed down. Taken in 2012; not a photograph of the hearing.",
    "subheads": {
      "1": "The investigation",
      "3": "Sentences handed down"
    }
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
      "Detectives investigating a fatal road collision in Croydon have named the woman who died as 32-year-old Shakera Donegan. The Metropolitan Police renewed its appeal for witnesses and information on Christmas Eve.",
      "Officers were called at approximately 7.08pm on Monday, 21 December, following a report of a collision involving a car and a pedestrian at the junction of Clyde Road and Lower Addiscombe Road. London Ambulance Service attended and Ms Donegan was taken to hospital, where she died later that evening.",
      "According to the Met, the driver of the car did not stop at the scene. Detective Inspector Glen Mera said enquiries were continuing, including examination of CCTV and information supplied by witnesses. The force identified a man whom detectives wish to speak with; an appeal of this kind is not a determination that a person committed an offence.",
      "Ms Donegan was from Croydon. Her family paid tribute to her in the police release and asked anyone who knew anything about the collision to come forward. Specialist officers are providing support to the family.",
      "Police want to hear from witnesses and anyone with relevant footage or information. People who can assist should call 101 and quote CAD 5690/21DEC26. The official Metropolitan Police appeal, linked below, contains the latest details published by the force at the time of its 24 December update."
    ],
    "subheads": {
      "2": "Detectives renew appeal",
      "3": "Family tribute and witness information"
    },
    "photo": "Lower_Addiscombe_Road,_Croydon_-_geograph.org.uk_-_1347219.jpg",
    "caption": "Lower Addiscombe Road, Croydon, photographed in 2009 near the tram crossing. Archive location illustration, not the collision scene."
  },
  {
    "slug": "psni-christmas-home-security-december-2026",
    "title": "PSNI Christmas security warning: more than one in four illegally entered properties were unsecured",
    "abstract": "Police in Northern Ireland are urging households to check locks, conceal valuables and look out for older relatives and neighbours during the festive period.",
    "url": "https://www.psni.police.uk/latest-news/reminder-keep-your-home-protected-christmas",
    "publisher": "Police Service of Northern Ireland",
    "released": "24 December 2026",
    "region": "Northern Ireland",
    "paragraphs": [
      "The Police Service of Northern Ireland has urged households to review their home security over Christmas after highlighting a preventable weakness in properties that have been entered illegally. The force says more than a quarter of those properties had been left unsecured.",
      "In its Christmas Eve warning, the PSNI did not give the number of incidents underlying the statistic or specify the period it covered. The figure therefore should not be read as a measure of how common burglary is across all households in Northern Ireland.",
      "Before going out or going to bed, police recommend checking that windows and external doors are properly locked, including those belonging to garages and other outbuildings. Ladders and equipment that could be used to gain access should be secured. Keep presents, valuables and cash away from sight and avoid leaving keys where they are easily visible or accessible from outside.",
      "Lighting can help a property appear occupied when residents are away. The PSNI suggests using timer switches and marking valuable possessions with identifying details. Its wider security guidance also advises residents to use an alarm where fitted and to maintain a safe means of escape in case of fire.",
      "Superintendent Yvonne McManus, the PSNI's champion for older people, encouraged households to share the advice with relatives and neighbours. People can help by checking that someone who may need support is able to secure their home and by encouraging residents to establish who is at the door before allowing an unfamiliar caller inside.",
      "Report suspicious activity to the police on 101. If there is an immediate threat to life or a crime is in progress, dial 999. The force's home security guidance, linked below, contains additional recommendations."
    ],
    "links": [
      [
        "PSNI home security guidance",
        "https://www.psni.police.uk/safety-and-support/keeping-safe/protecting-your-home"
      ]
    ],
    "subheads": {
      "2": "Practical steps to secure your home",
      "4": "Look out for relatives and neighbours"
    },
    "photo": "Close-up_of_the_key_with_house_keychain.jpg",
    "photo_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/74/Close-up_of_the_key_with_house_keychain.jpg/1280px-Close-up_of_the_key_with_house_keychain.jpg",
    "caption": "An illustrative photograph of a house key and lock. It does not depict a burglary or a specific affected property."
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
      "The Independent Office for Police Conduct (IOPC) has launched an investigation after an 18-year-old pedestrian died in a collision involving a marked Metropolitan Police vehicle on Hayes Lane in Beckenham on 23 December.",
      "The Met said the incident occurred at approximately 6.06pm while two marked police vehicles were responding to an emergency. One of the vehicles was involved in a collision with the pedestrian. Officers gave first aid and London Ambulance Service attended, but the man died at the scene. His next of kin have been informed.",
      "The officer driving the vehicle was taken to hospital. According to the force's Christmas Eve statement, that officer did not sustain serious injuries.",
      "The Metropolitan Police's Directorate of Professional Standards referred the incident to the independent watchdog. Superintendent Barrie Capper said the force would co-operate fully with the investigation.",
      "The inquiry concerns the circumstances of a fatal incident involving police. The Met's statement did not announce the cause of the collision or a finding of fault. This report reflects the information released on 24 December; the independent investigation remains ongoing at the time of that statement."
    ],
    "subheads": {
      "3": "Independent police investigation"
    },
    "photo": "Hayes_Lane,_Beckenham,_Kent_-_geograph.org.uk_-_1234568.jpg",
    "caption": "Archive view of Hayes Lane in Beckenham, photographed in 2009. This is not a photograph of the collision or the police vehicles involved."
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
      "The Metropolitan Police has named the teenager who died in Greenwich on 22 December as Archie Cruxton, aged 17. Detectives announced on Christmas Eve that a 19-year-old man had been arrested on suspicion of murder.",
      "Police said officers were called at around 12.35am on Tuesday, 22 December, to a report of a road collision near the Yorkshire Grey roundabout on Eltham Road, SE12. Officers and London Ambulance Service attended. Archie was found with stab wounds and died at the scene despite efforts to help him.",
      "His family has been informed and specialist officers are supporting them. The investigation into the circumstances of his death is continuing.",
      "The Met said the arrested man remained in custody when the 24 December statement was issued. No charge or court finding was announced in that update. An arrest on suspicion of an offence does not establish guilt.",
      "Detectives are seeking information from anyone who can assist the investigation. Witnesses and people with relevant information are asked to call 101, quoting CAD162/22DEC. Those who prefer to remain anonymous can contact Crimestoppers on 0800 555 111."
    ],
    "subheads": {
      "3": "Arrest and appeal for information"
    },
    "photo": "Traffic_on_Romney_Road_in_Greenwich,_London.jpg",
    "caption": "Archive street scene on Romney Road, Greenwich. It is a different location from Eltham Road and does not show the reported incident or anyone connected to it."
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
      "One person was taken to hospital after emergency services responded to a house fire in Dunmurry on the afternoon of Christmas Eve, the Police Service of Northern Ireland has confirmed.",
      "Police attended the Glasvey Crescent area on Thursday, 24 December, alongside other emergency services. In its statement, the force said no one else was inside the property at the time of the fire.",
      "The PSNI said enquiries were continuing. It did not disclose the injured person's age or condition, the cause of the fire or the extent of damage. There is no confirmed basis in the release to attribute the incident to any particular cause.",
      "Separately, the Northern Ireland Fire & Rescue Service offers general guidance on reducing fire risk at home. Residents are encouraged to have a smoke alarm on every floor, test alarms each week, check for obvious hazards and plan an escape route that household members know. The service also offers an online home fire safety check, with home visits available to people identified as being more at risk.",
      "If a fire breaks out, get outside, stay outside and call 999. These are general safety recommendations, not a statement about the cause of the Dunmurry fire."
    ],
    "subheads": {
      "3": "General home fire safety advice"
    },
    "links": [
      [
        "Northern Ireland Fire & Rescue Service: home fire safety",
        "https://www.nifrs.org/home/staying-safe/community-safety/home-fire-safety/"
      ]
    ],
    "photo": "FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_(50615352046).jpg",
    "photo_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/29/FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_%2850615352046%29.jpg/1280px-FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_%2850615352046%29.jpg",
    "caption": "A Northern Ireland Fire & Rescue Service appliance in Belfast in May 2015. Archive photograph of a different call-out, unrelated to the Dunmurry fire."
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
      "Clint Eastwood, the Hollywood actor and filmmaker whose career stretched from television Westerns to Oscar-winning films, has died at the age of 96. Reuters and the Associated Press reported that a family spokesperson confirmed he died of natural causes at his ranch in Carmel, California, on 22 December.",
      "Born in San Francisco in 1930, Eastwood became internationally recognised in the 1960s through the Westerns of Italian director Sergio Leone. His role as Harry Callahan in Dirty Harry made him closely associated with the crime films of the following decade.",
      "Eastwood subsequently developed a second career as a director and producer, often working both in front of and behind the camera. Unforgiven and Million Dollar Baby were among his most celebrated projects, each winning Academy Awards for both best picture and directing.",
      "His directing career continued long after the period in which he became a star of Westerns and police dramas. In 2024 he directed Juror No. 2, a courtroom film, while in his nineties.",
      "Eastwood's body of work spans different eras of American filmmaking, from Hollywood's post-war television industry to the international Western and contemporary drama. His career as both an actor and a director made him a distinctive figure in the history of film."
    ],
    "links": [
      [
        "Associated Press obituary",
        "https://apnews.com/article/71c7109f48464406a64c1347ecdfbb63"
      ]
    ],
    "photo": "Clint_Eastwood_at_2010_New_York_Film_Festival.jpg",
    "caption": "Archive portrait of Clint Eastwood at the New York Film Festival, as identified by Wikimedia Commons. An archive portrait, as identified by the original file page.",
    "subheads": {
      "1": "From Westerns to Hollywood stardom",
      "2": "Academy Award-winning filmmaking"
    }
  }
]''')
OLD_CARRICK = "https://www.psni.police.uk/latest-news/man-aged-60s-sadly-dies-following-carrickfergus-collision"

def row_for(s):
    row = dict(title=s["title"], category=s.get("category","UK News"), source="UK Live Brief",
               url=s["url"], article_path="stories/"+s["slug"]+".html",
               published_at=s.get("published",STAMP), date_modified=MODIFIED,
               abstract=s["abstract"], brief=s["abstract"], editorial_ready=True,
               kind="Original source-checked news", region=s["region"])
    if "photo" in s:
        row.update(registered_photo(s["photo"], s.get("photo_url")))
        row["editorial_photo_caption"] = s["caption"]
    return row

def article(s,row):
    e=escape
    canonical=news.BASE+row["article_path"]
    cat=row["category"]
    category_path="entertainment" if cat=="Entertainment" else "uk-news"
    image=news.photo_html(row) if row.get('image_url') else ''
    if image:
        image=image.replace("<figcaption>","<figcaption>"+e(s["caption"])+" ",1)
        image=re.sub(r' alt="[^"]*"', ' alt="'+e(s["caption"],quote=True)+'"', image, count=1)
    publication="Originally published 23 December 2026 · Updated "+DATE if s.get("published") else "Published "+DATE
    body=('<div class="article-shell container"><nav class="story-breadcrumb"><a href="../">Home</a> › '
          '<a href="../categories/'+category_path+'.html">'+e(cat)+'</a> › '+e(s["region"])+'</nav>'
          '<header class="article-header"><div class="article-meta"><span>'+e(s["region"].upper())+
          '</span><span>'+DATE.upper()+'</span></div><h1>'+e(row["title"])+'</h1><p class="article-deck">'+e(row["abstract"])+
          '</p><p class="article-byline">UK Live Brief editorial desk · '+publication+'</p></header>'+image+
          '<div class="article-layout"><div class="article-body">'+''.join(('<h2>'+e(s['subheads'][str(i)])+'</h2>' if str(i) in s.get('subheads',{}) else '')+'<p>'+e(p)+'</p>' for i,p in enumerate(s['paragraphs']))+
          '<section class="article-source-citation"><h2>Sources</h2><p>'+e(s["publisher"])+
          ' · published '+e(s["released"])+'. Independently written by UK Live Brief.</p><p><a href="'+e(row["url"],quote=True)+
          '" rel="noopener noreferrer">Read the source report ↗</a></p>'+
          ''.join('<p><a href="'+e(url,quote=True)+'" rel="noopener noreferrer">'+e(label)+' ↗</a></p>' for label,url in s.get("links",[]))+
          '</section><p>For corrections, please <a href="../contact.html">contact the newsroom</a>.</p></div></div></div>')
    schema={"@context":"https://schema.org","@type":"NewsArticle","headline":row["title"],"description":row["abstract"],
            "datePublished":row["published_at"],"dateModified":MODIFIED,"mainEntityOfPage":canonical,"isBasedOn":row["url"],
            "author":{"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"}}
    if row.get("image_url"):
        schema["image"]=row["image_url"]
    return news.template(row["title"],row["abstract"],body,canonical=canonical,social_image=row.get("image_url"),article_schema=schema)

def panel(rows,prefix,ident,label):
    return ('<section class="container holiday-edition newspaper-desks" id="'+ident+'" aria-label="'+escape(label)+'">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">26 DECEMBER 2026 / REPORTING DESK</span>'
            '<h2>'+escape(label)+'<em>.</em></h2></div></div><div class="newspaper-desks__grid">'+
            ''.join('<article class="newspaper-desks__card"><a href="'+prefix+escape(row["article_path"])+'" aria-label="'+escape(row["title"],quote=True)+'"><img src="'+escape(news.photo_src(row,prefix),quote=True)+'" alt="'+escape(row.get("editorial_photo_caption","Archive photograph"),quote=True)+'" loading="lazy" style="width:100%;aspect-ratio:16/9;object-fit:cover;display:block;margin-bottom:0.55rem"></a><p style="font-size:0.72rem;line-height:1.35">'+escape(row["image_credit"])+' · <a href="'+escape(row["image_license_url"],quote=True)+'">'+escape(row["image_license"])+'</a> · <a href="'+escape(row["image_source"],quote=True)+'">Archive image – not event evidence</a></p><h3><a href="'+prefix+escape(row["article_path"])+
                    '">'+escape(row["title"])+'</a></h3><p>'+escape(row["abstract"])+'</p><p><a href="'+
                    prefix+escape(row["article_path"])+'">READ REPORT ↗</a></p></article>' for row in rows)+
            '</div></section>')

def cache_edition_photos(rows):
    """Use the site's licence-checked local photo cache; retain the verified Commons URL on failure."""
    try:
        from .cache_news_photos import download_photo, OUT
    except ImportError:
        from cache_news_photos import download_photo, OUT
    OUT.mkdir(parents=True, exist_ok=True)
    def cache_one(row):
        try:
            _, local = download_photo(row["image_url"])
            row["image_local"] = local
        except Exception as exc:
            print("Edition photo cache unavailable; retain verified source:", row["article_path"], str(exc)[:140])
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(cache_one, rows))

def publish(site=SITE):
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    rows=[row_for(s) for s in STORIES]
    if site == SITE:
        cache_edition_photos(rows)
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

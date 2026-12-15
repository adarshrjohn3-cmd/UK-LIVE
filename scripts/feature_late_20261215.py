"""Late edition: independently written, source-attributed news, 15 Dec 2026.
Fixed publication date; subsequent refreshes must not pretend these stories are new.
"""
import json
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
try:
    from . import build_articles as news
    from .photo_enrich import FALLBACK_PHOTOS
    from .cache_news_photos import identifier
except ImportError:
    import build_articles as news
    from photo_enrich import FALLBACK_PHOTOS
    from cache_news_photos import identifier

SITE=Path(__file__).resolve().parents[1]/"site"
DATE="2026-12-15"
STAMP=DATE+"T17:24:00Z"
HOST="https://www.uklivebrief.co.uk/"
STORIES=[
  {
    "slug": "family-courts-domestic-abuse-justice-inquiry-december-2026",
    "category": "Politics",
    "title": "MPs launch family court inquiry focused on domestic abuse and child safety",
    "abstract": "The Commons Justice Committee will examine how family proceedings respond to abuse allegations and whether recent changes have improved protection.",
    "sources": [
      [
        "https://committees.parliament.uk/committee/102/justice-committee/news/219783/justice-committee-launches-new-inquiry-into-family-justice/",
        "Justice Committee announcement, 15 December 2026"
      ]
    ],
    "sections": [
      [
        "A new parliamentary investigation",
        "The cross-party Justice Committee has opened an inquiry into family justice. Its initial work will examine how the courts respond to reported domestic abuse. The committee, chaired by Catherine Atkinson MP, is considering the experiences of survivors and the protection of children."
      ],
      [
        "What the committee will look at",
        "The inquiry covers both proceedings brought by public authorities to safeguard children and disputes between parents or carers. MPs intend to review how courts assess allegations, how evidence is evaluated, and whether representation and court procedures help vulnerable participants take part safely."
      ],
      [
        "Reforms under scrutiny",
        "The committee will consider Child Focused Courts and other reforms, including how children's views are heard and what delays mean for families. An inquiry can lead to recommendations but does not itself change the law or determine an individual case."
      ],
      [
        "What happens next",
        "The scope may expand as the inquiry develops. Follow the committee's published announcements for subsequent evidence sessions, findings and any government response."
      ]
    ]
  },
  {
    "slug": "mhra-approves-new-lung-disease-treatment-december-2026",
    "category": "UK News",
    "title": "UK medicines regulator approves inhaled treatment for lung-related pulmonary hypertension",
    "abstract": "The MHRA grants a marketing authorisation for treprostinil (Atybry) for pulmonary hypertension associated with interstitial lung disease.",
    "sources": [
      [
        "https://www.gov.uk/government/news/treprostinil-atybry-approved-to-treat-pulmonary-hypertension-associated-with-interstitial-lung-disease",
        "MHRA announcement, 15 December 2026"
      ]
    ],
    "sections": [
      [
        "What the regulator approved",
        "The Medicines and Healthcare products Regulatory Agency announced a new treatment authorisation on 15 December. The medicine, inhaled treprostinil, is intended to improve exercise ability in people with pulmonary hypertension linked to interstitial lung disease."
      ],
      [
        "Why the condition matters",
        "Scarring or inflammation of lung tissue may make breathing difficult. Some affected patients also develop elevated pressure in the blood vessels supplying their lungs. Treprostinil acts on those vessels, helping blood circulate more readily."
      ],
      [
        "Approval and access are different",
        "The regulatory decision allows the authorised medicine to be marketed for the specified indication. It does not mean the treatment is immediately available through every NHS service or suitable for all people with lung disease. Prescribing decisions remain with qualified clinicians."
      ],
      [
        "Safety and monitoring",
        "The MHRA says it will continue monitoring the medicine. Reported common adverse effects include headache, cough, dizziness and diarrhoea. Patients should seek advice from their healthcare team before making any treatment changes."
      ]
    ]
  }
]

def make_row(story,site):
    photo=dict(FALLBACK_PHOTOS[story["category"]])
    local="assets/news-photos/"+identifier(photo["image_url"])+".webp"
    if (site/local).is_file():
        photo["image_local"]=local
    return dict(title=story["title"],category=story["category"],source="UK Live Brief",
        url=story["sources"][0][0],article_path="stories/"+story["slug"]+".html",
        published_at=STAMP,abstract=story["abstract"],brief=story["abstract"],
        editorial_ready=True,kind="Original source-checked news",**photo)

def article(story,row):
    e=escape
    category=row["category"]
    href=HOST+row["article_path"]
    body=('<div class="container"><nav class="story-breadcrumb"><a href="../">Home</a> › '
          '<a href="../categories/'+news.TOPICS[category]+'.html">'+e(category)+'</a></nav>'
          '<header class="article-header"><div class="article-meta"><span>'+e(category.upper())+
          '</span><span>15 DECEMBER 2026 · LATE EDITION</span></div><h1>'+e(row["title"])+
          '</h1><p class="article-deck">'+e(row["abstract"])+'</p><p class="article-byline">UK Live Brief editorial desk · 15 December 2026</p></header>'+
          news.photo_html(row)+'<div class="article-layout"><div class="article-body">'+
          ''.join('<h2>'+e(h)+'</h2><p>'+e(p)+'</p>' for h,p in story["sections"])+
          '<h2>Sources and verification</h2><ul>'+
          ''.join('<li><a href="'+e(u,quote=True)+'" target="_blank" rel="noopener noreferrer">'+e(label)+'</a></li>' for u,label in story["sources"])+
          '</ul><p>Source-based reporting, checked on 15 December 2026. For corrections, contact our <a href="../contact.html">newsroom</a>.</p></div></div></div>')
    schema={"@context":"https://schema.org","@type":"NewsArticle","headline":row["title"],
            "description":row["abstract"],"datePublished":STAMP,"dateModified":STAMP,
            "author":{"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"},
            "mainEntityOfPage":href,"image":row["image_url"],"isBasedOn":[u for u,_ in story["sources"]]}
    return news.template(row["title"],row["abstract"],body,canonical=href,social_image=row["image_url"],article_schema=schema)

def cards(rows,prefix):
    return ('<section class="container late-edition newspaper-desks" aria-label="15 December late edition">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">15 DECEMBER 2026 / LATE EDITION</span>'
            '<h2>New <em>headlines.</em></h2></div></div><div class="newspaper-desks__grid">'+
            ''.join('<article class="newspaper-desks__card"><span class="section-kicker">'+escape(r["category"].upper())+
            '</span><h3><a href="'+prefix+escape(r["article_path"],quote=True)+'">'+escape(r["title"])+
            '</a></h3><p>'+escape(r["abstract"])+'</p><p><a href="'+prefix+escape(r["article_path"],quote=True)+'">READ REPORT ↗</a></p></article>' for r in rows)+
            '</div></section>')

def publish(site=SITE):
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    rows=[make_row(s,site) for s in STORIES]
    for story,row in zip(STORIES,rows):
        path=site/row["article_path"]
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(article(story,row),encoding="utf-8")
    paths={r["article_path"] for r in rows}
    sources={r["url"].rstrip("/") for r in rows}
    # Preserve existing article paths in the feed; avoid removing prior reports.
    data["items"]=rows+[r for r in data.get("items",[]) if r.get("article_path") not in paths and str(r.get("url","")).rstrip("/") not in sources]
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sitemap=site/"sitemap.xml"
    xml=sitemap.read_text(encoding="utf-8")
    for row in rows:
        url=HOST+row["article_path"]
        if url not in xml:xml=xml.replace("</urlset>","<url><loc>"+escape(url)+"</loc></url>\n</urlset>",1)
    sitemap.write_text(xml,encoding="utf-8")
    home=site/"index.html"
    # Retain the existing public-interest investigation, but keep the morning
    # edition visible even before JS hydrates. Never duplicate the daily panel.
    html=home.read_text(encoding="utf-8")
    marker='<section class="container evening-edition newspaper-desks"' if 'aria-label="15 December evening edition"' in html else '<section class="container newspaper-desks" id="news-desks"'
    if marker in html and 'aria-label="15 December late edition"' not in html:
        home.write_text(html.replace(marker,cards(rows,"")+"\n"+marker,1),encoding="utf-8")
    for category in sorted({r['category'] for r in rows}):
        path=site/"categories"/(news.TOPICS[category]+".html")
        html=path.read_text(encoding="utf-8")
        marker='<section class="container category-results"'
        if marker in html and 'aria-label="15 December late edition"' not in html:
            path.write_text(html.replace(marker,cards([r for r in rows if r["category"]==category],"../")+"\n"+marker,1),encoding="utf-8")
    print("Late edition published:",len(rows),"original source-checked articles")

if __name__=="__main__":
    publish()

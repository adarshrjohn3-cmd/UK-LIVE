"""Evening edition: independently written, source-attributed news, 15 Dec 2026.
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
STAMP=DATE+"T16:52:00Z"
HOST="https://www.uklivebrief.co.uk/"
STORIES=[
  {
    "slug": "england-taxi-licensing-national-standards-december-2026",
    "category": "UK News",
    "title": "Taxi licensing shake-up: England plans tougher nationwide passenger safeguards",
    "abstract": "Ministers announce fewer licensing authorities and consult on national rules for taxi and private-hire drivers, operators and vehicles.",
    "sources": [
      [
        "https://www.gov.uk/government/news/passenger-protections-boosted-in-taxi-and-private-hire-vehicle-licensing-shake-up",
        "Department for Transport announcement, 15 December 2026"
      ]
    ],
    "sections": [
      [
        "What has been announced",
        "England's taxi and private-hire licensing system is set for structural reform. The Department for Transport says it intends to consolidate 263 licensing bodies into fewer than 70 local transport authorities. In the government's consultation response, 59% of respondents supported the restructuring."
      ],
      [
        "Proposed national requirements",
        "A separate consultation covers driver suitability, language ability, safeguarding instruction and requirements for operators and vehicles. The proposals aim to reduce differences between areas and improve oversight of drivers working away from their licensing district."
      ],
      [
        "What changes for passengers and drivers?",
        "Passengers could eventually see more consistent protections across council boundaries. Drivers should follow their existing licensing requirements while the proposals are considered. The announcement does not establish an immediate nationwide ban on cross-boundary journeys, nor does it mean every new standard is already in force."
      ],
      [
        "Next steps",
        "The government is seeking views on the standards and developing further legislation. Readers should follow the official announcement and consultation before making business or licensing decisions."
      ]
    ]
  },
  {
    "slug": "uk-hydrogen-industry-jobs-investment-december-2026",
    "category": "Business",
    "title": "UK hydrogen strategy shifts towards industrial demand and targeted investment",
    "abstract": "Government outlines a more selective hydrogen funding approach, focusing on difficult-to-electrify manufacturing and potential future projects.",
    "sources": [
      [
        "https://www.gov.uk/government/news/government-sets-out-new-clear-vision-for-uks-hydrogen-industry",
        "Department for Energy Security and Net Zero, 15 December 2026"
      ]
    ],
    "sections": [
      [
        "A change in investment priorities",
        "The government published a revised hydrogen approach on Tuesday. Rather than prioritising output targets alone, future support will be shaped by industrial demand and the comparative cost and environmental benefit of using hydrogen."
      ],
      [
        "Where the government sees opportunities",
        "High-temperature glass and brick production and chemical manufacturing are among the industries identified. Direct electrification may be more economical elsewhere. The department says ten projects in its first allocation round are associated with approximately £400 million in private investment and 600 skilled jobs."
      ],
      [
        "Funding is not yet guaranteed",
        "Officials are gathering industry feedback on a possible third allocation round. Its funding depends on the 2027 Spending Review. Potential loans or equity funding are also being explored, rather than committed to every prospective project."
      ],
      [
        "What businesses should watch",
        "Manufacturers considering fuel changes need to assess technology costs, reliability, infrastructure and the availability of low-carbon hydrogen. The policy signals priorities, but individual contracts, delivery schedules and job creation remain dependent on implementation."
      ]
    ]
  },
  {
    "slug": "uk-india-china-g20-trade-ai-talks-december-2026",
    "category": "Politics",
    "title": "UK discusses trade and AI with India and China ahead of its 2027 G20 presidency",
    "abstract": "Downing Street publishes accounts of meetings with Narendra Modi and Xi Jinping, covering economic cooperation and international AI governance.",
    "sources": [
      [
        "https://www.gov.uk/government/news/pm-meeting-with-prime-minister-modi-of-india-13-december-2026",
        "Downing Street account of 13 December meeting, published 15 December"
      ],
      [
        "https://www.gov.uk/government/news/pm-meeting-with-president-xi-of-china-14-dec-2026",
        "Downing Street account of 14 December meeting, published 15 December"
      ]
    ],
    "sections": [
      [
        "Two meetings, one forthcoming presidency",
        "Downing Street released accounts on 15 December of separate meetings in Miami. Prime Minister Andy Burnham met India's Narendra Modi on 13 December and China's Xi Jinping on 14 December, according to the official statements."
      ],
      [
        "India: trade and technology",
        "The discussion with Modi covered the bilateral trade agreement, technology, finance, defence and civilian nuclear cooperation. Burnham raised Scotch whisky trade issues and accepted an invitation to visit India. The statement reports discussions, not the conclusion of a new trade agreement."
      ],
      [
        "China: cooperation and disagreements",
        "The meeting with Xi addressed bilateral ties, artificial intelligence and Ukraine. Downing Street says the leaders discussed reducing tensions over the war and maintaining dialogue where their countries disagree. Burnham invited Xi to next year's Manchester G20 summit."
      ],
      [
        "What happens next",
        "The UK takes the G20 presidency in 2027 and intends to prioritise artificial intelligence. The statements describe the UK government's account of the conversations; any new agreements or regulatory commitments would require further evidence."
      ]
    ]
  },
  {
    "slug": "hotel-guest-safety-national-standards-parliament-december-2026",
    "category": "UK News",
    "title": "MP calls for mandatory hotel safety standards after parliamentary evidence session",
    "abstract": "The Women and Equalities Committee chair asks ministers to establish consistent guest protections, including room-access safeguards.",
    "sources": [
      [
        "https://committees.parliament.uk/committee/328/women-and-equalities-committee/news/219781/wec-chair-calls-on-government-to-address-womens-safety-in-hotels-with-new-mandatory-standards/",
        "Women and Equalities Committee announcement, 15 December 2026"
      ]
    ],
    "sections": [
      [
        "Why Parliament is examining hotel safety",
        "Committee chair Olivia Bailey wrote to two ministers following a November evidence session on women's safety in hotels. The committee heard from hotel chains, an industry organisation and safety advocates. Bailey raised concerns about variation in protections between hotels."
      ],
      [
        "What the chair wants changed",
        "Her letter recommends compulsory minimum standards, including stronger verification before staff grant room access or issue replacement keys. It also asks for guidance on supporting guests who have experienced abuse and protecting confidential information."
      ],
      [
        "Staff safety matters too",
        "The letter calls attention to employers' responsibilities towards hotel workers, including those on night shifts. A consistent approach could help hotels establish clear procedures for both staff and guests."
      ],
      [
        "A recommendation, not a new law",
        "This is a request to ministers from the committee chair, not an announcement that mandatory standards have been enacted. The government's response and any resulting legal or regulatory measures will determine what changes."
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
          '</span><span>15 DECEMBER 2026 · EVENING EDITION</span></div><h1>'+e(row["title"])+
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
    return ('<section class="container evening-edition newspaper-desks" aria-label="15 December evening edition">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">15 DECEMBER 2026 / EVENING EDITION</span>'
            '<h2>Latest <em>developments.</em></h2></div></div><div class="newspaper-desks__grid">'+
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
    marker='<section class="container morning-edition newspaper-desks"' if 'aria-label="15 December morning edition"' in html else '<section class="container newspaper-desks" id="news-desks"'
    if marker in html and 'aria-label="15 December evening edition"' not in html:
        home.write_text(html.replace(marker,cards(rows,"")+"\n"+marker,1),encoding="utf-8")
    for category in sorted({r['category'] for r in rows}):
        path=site/"categories"/(news.TOPICS[category]+".html")
        html=path.read_text(encoding="utf-8")
        marker='<section class="container category-results"'
        if marker in html and 'aria-label="15 December evening edition"' not in html:
            path.write_text(html.replace(marker,cards([r for r in rows if r["category"]==category],"../")+"\n"+marker,1),encoding="utf-8")
    print("Evening edition published:",len(rows),"original source-checked articles")

if __name__=="__main__":
    publish()

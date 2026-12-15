"""Morning edition: independently written, source-attributed news, 15 Dec 2026.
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
STAMP=DATE+"T07:40:00Z"
HOST="https://www.uklivebrief.co.uk/"
ONS="https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/bulletins/uklabourmarket/december2026"
AGENDA="https://www.parliament.uk/business/news/2026/december-2026/coming-up-in-the-commons-1417-december/"
BILL="https://bills.parliament.uk/bills/4331"
COMMONS="https://commonslibrary.parliament.uk/research-briefings/cbp-10267/"
STORIES=[
 dict(slug="uk-pay-growth-slows-december-2026",category="Business",
 title="UK pay growth slows to 3.4% as vacancies slip: what today's jobs figures mean",
 abstract="New ONS figures show slower wage growth, 704,000 estimated vacancies and unemployment at 4.7% in August to October.",
 sources=[(ONS,"ONS labour market bulletin, 15 December 2026")],
 sections=[
 ("A mixed picture for workers","The Office for National Statistics released its December labour market update this morning. Regular earnings in Great Britain grew 3.4% year on year across August to October, against 3.6% in the preceding three-month period. UK unemployment was estimated at 4.7%."),
 ("Vacancies and spending power","The UK vacancy estimate for September to November fell to 704,000, a decline of 3,000 compared with the previous non-overlapping quarter. Adjusting regular pay for CPIH inflation leaves a 0.2% annual fall. That helps explain why a nominal wage rise may not translate into greater purchasing power."),
 ("Read the figures with care","The ONS has identified a payroll-data processing issue that may have depressed measured earnings growth. Its assessment is preliminary; survey estimates and early payroll numbers can also change. These national averages cannot tell an individual whether their wage will rise or whether a particular employer is hiring."),
 ("What to watch next","The next monthly ONS labour-market bulletin is scheduled for 19 January 2027. Readers can compare wage growth, job vacancies and inflation over several months rather than relying on one headline.")]),
 dict(slug="leasehold-reform-commons-second-reading-15-december-2026",category="Politics",
 title="Leasehold reform on today's Commons agenda: what MPs are set to debate",
 abstract="The Commonhold and Leasehold Reform Bill is scheduled for its second reading on 15 December; it is a proposal, not a new law today.",
 sources=[(AGENDA,"UK Parliament weekly business agenda, published 11 December"),(BILL,"Commonhold and Leasehold Reform Bill, as introduced")],
 sections=[
 ("A proposed change to home ownership","Parliament's published timetable places the bill before MPs for a second reading on Tuesday. At that stage, the Commons considers the central principles of proposed legislation rather than completing the law-making process."),
 ("What the bill covers","The draft addresses commonhold ownership, restrictions on some new long leases, ground rent, administration fees and rights connected with extending leases or acquiring ownership interests. Commonhold is a form of property ownership involving individually owned units and collectively managed shared areas."),
 ("What this means for existing leaseholders","Today's scheduled debate does not by itself change a lease, remove charges or give a flat owner a new entitlement. The wording may be amended as the bill progresses. Existing owners and prospective buyers should distinguish proposals from provisions that are legally in force."),
 ("Next steps","Further parliamentary scrutiny, votes and Royal Assent would be required before the bill becomes an Act. Individual provisions may then need commencement arrangements. Follow Parliament's bill tracker for the outcome; the agenda is subject to change. This report was prepared before the scheduled debate.")]),
 dict(slug="graduate-visa-january-2027-shortage-list-explained",category="Immigration",
 title="January visa changes: Graduate route and Temporary Shortage List explained",
 abstract="A December Commons Library briefing sets out immigration changes planned for January 2027, including a shorter standard Graduate visa.",
 sources=[(COMMONS,"House of Commons Library briefing, 11 December 2026"),("https://www.gov.uk/graduate-visa","GOV.UK Graduate visa guidance")],
 sections=[
 ("Two dates for students and employers","A House of Commons Library analysis published on 11 December describes how the 2025 immigration white paper is being implemented. From 1 January 2027, the standard Graduate visa duration for new applications is due to be 18 months. The doctorate route retains a three-year duration. A revised Temporary Shortage List is also scheduled to begin on 1 January."),
 ("Why application timing matters","The relevant date is when an application is made, not simply the day a course ends. Graduates should check the official eligibility requirements and applicable rules before submitting. The government has announced a separate plan to extend the duration for graduates of certain universities, but the briefing does not give an implementation date."),
 ("What employers need to check","The shortage list concerns eligibility for sponsored employment in designated occupations. Inclusion alone does not establish that a job offer meets every sponsorship requirement. Employers and applicants should verify occupation codes, salary requirements and any route-specific conditions."),
 ("Settlement is a separate question","The briefing identifies a first phase of earned-settlement changes for some Skilled Worker visa holders from 27 January 2027. That does not mean every migrant moves to a ten-year route on that date. Existing leave, transitional provisions and future immigration rules must be considered separately. This is general news, not individual immigration advice.")])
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
          '</span><span>15 DECEMBER 2026 · MORNING EDITION</span></div><h1>'+e(row["title"])+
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
    return ('<section class="container morning-edition newspaper-desks" aria-label="15 December morning edition">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">15 DECEMBER 2026 / MORNING EDITION</span>'
            '<h2>Fresh from the <em>newsroom.</em></h2></div></div><div class="newspaper-desks__grid">'+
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
    marker='<section class="container newspaper-desks" id="news-desks"'
    if marker in html and 'aria-label="15 December morning edition"' not in html:
        home.write_text(html.replace(marker,cards(rows,"")+"\n"+marker,1),encoding="utf-8")
    for row in rows:
        path=site/"categories"/(news.TOPICS[row["category"]]+".html")
        html=path.read_text(encoding="utf-8")
        marker='<section class="container category-results"'
        if marker in html and 'aria-label="15 December morning edition"' not in html:
            path.write_text(html.replace(marker,cards([row],"../")+"\n"+marker,1),encoding="utf-8")
    print("Morning edition published:",len(rows),"original source-checked articles")

if __name__=="__main__":
    publish()

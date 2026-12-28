#!/usr/bin/env python3
"""Original source-checked motoring law explainer, retained on every build."""
import json
import re
from html import escape
from pathlib import Path
try:
    from . import build_articles as news
    from .photo_rights import registered_photo
except ImportError:
    import build_articles as news
    from photo_rights import registered_photo

SITE = Path(__file__).resolve().parents[1] / "site"
PATH = "stories/drive-thru-phone-200-fine-contactless-payment.html"
TITLE = "Using Your Phone at a Drive-Thru Could Land You a £200 Fine – Even When Stopped"
DATE = "28 December 2026"
STAMP = "2026-12-28T17:08:47Z"
DECK = "Drivers risk a £200 fine and six penalty points for unlawful handheld phone use while queuing. Contactless payments at a terminal are legal when the vehicle is stationary and the other conditions are met."
GOV = "https://www.gov.uk/using-mobile-phones-when-driving-the-law"
CODE = "https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158"
LAW = "https://www.legislation.gov.uk/uksi/2022/81/regulation/3/made"
PHOTO = "McDonald's_drive-through_fast_food_-_geograph.org.uk_-_5615560.jpg"

def row_for():
    row = dict(title=TITLE, category="Traffic", source="UK Live Brief",
               url=GOV, article_path=PATH, published_at=STAMP, date_modified=STAMP,
               abstract=DECK, brief=DECK, traffic_detail=DECK, editorial_ready=True,
               kind="Original source-checked motoring explainer", region="Great Britain")
    row.update(registered_photo(PHOTO))
    row["image_alt"] = "Archive photograph of a fast-food drive-through in Brent, London"
    return row

SECTIONS = [
    ("Can you pay with your phone at a drive-through?", [
        "Yes. A motorist can legally make a contactless payment using a handheld phone at a payment terminal, provided the vehicle is completely stationary and the goods or services are received at the time of payment or afterwards. This includes paying for a takeaway with Apple Pay or Google Pay. The legislation does not require the engine to be switched off for this exemption.",
        "A driver should stop completely before using the phone to pay, put it away before moving off and remain in proper control of the vehicle."
    ]),
    ("When could you face a £200 fine?", [
        "The exemption is for the permitted payment itself. It does not authorise checking WhatsApp, scrolling social media, making handheld calls or browsing the internet while waiting in the queue. The general prohibition on handheld phone use while driving includes being stopped in traffic. Being stationary, or having an automatic stop-start system switch off the engine, is not the same as being safely parked.",
        "For example, holding a phone to read a message while waiting in a drive-through queue can be an offence where the driving rules apply. Paying at the terminal while the car is creeping forward does not satisfy the stationary-vehicle condition. Using the phone solely to make a qualifying payment at the window while completely stopped is permitted."
    ]),
    ("What are the penalties?", [
        "GOV.UK states that unlawful handheld phone use while driving can lead to a £200 fixed penalty and six penalty points. A driver who accumulates six or more points within two years of passing their first driving test is subject to licence revocation under the new-driver rules.",
        "Other exceptions include being safely parked, remotely parking a vehicle and calling emergency services when it is unsafe or impractical to stop. They do not create a general permission to use a phone while waiting in traffic."
    ]),
    ("Is this a new law?", [
        "No. The contactless payment exemption was introduced in amendments to regulation 110 of the Road Vehicles (Construction and Use) Regulations 1986 that took effect on 25 March 2022 in England, Scotland and Wales. Highway Code Rule 149 explains the exception. This is a reminder of existing Great Britain law, not an announcement of a new penalty or a report of a particular enforcement incident."
    ])
]

def article(row):
    e = escape
    sections = "".join("<h2>"+e(h)+"</h2>"+"".join("<p>"+e(p)+"</p>" for p in ps) for h,ps in SECTIONS)
    sources = "".join('<p><a href="'+e(url,quote=True)+'" rel="noopener noreferrer">'+e(label)+' ↗</a></p>' for label,url in [
        ("GOV.UK: using a phone, sat nav or other device when driving", GOV),
        ("Highway Code: Rule 149", CODE),
        ("Legislation: SI 2022/81, regulation 3", LAW)])
    body = ('<div class="article-shell container"><nav class="story-breadcrumb"><a href="../">Home</a> › '
            '<a href="../categories/traffic.html">Traffic &amp; Motoring</a> › Driving law</nav>'
            '<header class="article-header"><div class="article-meta"><span>GREAT BRITAIN / MOTORING</span><span>'+DATE.upper()+'</span></div>'
            '<h1>'+e(TITLE)+'</h1><p class="article-deck">'+e(DECK)+'</p>'
            '<p class="article-byline">UK Live Brief editorial desk · '+DATE+'</p></header>'+news.photo_html(row)+
            '<div class="article-layout"><div class="article-body">'+sections+
            '<section class="article-source-citation"><h2>Official sources and verification</h2>'
            '<p>Independently written and checked against government guidance and the legislation on 28 December 2026.</p>'+sources+
            '<p>Contains public sector information licensed under the <a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/">Open Government Licence v3.0</a> where applicable.</p></section>'
            '<p>For corrections, <a href="../contact.html">contact the UK Live Brief newsroom</a>.</p></div></div></div>')
    canonical = news.BASE+PATH
    schema = {"@context":"https://schema.org","@type":"NewsArticle","headline":TITLE,"description":DECK,
              "datePublished":STAMP,"dateModified":STAMP,"inLanguage":"en-GB","mainEntityOfPage":canonical,
              "image":row["image_url"],"isBasedOn":[GOV,CODE,LAW],
              "author":{"@type":"Organization","name":"UK Live Brief"},
              "publisher":{"@type":"Organization","name":"UK Live Brief"}}
    return news.template(TITLE,DECK,body,canonical=canonical,social_image=row["image_url"],article_schema=schema)

def panel(row, prefix):
    link = prefix+PATH
    return ('<section class="container ilr-feature" id="drive-thru-phone-feature" aria-labelledby="drive-thru-phone-heading">'
            '<a class="ilr-feature__photo" href="'+link+'"><img src="'+escape(news.photo_src(row,prefix),quote=True)+
            '" alt="'+escape(row["image_alt"],quote=True)+'" loading="lazy" decoding="async"></a>'
            '<div class="ilr-feature__copy"><span class="ilr-feature__kicker">MOTORING / DRIVING LAW · 28 DECEMBER 2026</span>'
            '<h2 id="drive-thru-phone-heading"><a href="'+link+'">'+escape(TITLE)+'</a></h2><p>'+escape(DECK)+
            '</p><p class="ilr-feature__credit">'+news.photo_credit_markup(row)+'</p>'
            '<a class="ilr-feature__read" href="'+link+'">READ THE FULL REPORT ↗</a></div></section>')

def publish(site=SITE):
    row = row_for()
    if not news.is_reviewed_photo(row):
        raise RuntimeError("Drive-through photo is not in the approved rights register")
    feed = site/"data/news.json"
    data = json.loads(feed.read_text(encoding="utf-8"))
    data["items"] = [row] + [r for r in data.get("items",[]) if r.get("article_path") != PATH and r.get("title") != TITLE]
    dest = site/PATH
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(article(row),encoding="utf-8")
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sitemap = site/"sitemap.xml"
    xml = sitemap.read_text(encoding="utf-8")
    canonical = news.BASE+PATH
    if canonical not in xml:
        if "</urlset>" not in xml:
            raise ValueError("Invalid site sitemap")
        sitemap.write_text(xml.replace("</urlset>","<url><loc>"+escape(canonical)+"</loc></url>\n</urlset>",1),encoding="utf-8")
    for page,prefix,marker in (
        (site/"categories/traffic.html","../","<section class=\"container category-results\""),
        (site/"categories/rule-changes.html","../","<section class=\"container category-results\""),
    ):
        raw = page.read_text(encoding="utf-8")
        raw = re.sub(r'<section\b[^>]*\bid="drive-thru-phone-feature"[^>]*>.*?</section>\s*',"",raw,count=1,flags=re.S)
        if marker not in raw:
            raise ValueError("Could not locate category feature placement: "+str(page))
        page.write_text(raw.replace(marker,panel(row,prefix)+"\n"+marker,1),encoding="utf-8")
    print("Published drive-through mobile phone law explainer:",PATH)

if __name__ == "__main__":
    publish()

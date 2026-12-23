"""Original PSNI reports verified against 23 Dec 2026 public media releases.

Persist these stories during scheduled refreshes; archive photographs are
licensed separately and never presented as evidence of the incidents.
"""
import json
from pathlib import Path
from html import escape
try:
    from . import build_articles as news
    from .photo_rights import registered_photo
except ImportError:
    import build_articles as news
    from photo_rights import registered_photo

SITE = Path(__file__).resolve().parents[1] / "site"
DATE = "23 December 2026"
STAMP = "2026-12-23T20:29:00Z"
STORIES = [
    {
        "slug": "carrickfergus-fatal-road-collision-december-2026",
        "title": "Man dies after collision near Carrickfergus",
        "abstract": "Police in Northern Ireland are appealing for witnesses after a passenger in his 60s died following a single-vehicle collision.",
        "url": "https://www.psni.police.uk/latest-news/man-aged-60s-sadly-dies-following-carrickfergus-collision",
        "photo": "Liberty_Road,_Carrickfergus_-_geograph.org.uk_-_1730059.jpg",
        "caption": "Archive view of Liberty Road, Carrickfergus, taken in 2010. This is a different road, not the collision scene.",
        "paragraphs": [
            "A man in his 60s has died in hospital after a road collision outside Carrickfergus, the Police Service of Northern Ireland (PSNI) said on Wednesday.",
            "The collision involved one vehicle and occurred near Killyglass Road at about 2.50pm on Tuesday, 22 December. The man had been travelling in the rear of the vehicle.",
            "Investigators are asking anyone who saw the collision or holds relevant video, including dashcam recordings, to assist their enquiries. Police have not reported a cause."
        ],
        "appeal": True,
    },
    {
        "slug": "coalisland-man-charged-december-2026",
        "title": "Man charged following Coalisland police investigation",
        "abstract": "PSNI says a 35-year-old man faces charges and is expected to appear before Dungannon Magistrates’ Court on Thursday.",
        "url": "https://www.psni.police.uk/latest-news/man-charged-following-reports-armed-men-coalisland",
        "photo": "Coalisland_heading_south.jpg",
        "caption": "Archive photograph of Coalisland town, taken in 2006. It does not depict the reported incident or anyone involved.",
        "paragraphs": [
            "The Police Service of Northern Ireland said on Wednesday that a 35-year-old man had been charged following an investigation in Coalisland into reports received on 22 December.",
            "Police listed three charges: possession of an offensive weapon in a public place, disorderly behaviour and resisting police. The man is expected to appear at Dungannon Magistrates’ Court on 24 December.",
            "A second man, aged 23, was released on bail while enquiries continue, according to police. The Public Prosecution Service will review the charges.",
            "The charges are allegations. The accused is presumed innocent unless and until proven guilty. This report does not draw conclusions about the allegations or the outcome of the proceedings."
        ],
    }
]

def make_row(story):
    return dict(title=story["title"], category="UK News", source="UK Live Brief",
                url=story["url"], article_path="stories/"+story["slug"]+".html",
                published_at=STAMP, abstract=story["abstract"], brief=story["abstract"],
                editorial_ready=True, kind="Original source-checked news",
                **registered_photo(story["photo"]))

def article(story, row):
    e = escape
    canonical = news.BASE + row["article_path"]
    image = news.photo_html(row)
    image = image.replace("<figcaption>", "<figcaption>"+e(story["caption"])+" ")
    body = ('<div class="article-shell container"><nav class="story-breadcrumb"><a href="../">Home</a> › '
            '<a href="../categories/uk-news.html">UK News</a> › Northern Ireland</nav>'
            '<header class="article-header"><div class="article-meta"><span>NORTHERN IRELAND</span><span>'+DATE.upper()+
            '</span></div><h1>'+e(row["title"])+'</h1><p class="article-deck">'+e(row["abstract"])+
            '</p><p class="article-byline">UK Live Brief editorial desk · '+DATE+'</p></header>'+image+
            '<div class="article-layout"><div class="article-body">'+
            ''.join('<p>'+e(p)+'</p>' for p in story["paragraphs"]))
    if story.get("appeal"):
        body += ('<h2>Witness appeal</h2><p>Anyone with information can call police on 101 or use the '
                 '<a href="https://reporting.psni.police.uk/appeals" rel="noopener noreferrer">PSNI witness appeal form</a>, '
                 'quoting reference 1002 22/12/26. Alternatively, contact Crimestoppers anonymously on 0800 555 111.</p>')
    body += ('<section class="article-source-citation"><h2>Official source</h2><p>Police Service of Northern Ireland, '
             'public media release issued on '+DATE+'. Independently rewritten by UK Live Brief.</p><p><a href="'+e(row["url"],quote=True)+
             '" rel="noopener noreferrer">Read the original PSNI release ↗</a></p></section>'
             '<p>For corrections, please <a href="../contact.html">contact the newsroom</a>.</p></div></div></div>')
    schema = {"@context":"https://schema.org","@type":"NewsArticle","headline":row["title"],
              "description":row["abstract"],"datePublished":STAMP,"dateModified":STAMP,
              "mainEntityOfPage":canonical,"image":row["image_url"],"isBasedOn":row["url"],
              "author":{"@type":"Organization","name":"UK Live Brief"},
              "publisher":{"@type":"Organization","name":"UK Live Brief"}}
    return news.template(row["title"],row["abstract"],body,canonical=canonical,
                         social_image=row["image_url"],article_schema=schema)

def panel(rows, prefix):
    return ('<section class="container psni-edition newspaper-desks" id="psni-23-december" aria-label="Northern Ireland reports, 23 December">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">23 DECEMBER 2026 / NORTHERN IRELAND</span>'
            '<h2>Northern Ireland <em>news.</em></h2></div></div><div class="newspaper-desks__grid">'+
            ''.join('<article class="newspaper-desks__card"><h3><a href="'+prefix+escape(row["article_path"])+
                    '">'+escape(row["title"])+'</a></h3><p>'+escape(row["abstract"])+'</p><p><a href="'+
                    prefix+escape(row["article_path"])+'">READ REPORT ↗</a></p></article>' for row in rows)+
            '</div></section>')

def publish(site=SITE):
    feed = site / "data/news.json"
    data = json.loads(feed.read_text(encoding="utf-8"))
    rows = [make_row(story) for story in STORIES]
    paths = {row["article_path"] for row in rows}
    urls = {row["url"].rstrip("/") for row in rows}
    data["items"] = rows + [row for row in data.get("items", []) if row.get("article_path") not in paths
                             and str(row.get("url", "")).rstrip("/") not in urls]
    for story, row in zip(STORIES, rows):
        path = site / row["article_path"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(article(story, row), encoding="utf-8")
    feed.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    sitemap = site / "sitemap.xml"
    xml = sitemap.read_text(encoding="utf-8")
    for row in rows:
        url = news.BASE + row["article_path"]
        if url not in xml:
            xml = xml.replace("</urlset>", "<url><loc>"+escape(url)+"</loc></url>\n</urlset>", 1)
    sitemap.write_text(xml, encoding="utf-8")
    for path, prefix, marker in (
        (site/"index.html", "", '<section class="container newspaper-desks" id="news-desks"'),
        (site/"categories/uk-news.html", "../", '<section class="container category-results"'),
    ):
        html = path.read_text(encoding="utf-8")
        if 'id="psni-23-december"' not in html and marker in html:
            path.write_text(html.replace(marker, panel(rows,prefix)+"\n"+marker,1), encoding="utf-8")
    print("Published two source-checked Northern Ireland reports.")

if __name__ == "__main__":
    publish()

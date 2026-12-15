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
    "slug": "uk-ilr-28-day-deadline-five-more-years-2027",
    "category": "Immigration",
    "title": "UK ILR new rules 2027: 28-day deadline, who qualifies for 5 years and who must wait 10 years",
    "abstract": "UK Skilled Worker and Health and Care Worker ILR changes from 27 January 2027: five-year exceptions, the 28-day deadline, £50,271 and £25,000 salary tests, eligible jobs and dependant rules.",
    "stamp": "2026-12-15T23:04:00Z",
    "author": "Adarsh Reni John",
    "sources": [
      [
        "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026-accessible",
        "Home Office: HC 791, SW 19.2(e)–(f), SW 21 and SW 23A (10 December 2026)"
      ],
      [
        "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/explanatory-memorandum-to-the-statement-of-changes-in-immigration-rules-hc-791-10-december-2026-accessible",
        "Home Office explanatory memorandum, paragraphs 5.1–5.14 (10 December 2026)"
      ],
      [
        "https://www.gov.uk/government/consultations/earned-settlement/outcome/a-fairer-pathway-to-settlement-government-response-to-the-consultation",
        "Government response to the earned settlement consultation (2 November 2026)"
      ],
      [
        "https://www.lauradevine.com/news/home-office-publishes-statement-of-changes-in-immigration-rules-hc-791-10-december-2026-to-begin-implementation-of-earned-settlement-2/",
        "Laura Devine Immigration: analysis of the one-off settlement provisions (11 December 2026)"
      ],
      [
        "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-skilled-occupations",
        "Home Office Appendix Skilled Occupations, Tables 3 and 3a"
      ],
      [
        "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-skilled-worker",
        "Appendix Skilled Worker, dependent partner and child settlement provisions"
      ]
    ],
    "sections": [
      [
        "Five years of work, but a deadline measured in days",
        "A worker may spend five years building a career, paying taxes and establishing a family in Britain, yet face the prospect of another five years on temporary immigration permission. The Home Office published changes on 10 December 2026 that will make ten years the standard Skilled Worker settlement period from 27 January 2027. For certain people who retain the shorter route, timing will become a decisive additional condition. The rules have been published but are not yet in force."
      ],
      [
        "Who faces the new 28-day restriction?",
        "The restriction covers eligible transitional care workers and specified below-degree-level health and education workers, and those using the five-year option based on a sponsored salary of at least £50,271 and the applicable going rate. Transitional eligibility depends in part on an application made before 12 May 2025 and the relevant employment history. Care workers must meet additional earnings conditions. Rule SW 19.2(e) sets a deadline after the fifth qualifying anniversary, not merely the familiar rule allowing applications shortly before it."
      ],
      [
        "Who qualifies for five-year ILR without the 28-day restriction?",
        "A worker with five continuous years of Skilled Worker permission exclusively for eligible Table 3 jobs qualifies under SW 21.3, subject to salary, sponsorship and all other requirements. Examples include doctors, registered nurses, midwives, physiotherapists, occupational therapists, speech and language therapists (2223), qualifying teachers and social workers. The salary must reach £25,000 and the applicable going rate. The May 2025 cut-off does not apply to this occupation-based route."
      ],
      [
        "Care worker ILR rules: transitional protection and £25,000 earnings",
        "For codes 6135 and 6136 (and relevant former codes 6145 and 6146), the latest permission must be for an eligible care job. Earlier qualifying permissions can cover those care codes or Table 3 or 3a roles. The five-year period must include a grant linked to an application made before 12 May 2025. The current salary and relevant sponsored earnings must each satisfy the £25,000 test, and the applicable going rate must be met. Normally the earnings evidence covers the preceding 12 months; permitted maternity, parental or sick leave can trigger adjustments."
      ],
      [
        "Which other health and education jobs have transitional protection?",
        "Table 3a includes medical and dental technicians (3213), certain health associate professionals (3219), higher-level teaching assistants (3231), teaching assistants (6112), educational support assistants (6113), nursing auxiliaries and assistants (6131), ambulance staff excluding paramedics (6132), and dental nurses (6133). Five qualifying years in these jobs and a grant linked to a pre-12 May 2025 application are required under SW 21.2(b)(ii), alongside £25,000 salary and the going rate. The one-off deadline applies."
      ],
      [
        "Who does not qualify for five-year Skilled Worker ILR?",
        "Workers outside the specified occupational or transitional provisions who do not earn at least £50,271 from their sponsor and satisfy the going rate ordinarily face the ten-year route. Examples may include a software developer or business professional on £40,000, or a care worker who first applied to switch into the route on or after 12 May 2025 and has no other qualifying exception. Merely holding a visa before January 2027, having a degree or having lived in the UK for five years is insufficient. These examples are hypothetical; alternative settlement routes may have different rules."
      ],
      [
        "Does the 28-day ILR rule apply to dependants, students or Graduate visa holders?",
        "HC 791 adds the one-off restriction to principal Skilled Worker settlement applications, not the separate dependant-partner settlement rules. Under the currently published SW 42.1 a partner needs five qualifying years as the dependant of the same principal, and the principal must be settling or already settled in the specified circumstances. Children have separate requirements. Student and Graduate visa time does not count towards this five-year Skilled Worker route; other routes, including long residence, have different conditions. Future earned settlement reforms may change these rules."
      ],
      [
        "When the deadline is longer",
        "Where permission held on 27 January 2027 already covers the date the worker reaches five qualifying years, the existing permission's expiry date can instead determine the deadline. Workers who completed five years by 27 January may also use this expiry-date protection. These are specific transitional provisions, not an open-ended extension. SW 19.2(f) makes clear that the usual exceptions for overstaying do not extend the relevant window."
      ],
      [
        "A missed deadline or refused application",
        "The explanatory memorandum says affected applicants who miss their applicable window lose the one-off opportunity. The same restriction applies to a refusal resulting from a settlement application submitted on or after 27 January 2027. For workers relying on transitional arrangements, the consequence may be another five qualifying years before settlement. The wider earned settlement system is still being phased in. A refusal or missed deadline does not itself mean that someone is immediately required to leave if they retain valid permission."
      ],
      [
        "Two workers, different treatment",
        "Consider two hypothetical workers completing their qualifying periods on 1 June 2028. A worker subject to the 28-day rule who has no applicable expiry-date protection would normally have until 29 June 2028, subject to maintaining valid status. A speech and language therapist whose entire five-year Skilled Worker history is in eligible Table 3 occupations is not subject to the one-off restriction. That professional can apply later while holding valid permission and meeting the other conditions. Eligible Table 3 workers must meet the relevant pay requirements, including a £25,000 general salary floor and the applicable going rate."
      ],
      [
        "Why the change raises questions about fairness",
        "People who made long-term decisions in reliance on a five-year route may have to reconsider housing, family finances and employment plans. An additional period of sponsored status can mean further visa costs and continued reliance on an employer. Immigration lawyers at Laura Devine Immigration highlighted the restrictive window and consequences of refusal in their 11 December analysis. The policy raises practical questions: how will applicants be informed of their individual deadlines, and what safeguards will exist where evidence or administrative difficulties prevent a timely application? These are questions of policy design and proportionality, not evidence of criminal fraud."
      ],
      [
        "What the government says",
        "The Home Office describes the changes as the first stage of earned settlement, intended to recognise economic contribution, integration and compliance. It says a defined assessment point is appropriate for the one-off options, while preserving occupation-based access for designated public-service professionals. The government's targeted care-worker protections and permitted-absence adjustments are part of its response to the consultation."
      ],
      [
        "What affected workers should do now",
        "Check the occupation codes across your qualifying history, the date five qualifying years are completed, the immigration permission held on 27 January 2027, the applicable salary and sponsorship evidence, and the exact application deadline. Do not assume that every Skilled Worker qualifies for five years or that a refusal is harmless. Obtain regulated immigration advice before submitting if there is uncertainty. Further reforms are expected in 2027. This article is general reporting, not individual legal advice."
      ],
      [
        "Can I apply before 27 January 2027?",
        "Applications covered by the commencement saving and made before 27 January 2027 are assessed under the relevant rules in force on 26 January. Workers close to the five-year point should check the usual early-application provisions and obtain advice rather than assume eligibility."
      ],
      [
        "Does missing the 28-day deadline automatically cancel my visa?",
        "No. Missing the relevant settlement window removes the applicable one-off five-year option; it does not itself cancel valid immigration permission. Further extensions or another lawful route may be needed."
      ],
      [
        "Can I combine two jobs to reach £50,271?",
        "The threshold relates to qualifying pay from the sponsor under the applicable salary rules. Do not assume that second-job earnings can be added to satisfy this requirement."
      ]
    ],
    "eligibility_table": [
      [
        "Applicant category",
        "Five-year route?",
        "28-day restriction?"
      ],
      [
        "Table 3 eligible professionals, five years entirely in listed jobs",
        "Yes, £25,000 plus going rate",
        "No"
      ],
      [
        "Transitional care workers (eligible pre-12 May 2025 application)",
        "Yes, salary and earnings tests plus going rate",
        "Yes, subject to expiry-date protection"
      ],
      [
        "Transitional Table 3a workers",
        "Yes, £25,000 plus going rate",
        "Yes, subject to expiry-date protection"
      ],
      [
        "Other sponsored workers earning at least £50,271 plus going rate",
        "Yes, if qualifying residence and other tests met",
        "Yes, subject to expiry-date protection"
      ],
      [
        "Other workers with no applicable five-year exception",
        "Normally ten years",
        "Not applicable"
      ]
    ]
  },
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
        published_at=story.get("stamp",STAMP),abstract=story["abstract"],brief=story["abstract"],
        editorial_ready=True,kind="Original source-checked news",**photo)

def eligibility_table(story):
    rows=story.get("eligibility_table",[])
    if not rows:
        return ""
    return ('<h2>Five-year versus ten-year ILR: eligibility at a glance</h2><div style="overflow-x:auto"><table><thead><tr>'+
            ''.join('<th scope="col">'+escape(cell)+'</th>' for cell in rows[0])+
            '</tr></thead><tbody>'+
            ''.join('<tr>'+''.join('<td>'+escape(cell)+'</td>' for cell in row)+'</tr>' for row in rows[1:])+
            '</tbody></table></div><p>All five-year routes remain subject to the other applicable settlement requirements.</p>')

def article(story,row):
    e=escape
    category=row["category"]
    href=HOST+row["article_path"]
    body=('<div class="container"><nav class="story-breadcrumb"><a href="../">Home</a> › '
          '<a href="../categories/'+news.TOPICS[category]+'.html">'+e(category)+'</a></nav>'
          '<header class="article-header"><div class="article-meta"><span>'+e(category.upper())+
          '</span><span>15 DECEMBER 2026 · LATE EDITION</span></div><h1>'+e(row["title"])+
          '</h1><p class="article-deck">'+e(row["abstract"])+'</p><p class="article-byline">'+e(story.get("author","UK Live Brief editorial desk"))+' · 15 December 2026</p></header>'+
          news.photo_html(row)+'<div class="article-layout"><div class="article-body">'+
          ''.join('<h2>'+e(h)+'</h2><p>'+e(p)+'</p>' for h,p in story["sections"])+
          eligibility_table(story)+'<h2>Sources and verification</h2><ul>'+
          ''.join('<li><a href="'+e(u,quote=True)+'" target="_blank" rel="noopener noreferrer">'+e(label)+'</a></li>' for u,label in story["sources"])+
          '</ul><p>Source-based reporting, checked on 15 December 2026. For corrections, contact our <a href="../contact.html">newsroom</a>.</p></div></div></div>')
    schema={"@context":"https://schema.org","@type":"NewsArticle","headline":row["title"],
            "description":row["abstract"],"datePublished":row["published_at"],"dateModified":row["published_at"],
            "author":{"@type":"Person","name":story["author"]} if story.get("author") else {"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"},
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

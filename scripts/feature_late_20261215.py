"""Late edition: independently written, source-attributed news, 15–16 Dec 2026.
Fixed publication date; subsequent refreshes must not pretend these stories are new.
"""
import json
from datetime import date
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
        "New UK settlement rules: what is changing?",
        "The Home Office published changes to the Immigration Rules on 10 December 2026, with the Skilled Worker settlement provisions due to take effect on 27 January 2027. The standard qualifying period for indefinite leave to remain (ILR) on this route will increase from five to ten years, unless a specific five-year provision applies. For some people who retain the shorter route, the opportunity to apply will also be subject to a strict deadline. This is a change to settlement eligibility, not an automatic cancellation of existing visas."
      ],
      [
        "What the 28-day rule actually means",
        "Under the previous arrangements, the familiar 28-day rule generally concerns how early a person may apply before reaching the qualifying residence period. The new rule under SW 19.2(e) is different: affected workers must normally submit a settlement application no later than 28 days after completing their five-year qualifying period. There is a specific exception based on the expiry of immigration permission held on 27 January 2027. Where that permission covers the five-year completion date, its expiry can instead determine the deadline. Workers who have already completed five years by commencement may also benefit from the expiry-date provision. Applicants must maintain valid status and calculate the actual deadline from their own circumstances."
      ],
      [
        "Why missing the deadline could mean another five years",
        "For people using the restricted five-year routes, missing the applicable deadline can remove the opportunity to settle on that basis. A refusal of a settlement application made on or after 27 January 2027 can also prevent another application under those one-off provisions. The worker may then face the standard ten-year route unless another qualifying basis is available. The normal exceptions for overstaying do not extend this specific window. Neither a missed deadline nor a refusal automatically means an immediate requirement to leave if valid immigration permission remains."
      ],
      [
        "Which migrants are affected by the deadline?",
        "The one-off restrictions apply to the five-year pathways for qualifying transitional care workers, specified health and education workers in Table 3a, and workers qualifying through the £50,271 sponsored salary route. Each group has its own occupation, residence, salary and sponsorship requirements. Holding a Skilled Worker visa before January 2027 does not, by itself, guarantee protection."
      ],
      [
        "Which healthcare and education professionals are exempt?",
        "SW 21.3 provides a separate five-year route for people whose qualifying period consists entirely of Skilled Worker permission in eligible Table 3 occupations. Examples include doctors, registered nurses, midwives, physiotherapists, occupational therapists, speech and language therapists (occupation code 2223), eligible teachers and social workers. These workers are not subject to the new one-off 28-day restriction and must earn at least £25,000 and meet the applicable going rate. The pre-12 May 2025 application cut-off does not apply to this occupational route. A qualifying speech and language therapist earning £39,000 may therefore retain the five-year pathway without the £50,271 threshold, provided the complete employment history and other settlement conditions are met."
      ],
      [
        "What care workers and senior care workers need to know",
        "For eligible care workers and senior care workers (codes 6135 and 6136, including relevant former codes 6145 and 6146), the latest permission must cover an eligible care job. Earlier qualifying permissions can cover those codes or eligible Table 3 or 3a jobs. The qualifying period must include permission linked to an application made before 12 May 2025. The worker must meet the £25,000 current salary and relevant sponsored earnings requirements and the applicable going rate. The earnings test normally covers the preceding 12 months, with adjustments where applicable for permitted leave such as maternity, parental or sick leave. These workers remain subject to the one-off deadline."
      ],
      [
        "Other health and education support occupations",
        "Specified Table 3a occupations include medical and dental technicians (3213), certain health associate professionals (3219), higher-level teaching assistants (3231), teaching assistants (6112), educational support assistants (6113), nursing auxiliaries and assistants (6131), ambulance staff excluding paramedics (6132), and dental nurses (6133). Transitional eligibility requires the relevant five-year occupational history and a grant linked to an application made before 12 May 2025, together with the £25,000 salary and applicable going rate requirements. These workers are also subject to the one-off deadline."
      ],
      [
        "Who will normally have to wait ten years?",
        "Other Skilled Workers who do not meet an occupational or transitional five-year exception and whose qualifying sponsored pay does not reach £50,271 and the applicable going rate will ordinarily fall under the ten-year standard. A degree, five years of residence or a visa issued before January 2027 alone is insufficient. For example, a business professional earning £40,000 with no applicable exception would not normally qualify for the shorter route. A worker who fails a transitional care-worker requirement must check whether any other settlement basis is available. Earnings from a second job should not be assumed to count towards the sponsored salary test."
      ],
      [
        "What about dependants, students and Graduate visa holders?",
        "HC 791 places the one-off restriction on principal Skilled Worker settlement applications, not the separate dependant-partner settlement rules. Under the currently published SW 42.1, partners generally need five qualifying years as the dependant of the same principal, who must be settling or already settled in the specified circumstances. Children's rules differ. Time on Student or Graduate permission does not count towards the principal five-year Skilled Worker route; other routes, including long residence, have separate requirements. Further earned settlement reforms may change these rules."
      ],
      [
        "Financial and family consequences",
        "People who planned their future around a five-year settlement route may need to reconsider housing, finances, travel and employment decisions. Another five years of temporary status can bring further visa expenses and continued reliance on sponsorship. Immigration lawyers at Laura Devine Immigration highlighted the deadline and consequences of refusal in their 11 December analysis. The changes raise questions about how workers will be informed of their deadlines, what safeguards will be available for evidence or administrative difficulties, and whether the consequences are proportionate. These concerns do not establish criminal fraud."
      ],
      [
        "Why the government is making the change",
        "The Home Office describes the reform as the first stage of earned settlement, intended to recognise economic contribution, integration and compliance. Its approach retains an occupation-based five-year pathway for designated public-service professionals and targeted transitional protection for certain existing workers, while imposing a defined assessment window on other five-year options. The wider framework is being introduced in stages."
      ],
      [
        "What applicants should check before applying",
        "Workers should confirm their occupation codes and sponsored employment history, the fifth qualifying anniversary, permission held on 27 January 2027, applicable earnings and going rates, absence history, and the individual deadline. Applications made before 27 January that fall within the commencement saving are assessed under the relevant rules in force on 26 January. Applicants nearing eligibility should check the usual early-application provisions and seek regulated immigration advice before submitting if in doubt. This report concerns the published changes as of 15 December 2026 and is not an individual eligibility assessment."
      ]
    ],
    "eligibility_table": [
      [
        "Worker / occupation",
        "Qualifying period",
        "Salary and main conditions",
        "28-day deadline",
        "If deadline missed or application refused"
      ],
      [
        "Doctors, nurses, midwives, SLTs, physiotherapists, occupational therapists, eligible teachers and social workers (Table 3)",
        "5 years",
        "£25,000 + going rate; entire qualifying period in eligible Table 3 jobs",
        "No",
        "No loss of five-year route under the one-off restriction"
      ],
      [
        "Care workers and senior care workers (6135/6136; relevant former 6145/6146)",
        "5 years if protected",
        "Pre-12 May 2025 application-linked grant; eligible work history; £25,000 current salary and earnings tests + going rate",
        "Yes, subject to expiry-date exception",
        "One-off route lost; normally 10 years unless another basis applies"
      ],
      [
        "Specified Table 3a workers: nursing assistants, dental nurses, teaching assistants and other listed support roles",
        "5 years if protected",
        "Pre-12 May 2025 application-linked grant; qualifying occupational history; £25,000 + going rate",
        "Yes, subject to expiry-date exception",
        "One-off route lost; normally 10 years unless another basis applies"
      ],
      [
        "Other Skilled Workers qualifying on sponsored salary",
        "5 years if eligible",
        "£50,271 + going rate; other settlement conditions",
        "Yes, subject to expiry-date exception",
        "One-off route lost; normally 10 years unless another basis applies"
      ],
      [
        "Other Skilled Workers without a five-year exception",
        "Normally 10 years",
        "Applicable ten-year settlement conditions",
        "Not applicable",
        "Not eligible under the one-off five-year provisions"
      ],
      [
        "Skilled Worker dependant partners",
        "Generally 5 years under current dependant rules",
        "Qualifying dependant residence and principal's settlement status; other conditions",
        "Not introduced by HC 791",
        "Separate dependant rules apply"
      ],
      [
        "Student / Graduate visa holders",
        "Not eligible on those visas for Skilled Worker five-year ILR",
        "Must meet requirements of an applicable settlement route",
        "Not applicable",
        "Separate route rules apply"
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

MEDIA_REPORT = {
    "slug": "bbc-tv-licence-2028-150-household-levy-who-pays",
    "category": "Rule Changes",
    "title": "BBC TV licence changes in 2028 – who pays £150 even without a TV?",
    "abstract": "A household paying £180 would save £30. A neighbour who only watches Netflix on demand could go from paying nothing to £150 under the proposed National Media Licence.",
    "stamp": "2026-12-16T19:18:00Z",
    "sources": [
        [
            "https://www.gov.uk/government/publications/our-national-broadcaster-personal-local-universal-the-bbc-royal-charter-review-white-paper/our-national-broadcaster-personal-local-universal-the-bbc-royal-charter-review-white-paper",
            "BBC Charter Review White Paper, chapter 5 – funding, concessions and collection"
        ],
        [
            "https://www.gov.uk/government/news/first-cut-to-licence-fee-in-history-brings-price-down-for-millions-of-households",
            "Government announcement of 16 December 2026"
        ],
        [
            "https://www.gov.uk/find-licences/tv-licence",
            "GOV.UK guide to current TV licence requirements"
        ]
    ],
    "sections": [
        [
            "Would I pay if I never watch the BBC?",
            "Under the government’s plan announced on 16 December, yes, unless an exemption applies. The charge would follow the household, regardless of whether anyone owns a television, watches live sport or opens BBC iPlayer. Two adults sharing one household would face one standard £150 bill between them."
        ],
        [
            "What do I need to pay today?",
            "The announcement does not create a bill today. You still need a licence to watch or record live TV on any channel or streaming service, or to use BBC iPlayer. Watching a film on Netflix on demand alone does not require one. Watching a live match on the same service does."
        ],
        [
            "Who saves money and who loses out?",
            "Ministers estimate that 23 million existing licence payers would benefit. At the standard colour rate, £180 a year becomes £150, a saving of £2.50 a month. For someone who legally pays nothing today and would owe the full household levy, the extra cost is £12.50 a month. That one new bill equals the savings of five full-rate households."
        ],
        [
            "Who qualifies for the £100 basic rate?",
            "The government has yet to decide. It plans to consult on help for people who cannot use the full range of BBC services, including those without digital access. An introductory offer for under-25s and hardship support are also under consideration. Being under 25 alone does not guarantee a £100 bill."
        ],
        [
            "Will pensioners still get a free TV licence?",
            "The White Paper promises to keep free licences for people aged 75 or over receiving Pension Credit. It also retains the 50% discount for registered blind or severely sight-impaired people and reduced fees for eligible residents in qualifying accommodation, including some care homes."
        ],
        [
            "Who gets the money and who checks payments?",
            "TV Licensing would collect the National Media Licence directly from households to fund the BBC. Ministers want the BBC to verify licence status on iPlayer and review how TV Licensing’s enforcement affects households. The government has yet to publish the detailed enforcement arrangements or a date for iPlayer checks."
        ],
        [
            "When would the new household levy start?",
            "The new BBC Charter is expected to take effect on 1 January 2028. Parliament still needs to pass legislation for the universal licence fee. Ministers plan a phased transition, so the Charter date alone does not tell a newly liable household when its first payment would be due. The proposed £150 starting rate would rise with inflation."
        ],
        [
            "UK Live Brief opinion | Is it fair to charge non-viewers?",
            "The BBC’s strongest argument is that anyone can benefit from local reporting, emergency broadcasts and educational programmes. But consider the family that gave up live TV to cut its bills. It followed the rules and saved £180. Under this plan, that same choice could save it nothing. Ministers should explain why a household on a tight budget that rarely uses the BBC should pay the same £150 as one that uses it every day. Publishing the criteria for the £100 rate would be a start."
        ]
    ]
}

def make_row(story,site):
    photo=dict(FALLBACK_PHOTOS[story["category"]])
    local="assets/news-photos/"+identifier(photo["image_url"])+".webp"
    if (site/local).is_file():
        photo["image_local"]=local
    return dict(title=story["title"],category=story["category"],source="UK Live Brief",
        url=story["sources"][0][0],article_path="stories/"+story["slug"]+".html",
        published_at=story.get("stamp",STAMP),abstract=story["abstract"],brief=story["abstract"],
        editorial_ready=True,kind="Original source-checked news",**photo)

ILR_LAYOUT_CSS = """
.newspaper-edition:has(.ilr-deadline-story) .primary-nav__inner{min-width:0;max-width:100%;overflow-x:auto;justify-content:flex-start}
.newspaper-edition:has(.ilr-deadline-story) .edition-quick-nav__inner{min-width:0;max-width:100%;overflow-x:auto}
.newspaper-edition .ilr-deadline-story{width:min(1120px,calc(100% - 64px));margin-inline:auto;padding-bottom:64px;min-width:0}
.newspaper-edition .ilr-deadline-story .story-breadcrumb{max-width:900px;margin:20px auto 28px}
.newspaper-edition .ilr-deadline-story .article-header{max-width:900px;margin-inline:auto;text-align:left}
.newspaper-edition .ilr-deadline-story .article-header h1{font-size:clamp(34px,4.5vw,60px);line-height:1.12;margin:18px 0;overflow-wrap:break-word}
.newspaper-edition .ilr-deadline-story .article-deck{max-width:none;margin-bottom:20px}
.newspaper-edition .ilr-deadline-story .article-byline{margin-bottom:0}
.newspaper-edition .ilr-deadline-story .article-figure{width:100%;max-width:900px;margin:28px auto 38px}
.newspaper-edition .ilr-deadline-story .article-figure img{height:clamp(220px,38vw,430px);object-fit:cover}
.newspaper-edition .ilr-deadline-story .article-layout{display:block;width:100%;min-width:0}
.newspaper-edition .ilr-deadline-story .article-body{width:100%;max-width:780px;margin:0 auto;min-width:0;text-align:left}
.newspaper-edition .ilr-deadline-story .article-body h2{font-size:clamp(25px,3vw,34px);line-height:1.2;margin:34px 0 12px;overflow-wrap:break-word}
.newspaper-edition .ilr-deadline-story .article-body h2:first-child{margin-top:0}
.newspaper-edition .ilr-deadline-story .article-body p{font-size:16px;line-height:1.8;margin:0 0 20px}
.newspaper-edition .ilr-deadline-story .article-body ul{padding-left:1.4em;margin:0 0 20px}
.newspaper-edition .ilr-deadline-story .article-body li{margin-bottom:8px;overflow-wrap:anywhere}
.newspaper-edition .ilr-deadline-story .article-body a{text-decoration:underline;text-underline-offset:3px}
.newspaper-edition .ilr-deadline-story .ilr-comparison{margin:48px auto 0;padding-top:26px;border-top:2px solid #29251f;width:100%;min-width:0;text-align:left}
.ilr-comparison h2{font:650 clamp(25px,3vw,36px)/1.2 'Newsreader',Georgia,serif;margin:0 0 20px;color:#29251f}
.ilr-comparison .ilr-table{max-width:100%;min-width:0;border-collapse:collapse;table-layout:fixed;width:100%;font:400 14px/1.55 'DM Sans',Arial,sans-serif;color:#332f2a}
.ilr-comparison .ilr-table th,.ilr-comparison .ilr-table td{border:1px solid #d7d0c6;padding:14px 12px;text-align:left;vertical-align:top;overflow-wrap:anywhere}
.ilr-comparison .ilr-table th{background:#29251f;color:#fff;font-weight:700}
.ilr-comparison .ilr-table tbody th{background:#f1ece3;color:#29251f;font-weight:700}
.ilr-comparison .ilr-table tbody tr:nth-child(even) td{background:#f6f3ee}
.ilr-comparison .ilr-table thead th:nth-child(1){width:24%}
.ilr-comparison .ilr-table thead th:nth-child(2){width:12%}
.ilr-comparison .ilr-table thead th:nth-child(3){width:26%}
.ilr-comparison .ilr-table thead th:nth-child(4){width:15%}
.ilr-comparison .ilr-table thead th:nth-child(5){width:23%}
.ilr-comparison .ilr-table-note{font:400 13px/1.6 'DM Sans',Arial,sans-serif;color:#655d52;margin:16px 0 0}
@media(max-width:1100px){
.newspaper-edition .ilr-deadline-story{width:calc(100% - 40px)}
.ilr-comparison .ilr-table,.ilr-comparison .ilr-table tbody{display:block;width:100%}
.ilr-comparison .ilr-table thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.ilr-comparison .ilr-table tbody tr{display:block;border:1px solid #d7d0c6;margin:0 0 16px;background:#fff}
.ilr-comparison .ilr-table tbody th{display:block;border:0;border-bottom:1px solid #d7d0c6;padding:14px;font-size:15px}
.ilr-comparison .ilr-table tbody td{display:grid;grid-template-columns:minmax(100px,35%) minmax(0,1fr);gap:12px;border:0;border-bottom:1px solid #e6e0d7;padding:12px 14px;background:transparent!important}
.ilr-comparison .ilr-table tbody td:last-child{border-bottom:0}
.ilr-comparison .ilr-table tbody td::before{content:attr(data-label);font-weight:700;color:#29251f}
}
@media(max-width:480px){
.newspaper-edition .ilr-deadline-story{width:calc(100% - 32px);padding-bottom:40px}
.newspaper-edition .ilr-deadline-story .article-header h1{font-size:clamp(31px,8.5vw,40px)}
.newspaper-edition .ilr-deadline-story .article-body p{font-size:15px;line-height:1.75}
.newspaper-edition .ilr-deadline-story .article-figure{margin:22px auto 26px}
.newspaper-edition .ilr-deadline-story .article-figure img{height:220px}
.ilr-comparison .ilr-table tbody td{grid-template-columns:1fr;gap:4px}
}
"""

def eligibility_table(story):
    rows=story.get("eligibility_table",[])
    if not rows:
        return ""
    headings=rows[0]
    return ('<section class="ilr-comparison" aria-labelledby="ilr-comparison-title"><h2 id="ilr-comparison-title">Five-year versus ten-year ILR: eligibility at a glance</h2>'+
            '<table class="ilr-table" role="table" aria-labelledby="ilr-comparison-title"><thead role="rowgroup"><tr role="row">'+
            ''.join('<th scope="col" role="columnheader">'+escape(cell)+'</th>' for cell in headings)+
            '</tr></thead><tbody role="rowgroup">'+
            ''.join('<tr role="row"><th scope="row" role="rowheader">'+escape(row[0])+'</th>'+
                    ''.join('<td role="cell" data-label="'+escape(headings[k],quote=True)+'">'+escape(cell)+'</td>' for k,cell in enumerate(row[1:],1))+'</tr>' for row in rows[1:])+
            '</tbody></table><p class="ilr-table-note">All five-year routes remain subject to the other applicable settlement requirements.</p></section>')

def article(story,row):
    e=escape
    category=row["category"]
    href=HOST+row["article_path"]
    day=date.fromisoformat(row["published_at"][:10]).strftime("%d %B %Y")
    body=('<div class="container'+(' ilr-deadline-story' if story.get("eligibility_table") else '')+'"><nav class="story-breadcrumb"><a href="../">Home</a> › '
          '<a href="../categories/'+news.TOPICS[category]+'.html">'+e(category)+'</a></nav>'
          '<header class="article-header"><div class="article-meta"><span>'+e(category.upper())+
          '</span><span>'+day.upper()+' · LATE EDITION</span></div><h1>'+e(row["title"])+
          '</h1><p class="article-deck">'+e(row["abstract"])+'</p><p class="article-byline">'+e(story.get("author","UK Live Brief editorial desk"))+' · '+day+'</p></header>'+
          news.photo_html(row)+'<div class="article-layout"><div class="article-body">'+
          ''.join('<h2>'+e(h)+'</h2><p>'+e(p)+'</p>' for h,p in story["sections"])+
          '<h2>Sources and verification</h2><ul>'+
          ''.join('<li><a href="'+e(u,quote=True)+'" target="_blank" rel="noopener noreferrer">'+e(label)+'</a></li>' for u,label in story["sources"])+
          '</ul><p>Source-based reporting, checked on '+day+'. For corrections, contact our <a href="../contact.html">newsroom</a>.</p></div></div>'+eligibility_table(story)+'</div>')
    schema={"@context":"https://schema.org","@type":"NewsArticle","headline":row["title"],
            "description":row["abstract"],"datePublished":row["published_at"],"dateModified":row["published_at"],
            "author":{"@type":"Person","name":story["author"]} if story.get("author") else {"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"},
            "mainEntityOfPage":href,"image":row["image_url"],"isBasedOn":[u for u,_ in story["sources"]]}
    page=news.template(row["title"],row["abstract"],body,canonical=href,social_image=row["image_url"],article_schema=schema)
    if story.get("eligibility_table"):
        page=page.replace("</head>","<style>"+ILR_LAYOUT_CSS+"</style></head>",1)
    return page

def cards(rows,prefix,day="15 December"):
    return ('<section class="container late-edition newspaper-desks" aria-label="'+day+' late edition">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">'+day.upper()+' 2026 / LATE EDITION</span>'
            '<h2>New <em>headlines.</em></h2></div></div><div class="newspaper-desks__grid">'+
            ''.join('<article class="newspaper-desks__card"><span class="section-kicker">'+escape(r["category"].upper())+
            '</span><h3><a href="'+prefix+escape(r["article_path"],quote=True)+'">'+escape(r["title"])+
            '</a></h3><p>'+escape(r["abstract"])+'</p><p><a href="'+prefix+escape(r["article_path"],quote=True)+'">READ REPORT ↗</a></p></article>' for r in rows)+
            '</div></section>')

def publish(site=SITE):
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    reports=[MEDIA_REPORT,*STORIES]
    rows=[make_row(s,site) for s in reports]
    for story,row in zip(reports,rows):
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
    media,rows=rows[0],rows[1:]
    category_page=site/"categories"/(news.TOPICS[media["category"]]+".html")
    category_html=category_page.read_text(encoding="utf-8")
    marker='<section class="container category-results"'
    if media["article_path"] not in category_html:
        category_page.write_text(category_html.replace(marker,cards([media],"../","16 December")+"\n"+marker,1),encoding="utf-8")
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
    print("Late edition published:",len(reports),"original source-checked articles")

if __name__=="__main__":
    publish()

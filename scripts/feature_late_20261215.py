"""Late edition: independently written, source-attributed news, 15–16 Dec 2026.
Fixed publication date; subsequent refreshes must not pretend these stories are new.
Editorial headline preference: lead with a verified risk, cost, deadline, disruption,
or consequence for UK readers where the facts support it. Use urgent, specific
wording; distinguish likely effects from confirmed changes. Never invent a threat,
misstate eligibility, or force a negative angle on a neutral source. Prefer hard-hitting
headlines about real consequences where the evidence warrants them, with clear
conditional wording when a policy remains only a proposal. Apply the Chief Editor's
real portrait to personally signed work, not routine desk reports.
"""
import json
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
try:
    from . import build_articles as news
    from .photo_enrich import FALLBACK_PHOTOS
    from .photo_rights import reviewed_photo, replace_photo, is_reviewed_photo
except ImportError:
    import build_articles as news
    from photo_enrich import FALLBACK_PHOTOS
    from photo_rights import reviewed_photo, replace_photo, is_reviewed_photo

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

BRITAIN = [
    {
        "slug": "uk-under-16-social-media-may-2027-smartphone-guidance",
        "category": "UK News",
        "title": "Under 16 on 26 May 2027? The UK social media accounts your child could lose access to",
        "abstract": "Instagram, TikTok and Discord are among the services ministers expect to be covered. A separate proposal about primary-school children owning smartphones has caused confusion.",
        "stamp": "2026-12-18T10:12:34Z",
        "sources": [
            [
                "https://assets.publishing.service.gov.uk/media/6b23ea91151adcdc01d0ca17/Hope_for_Britain.pdf#page=20",
                "Hope for Britain, full plan (PDF, page 20)"
            ],
            [
                "https://www.gov.uk/government/news/childhood-first-government-raises-social-media-age-to-16-from-may-2027",
                "Government announcement on age checks and services expected to be covered"
            ],
            [
                "https://www.gov.uk/government/news/reclaiming-childhood-young-people-at-heart-of-governments-plan-for-britain",
                "Government proposals on children’s smartphone use"
            ]
        ],
        "sections": [
            [
                "Two children, two different questions",
                "A 15-year-old who turns 16 in June could face a gap in access to a favourite social account in May. For the parents of a nine-year-old asking for a first phone, the question is different. The government is preparing advice about when to give children a smartphone. The account restriction has its own timetable."
            ],
            [
                "What happens on 26 May?",
                "Under regulations laid before Parliament in December, ministers say services covered by the rules will have to check ages and restrict accounts for UK users under 16 from 26 May 2027. The age test concerns the person using the service. Owning a phone or using the family computer does not settle it."
            ],
            [
                "Which apps are on the list?",
                "The government expects the rules to cover YouTube, Instagram, Snapchat, TikTok, Facebook, Reddit, X, Threads, Twitch, Discord and Pinterest. That is its expectation about coverage. Families should check the individual service’s instructions about existing accounts before assuming photos, contacts or messages will disappear."
            ],
            [
                "Is buying a smartphone for a child being banned?",
                "The ten-year plan unveiled on 17 December proposes consulting parents and schools on advice against smartphone ownership at primary age or younger. It creates no purchase ban. Ministers expect to issue wider advice on screen use for ages five to 18 in the new year."
            ],
            [
                "One practical step for families",
                "If a sports team or after-school club sends every fixture change through a social account, ask the organiser for a second way to receive updates. That gives families time to stay in touch before the age checks begin."
            ]
        ]
    },
    {
        "slug": "live-facial-recognition-buses-trains-uk-plan",
        "category": "Politics",
        "title": "Could your face be scanned on the bus? What Britain’s transport plan leaves unanswered",
        "abstract": "Ministers want live facial recognition on buses and trains to help enforce passenger bans. The plan leaves commuters without a route list or a start date.",
        "stamp": "2026-12-18T10:12:33Z",
        "sources": [
            [
                "https://assets.publishing.service.gov.uk/media/6b23ea91151adcdc01d0ca17/Hope_for_Britain.pdf#page=99",
                "Hope for Britain, full plan (PDF, page 99)"
            ],
            [
                "https://www.gov.uk/government/news/prime-minister-launches-hope-for-britain-a-ten-year-plan-to-put-people-and-places-back-in-control",
                "Downing Street’s 17 December announcement"
            ]
        ],
        "sections": [
            [
                "What the plan actually says",
                "The government’s Hope for Britain plan describes two uses for live facial recognition. It backs mobile CCTV vans as part of a local response to serious crime. It also says ministers want to extend the technology to public transport to help keep threatening passengers off services."
            ],
            [
                "What would happen to an ordinary passenger?",
                "Consider a commuter boarding a bus alongside someone barred from travelling. Identifying the banned passenger raises a separate question for everyone else. Which faces would the system compare against a watchlist, and how quickly would it discard information about people who do not match? The transport proposal gives no operating instructions for that journey."
            ],
            [
                "What if the camera gets it wrong?",
                "A possible match could have immediate consequences for a passenger trying to get to work. Before deployment, operators should explain who checks an alert, what evidence staff need before intervening and how a wrongly identified passenger can challenge a decision. Those are questions for the rollout, not a description of an existing national procedure."
            ],
            [
                "What to look for next",
                "Downing Street has promised a clearer legal framework for facial recognition and a public list of police AI tools. For passengers, a route notice explaining when cameras operate and who handles complaints would answer a more immediate question. The announcement alone does not establish that a particular bus or train scans passengers."
            ]
        ]
    },
    {
        "slug": "60bn-council-housing-fund-how-much-new-money",
        "category": "UK News",
        "title": "£60 billion for council housing? £40 billion was already in the plan",
        "abstract": "The new fund adds £20 billion to an existing programme. Families in temporary accommodation face a different question. When will more homes actually be available?",
        "stamp": "2026-12-18T10:12:32Z",
        "sources": [
            [
                "https://assets.publishing.service.gov.uk/media/6b23ea91151adcdc01d0ca17/Hope_for_Britain.pdf#page=73",
                "Hope for Britain, full plan (PDF, page 73)"
            ],
            [
                "https://www.gov.uk/government/news/prime-minister-launches-hope-for-britain-a-ten-year-plan-to-put-people-and-places-back-in-control",
                "Downing Street’s 17 December announcement"
            ]
        ],
        "sections": [
            [
                "Where the £60 billion comes from",
                "The government plans to fold its £40 billion Social and Affordable Homes Programme into a ten-year Council Housing Delivery Fund. Increasing £40 billion by half adds £20 billion. Counting the two programmes separately would inflate the announced total to £100 billion."
            ],
            [
                "When will the extra money arrive?",
                "The plan puts the launch in April 2028. Ministers say they will shift money within existing capital spending plans to finance the increase. Councils can prepare projects before then, but that date tells a family little about when builders will hand over the keys."
            ],
            [
                "Who could benefit?",
                "The fund prioritises homes for social rent. Housing associations as well as councils could deliver them. The plan also allows investment in improving poor-quality properties and helping families move out of unsuitable, expensive temporary accommodation. A pound spent renovating a home will not necessarily produce an extra property."
            ],
            [
                "What should families ask their council?",
                "Look for the number of additional social rent homes, their bedroom sizes and their expected completion dates. A borough might announce a large development while offering very few properties suitable for a family of five. The national funding figure alone cannot predict an individual waiting time."
            ]
        ]
    },
    {
        "slug": "house-of-lords-replacement-senate-next-general-election",
        "category": "Politics",
        "title": "Scrapping the House of Lords could change what your next general election vote decides",
        "abstract": "Andy Burnham wants election votes to shape both chambers of Parliament. Voters are still waiting to hear how those votes would translate into Senate seats.",
        "stamp": "2026-12-18T10:12:31Z",
        "sources": [
            [
                "https://assets.publishing.service.gov.uk/media/6b23ea91151adcdc01d0ca17/Hope_for_Britain.pdf#page=40",
                "Hope for Britain, full plan (PDF, page 40)"
            ],
            [
                "https://www.gov.uk/government/news/prime-minister-launches-hope-for-britain-a-ten-year-plan-to-put-people-and-places-back-in-control",
                "Downing Street’s 17 December announcement"
            ]
        ],
        "sections": [
            [
                "What could change at the ballot box?",
                "A voter choosing a local MP at the next general election could also help determine who sits in the upper chamber. The government wants to replace the House of Lords with a smaller Senate of the Nations and Regions. It intends to use votes cast at that election to determine its membership."
            ],
            [
                "Would everyone get a second vote?",
                "The launch announcement leaves that question open. Using general election votes could mean more than one electoral design. Until ministers publish the proposed ballot and counting method, voters cannot tell whether they would be able to support different parties in the two chambers."
            ],
            [
                "Why the boundaries matter",
                "Imagine a party that finishes second across several neighbouring constituencies. It could win substantial support without securing an MP in any of those seats. Whether that support would earn a Senate seat depends on how votes are grouped and counted. That example illustrates the stakes of the design still to come."
            ],
            [
                "Has the House of Lords been abolished?",
                "No. Ministers intend to introduce legislation during this Parliament and preserve the Commons’ leading role. The questions to watch in the bill include the number of seats for each nation and region and how senators would be chosen."
            ]
        ]
    },
    {
        "slug": "water-bills-failing-companies-public-ownership-plan",
        "category": "Business",
        "title": "Could the government take over your water company and still leave you with a higher bill?",
        "abstract": "Ministers propose taking control of persistent failures. Their plan for water customers includes a new way to challenge prices, with no guarantee of a bill cut.",
        "stamp": "2026-12-18T10:12:30Z",
        "sources": [
            [
                "https://assets.publishing.service.gov.uk/media/6b23ea91151adcdc01d0ca17/Hope_for_Britain.pdf#page=94",
                "Hope for Britain, full plan (PDF, page 94)"
            ],
            [
                "https://www.gov.uk/government/news/prime-minister-launches-hope-for-britain-a-ten-year-plan-to-put-people-and-places-back-in-control",
                "Downing Street’s 17 December announcement"
            ]
        ],
        "sections": [
            [
                "When could a takeover happen?",
                "The proposed Water Bill would set a timetable for a poorly performing company to improve. The regulator would set requirements and work with the supplier. Continued failure after that period could trigger government intervention through a statutory process. A bad year or an individual complaint would not automatically transfer ownership."
            ],
            [
                "Who would run the supplier?",
                "Public ownership is one of three possible destinations. The plan also allows for a mutual or a non-profit organisation. It proposes tighter controls on debt and payments to shareholders for private suppliers, alongside a new regulator to replace Ofwat."
            ],
            [
                "Why a different owner might still mean a bigger bill",
                "A supplier that needs to replace ageing pipes still has to pay for the work after a change of ownership. The cost customers bear will depend on which projects the regulator approves and how they are financed. The announcement contains no automatic household discount."
            ],
            [
                "Who could challenge a price decision?",
                "The plan would give a consumer watchdog power to contest regulators’ pricing decisions on terms comparable to the companies themselves. That would let the watchdog challenge what customers collectively pay for investment. A household disputing a meter reading would still be dealing with a different issue."
            ]
        ]
    },
    {
        "slug": "uk-government-ai-police-register-planning-human-control",
        "category": "Politics",
        "title": "If AI gets a public decision wrong, who can step in? Britain’s plan faces a test",
        "abstract": "Ministers promise faster planning decisions and a public register of police AI tools. The harder question is how someone affected could get a mistake corrected.",
        "stamp": "2026-12-18T10:12:29Z",
        "sources": [
            [
                "https://assets.publishing.service.gov.uk/media/6b23ea91151adcdc01d0ca17/Hope_for_Britain.pdf#page=40",
                "Hope for Britain, full plan (PDF, page 40)"
            ],
            [
                "https://www.gov.uk/government/news/prime-minister-plan-for-britain-will-treat-ai-as-foundational-to-the-economy",
                "Government proposals for human oversight and independent verification"
            ],
            [
                "https://www.gov.uk/government/news/prime-minister-launches-hope-for-britain-a-ten-year-plan-to-put-people-and-places-back-in-control",
                "Downing Street’s 17 December announcement"
            ]
        ],
        "sections": [
            [
                "A decision in a day",
                "Downing Street wants standard planning applications decided within a day. For someone waiting to extend a home, speed could matter. But imagine a system reading an old site plan and flagging the wrong boundary. A fast response is useful only if someone can see the evidence and correct the mistake."
            ],
            [
                "Who takes responsibility?",
                "The government says people must be able to detect mistakes and intervene. Its proposed approach also calls for transparency, independent checks and controls on misuse. A practical test for a council is whether it can identify the officer responsible for reviewing a disputed result and explain how to reach them."
            ],
            [
                "What would a police AI register reveal?",
                "Ministers have promised a public register of AI tools used by police. Knowing which systems a force uses could help residents ask more precise questions. A list of tools alone would not tell someone whether software influenced a specific decision about them."
            ],
            [
                "Three questions to ask",
                "If a public body gives a decision you cannot understand, ask what information it relied on, whether an automated tool influenced the outcome and who can review the evidence. The government’s launch statement sets ambitions for public services. It does not establish a single review process for every agency."
            ]
        ]
    }
]

def series_links(story):
    if story not in BRITAIN:
        return ""
    return ('<nav aria-label="Britain 2036"><h2>More from Britain 2036</h2><ul>'+
        ''.join('<li><a href="'+escape(other["slug"])+'.html">'+escape(other["title"])+'</a></li>'
                for other in BRITAIN if other != story)+'</ul></nav>')

CARE_REPORT = {
    "slug": "uk-ilr-2027-care-workers-25000-overtime-night-pay",
    "category": "Immigration",
    "stamp": "2026-12-18T07:11:07Z",
    "title": "Enough to pay British taxes, but not enough to settle?",
    "abstract": "UK ILR 2027: Even a £1 shortfall against the £25,000 earnings test could jeopardise five-year settlement for eligible care workers. Overtime and night premiums may still leave qualifying pay below the threshold.",
    "sources": [
        [
            "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/explanatory-memorandum-to-the-statement-of-changes-in-immigration-rules-hc-791-10-december-2026-accessible",
            "Home Office explanation of the one-off opportunity and exceptions, paragraphs 5.8 to 5.14"
        ],
        [
            "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026-accessible",
            "HC 791, Skilled Worker rules SW 19.2, SW 21 and SW 23A"
        ],
        [
            "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-skilled-worker",
            "Appendix Skilled Worker, pay included and excluded under SW 14"
        ],
        [
            "https://www.gov.uk/national-minimum-wage-rates",
            "GOV.UK minimum wage rates for April 2026 and April 2027"
        ]
    ],
    "sections": [
        [
            "Could you be £1 short? Check your contract first",
            "If your contract guarantees £25,000 a year, your payslip might show £12.82 as a rounded hourly equivalent. That figure alone does not prove a shortfall. If payroll actually pays exactly £12.82 for 1,950 hours, however, basic earnings come to £24,999. One penny more per hour brings the total to £25,018.50. Check both your annual guarantee and what you earned in the relevant 12 months."
        ],
        [
            "Who risks another five years?",
            "From 27 January 2027, the extra earnings check applies to care workers and senior care workers relying on Row A of the five-year Skilled Worker settlement rules. Their qualifying period must include permission linked to an application made before 12 May 2025. The job codes and sponsorship history also matter. Working in a care home alone does not put someone in this group."
        ],
        [
            "The 28-day ILR trap: Could a £1 shortfall turn five years into ten?",
            "First check which deadline applies. Some care workers have longer than 28 days. If you completed five years by 27 January 2027 or reach that milestone during the immigration permission you held on that date, you can also apply by the expiry of that permission. Otherwise, the usual deadline for this group is 28 days after completing five qualifying years. Those 28 days do not extend your visa. A £1 shortfall alone does not automatically add five years. The risk is losing the one-off route through a refusal or a missed deadline."
        ],
        [
            "How could someone earning £31,284.50 still fall £215.50 short?",
            "Take a hypothetical care worker on 37.5 paid hours a week. At £12.71 an hour for 52 weeks, basic pay comes to £24,784.50. Add £4,000 in overtime and £2,500 in night shift premiums and the worker earns £31,284.50 before tax. Exclude those two extras and the worker is £215.50 below £25,000. This example illustrates the arithmetic. Sponsored jobs can have separate minimum pay requirements."
        ],
        [
            "Why a pay rise can come too late",
            "The sponsor must confirm qualifying current and continuing pay of at least £25,000 and the relevant going rate. An employed Row A applicant must also show £25,000 in qualifying earnings from their sponsor in the 12 months ending on the application date. A rise today cannot change what the worker earned last winter. The separate Row B route for certain health and education workers does not impose this same retrospective test."
        ],
        [
            "Does night work count towards ILR?",
            "Basic pay for contracted night hours can count. A separate enhancement for working nights is excluded, even when guaranteed. The rules also exclude overtime and bonuses. For example, if a payslip shows £13 basic pay plus a £2 night premium, use the £13 basic rate for an initial check. Ask payroll to explain how it records any fixed night rate."
        ],
        [
            "Will the April 2027 rise close the gap?",
            "For workers aged 21 and over, the National Living Wage rises to £13.21 in April. A full year at that rate on 37.5 paid hours a week gives £25,759.50. But ten equal months at £12.71 and two at £13.21 give only £24,947. Actual pay periods matter. The published settlement rules specify £25,000 and contain no automatic April increase to that figure."
        ],
        [
            "What to check before submitting",
            "A Skilled Worker settlement refusal on an application made from 27 January 2027 can close this one-off route. Missing the applicable deadline can also mean another five qualifying years. Ask payroll for a breakdown of basic pay, enhancements and overtime covering the exact 12 months. Compare it with your contract, sponsorship record and visa expiry date. Certain permitted absences can change the calculation. If the figures are close or you changed sponsors, seek advice from a regulated immigration adviser or solicitor before applying or delaying."
        ]
    ]
}

DECEMBER_17 = [
    {
        "slug": "60p-rail-fare-cap-2027-free-bus-travel-england",
        "category": "UK News",
        "title": "UK train fare cap 2027: who could save £97 on an Anytime ticket?",
        "abstract": "The government plans to cap long-distance Anytime fares at 60p a mile. Families in England will have to wait longer for free bus travel for 16 and 17-year-olds.",
        "stamp": "2026-12-17T11:50:56Z",
        "sources": [
            [
                "https://www.gov.uk/government/news/pms-10-year-plan-for-britain-end-to-rip-off-rail-fares-and-free-bus-travel-for-16-and-17-year-olds-17-december-2026",
                "Prime Minister’s Office, transport plans announced on 17 December 2026"
            ]
        ],
        "sections": [
            [
                "Who stands to save the most?",
                "A passenger heading to a job interview tomorrow may have little choice about which train to catch. That is where the new fare cap could make a difference. The government says it will apply to long-distance Anytime tickets, including those bought at the last minute, when cheaper Advance tickets can be hard to find."
            ],
            [
                "How much cheaper could a ticket be?",
                "Ministers put the saving on a Brighton to Manchester Anytime single at £97. Their Oxford to Newcastle example cuts £54 from a single, while the London to Bristol Anytime fare could halve. Those figures compare flexible fares. A passenger who usually buys an Advance ticket cannot assume the same saving."
            ],
            [
                "What would 60p a mile mean?",
                "For a journey priced over 150 miles, the proposed ceiling would work out at £90. A ceiling sets the most a passenger would pay for a qualifying fare. It gives no discount on a ticket already below that amount."
            ],
            [
                "When do the changes start?",
                "Ministers plan to introduce the cap when Great British Railways launches in 2027. They estimate that five million journeys a year will cost less. The announcement gives no exact launch date, so passengers booking Christmas travel this week should compare the fares currently on sale."
            ],
            [
                "When does free bus travel start for 16 and 17-year-olds in England?",
                "The separate offer covers 16 and 17-year-olds in England from April 2028. A teenager who turns 18 before then will miss out under the announced age limits. Families planning for college next September should bear that gap in mind."
            ]
        ]
    },
    {
        "slug": "dvsa-driving-test-strike-17-december-rebooking-expenses",
        "category": "Rule Changes",
        "title": "DVSA driving test strike on 17 December: cancellations, rebooking and expenses",
        "abstract": "DVSA says learners should turn up unless told otherwise. Some early or late tests could also be disrupted from Friday 18 December.",
        "stamp": "2026-12-17T11:50:55Z",
        "sources": [
            [
                "https://www.gov.uk/government/news/driving-examiner-strike-17-december-2026",
                "DVSA guidance for the 17 December strike and subsequent overtime ban"
            ]
        ],
        "sections": [
            [
                "Should I go to the test centre?",
                "Yes, unless the Driver and Vehicle Standards Agency tells you to stay away. Some examiners across Great Britain planned to strike on Thursday 17 December. Others may be working as usual. DVSA says it may only know whether a particular appointment can go ahead when the candidate arrives."
            ],
            [
                "What happens if I stay home?",
                "If you miss the appointment without instructions from DVSA, you lose the test fee and must make another booking yourself. The special arrangement for moving a Thursday test in advance closed on Wednesday 16 December."
            ],
            [
                "What if the examiner cannot take my test?",
                "If the strike prevents your car test from going ahead, DVSA will arrange another date and send the details. You get two chances to change the replacement date online. You can also claim eligible expenses through the guide linked in the DVSA notice. Keep receipts for costs you incurred."
            ],
            [
                "Which bookings are different?",
                "Theory tests and tests with private providers are unaffected by this action. If a trainer booked a motorcycle or vocational test and it falls through because of the strike, DVSA will refund the trainer, who must make a fresh booking."
            ],
            [
                "Could Friday’s tests be affected too?",
                "From 18 December some examiners may decline overtime and work only their contracted hours. That puts appointments outside ordinary hours at particular risk. The advice remains to attend unless DVSA contacts you with different instructions."
            ]
        ]
    },
    {
        "slug": "netflix-prime-disney-plus-ofcom-subtitles-2027",
        "category": "Entertainment",
        "title": "New Ofcom streaming rules for 2027: what changes for Netflix, Prime Video and Disney+?",
        "abstract": "Ofcom has set out how streaming services must help viewers choose what to watch. The new standards start in December 2027, with accessibility targets rising over four years.",
        "stamp": "2026-12-17T11:50:54Z",
        "sources": [
            [
                "https://www.ofcom.org.uk/tv-radio-and-on-demand/accessibility/new-standards-for-streaming-services-what-it-means-for-you-as-a-viewer",
                "Ofcom’s guide for streaming viewers, published 16 December 2026"
            ]
        ],
        "sections": [
            [
                "Will every programme have subtitles?",
                "No. Ofcom will measure the share of programme hours with accessibility features. By the end of the four-year rollout, services such as Netflix, Prime Video and Disney+ will need subtitles on at least 80% of those hours. That still leaves room for a favourite series to be unavailable with captions."
            ],
            [
                "How will viewers know what is available?",
                "Services must tell viewers which programmes offer accessibility features. Look for labels such as S for subtitles, AD for audio description or SL for sign language. Ofcom says poor-quality provision will not count towards the targets."
            ],
            [
                "What about viewers with sight loss?",
                "The final targets include audio description for 10% of programme hours. This adds a voice explaining visual details, such as a character silently slipping a key into a pocket. At least 5% of hours must offer signing, either through an interpreter or programmes presented in sign language."
            ],
            [
                "How will the rules work without a watershed?",
                "A child can start an on-demand film at breakfast even if a broadcaster would show it late at night. Ofcom puts more emphasis on warnings and information before viewers press play. The regulator says it will not approve programmes in advance."
            ],
            [
                "Which services are covered?",
                "The standards cover platforms averaging more than 500,000 UK users a month and public service broadcasters’ streaming services. The BBC follows a separate regulatory process. Ofcom expects to explain in early 2027 how viewers will be able to complain about streaming content."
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
            "Would I pay the £150 household levy if I never watch the BBC?",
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
    if story is CHIEF_EDITOR:
        return dict(title=story["title"],category=story["category"],source="UK Live Brief",url=story["sources"][0][0],article_path="stories/"+story["slug"]+".html",published_at=story["stamp"],abstract=story["abstract"],brief=story["abstract"],editorial_ready=True,kind="Chief Editor’s View · Opinion",opinion=True,byline=story["author"],image_url=HOST+CHIEF_EDITOR_ASSET,image_local=CHIEF_EDITOR_ASSET,image_alt="AI-generated conceptual illustration of a care worker outside a closed door",image_credit="UK Live Brief",image_license="Original AI-generated editorial illustration")
    photo=dict(story.get("photo") or FALLBACK_PHOTOS[story["category"]])
    if story is YOUNG_REPORT:
        if not (site/photo["image_local"]).is_file():
            raise FileNotFoundError("Permitted Wiltshire Police photograph is missing")
    else:
        photo=reviewed_photo(photo) or dict(FALLBACK_PHOTOS[story["category"]])
        try:
            from .cache_news_photos import identifier
        except ImportError:
            from cache_news_photos import identifier
        local="assets/news-photos/"+identifier(photo["image_url"])+".webp"
        if (site/local).is_file():
            photo["image_local"]=local
    return dict(title=story["title"],category=story["category"],source="UK Live Brief",
        url=story["sources"][0][0],article_path="stories/"+story["slug"]+".html",
        published_at=story.get("stamp",STAMP),abstract=story["abstract"],brief=story["abstract"],
        editorial_ready=True,kind="Original source-checked news",**({"byline":story["author"]} if story.get("author") else {}),**photo)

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
    opinion=story is CHIEF_EDITOR
    visual=('<figure class="article-figure"><img src="../'+CHIEF_EDITOR_ASSET+'" alt="Conceptual image of an anonymous care worker outside a closed door" style="width:100%;height:auto;object-fit:contain" width="1440" height="810"><figcaption>UK Live Brief · AI-generated conceptual illustration. Not a photograph of an actual refusal.</figcaption></figure>' if opinion else news.photo_html(row))
    if story in NEWS_SWEEP_21:
        visual=visual.replace('</figcaption>',' · Archive photograph; resized for the web and may be cropped in previews. <a href="'+escape(row["image_license_url"],quote=True)+'" rel="noopener noreferrer" target="_blank">'+escape(row["image_license"])+'</a>.</figcaption>',1)
    if story is REFORM_REPORT:
        visual=visual.replace('</figcaption>',' · Archive photograph (June 2024), resized for web; homepage and thumbnail display may crop it. <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener noreferrer" target="_blank">CC0 1.0 public domain dedication</a>.</figcaption>',1)
    body=('<div class="container'+(' ilr-deadline-story' if story.get("eligibility_table") else '')+'"><nav class="story-breadcrumb"><a href="../">Home</a> › '
          '<a href="../categories/'+news.TOPICS[category]+'.html">'+e(category)+'</a></nav>'
          '<header class="article-header"><div class="article-meta"><span>'+e("CHIEF EDITOR’S VIEW · OPINION" if opinion else category.upper())+
          '</span><span>'+day.upper()+' · UK LIVE BRIEF</span></div><h1>'+e(row["title"])+
          '</h1><p class="article-deck">'+e(row["abstract"])+'</p>'+
          (chief_editor_byline("../",day) if story.get("author","").startswith("Adarsh Reni John") else '<p class="article-byline">'+e(story.get("author","UK Live Brief editorial desk"))+' · '+day+'</p>')+'</header>'+
          visual+'<div class="article-layout"><div class="article-body">'+
          ''.join('<h2>'+e(h)+'</h2><p>'+e(p)+'</p>' for h,p in story["sections"])+
          series_links(story)+
          '<h2>Sources and verification</h2><ul>'+
          ''.join('<li><a href="'+e(u,quote=True)+'" target="_blank" rel="noopener noreferrer">'+e(label)+'</a></li>' for u,label in story["sources"])+
          '</ul><p>Source-based reporting, checked on '+day+'. For corrections, contact our <a href="../contact.html">newsroom</a>.</p></div></div>'+eligibility_table(story)+'</div>')
    schema={"@context":"https://schema.org","@type":"OpinionNewsArticle" if opinion else "NewsArticle","headline":row["title"],
            "description":row["abstract"],"datePublished":story.get("original_stamp",row["published_at"]),"dateModified":row["published_at"],
            "author":{"@type":"Person","name":story["author"]} if story.get("author") else {"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"},
            "mainEntityOfPage":href,"image":row["image_url"],"isBasedOn":[u for u,_ in story["sources"]]}
    if story.get("author","").startswith("Adarsh Reni John"):
        schema["author"].update({"name":"Adarsh Reni John","jobTitle":"Chief Editor","url":"https://adarshrenijohn.co.uk/","image":HOST+CHIEF_EDITOR_PORTRAIT})
    page=news.template(row["title"],row["abstract"],body,canonical=href,social_image=row["image_url"],article_schema=schema)
    if opinion:
        image=escape(HOST+CHIEF_EDITOR_ASSET,quote=True)
        page=page.replace('<meta name="twitter:card" content="summary">','<meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="'+image+'"><meta name="twitter:image" content="'+image+'">',1)
    if story.get("eligibility_table"):
        page=page.replace("</head>","<style>"+ILR_LAYOUT_CSS+"</style></head>",1)
    return page

def cards(rows,prefix,day="15 December"):
    return ('<section class="container late-edition newspaper-desks" aria-label="'+day+' late edition">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">'+day.upper()+' 2026 / UK LIVE BRIEF</span>'
            '<h2>New <em>headlines.</em></h2></div></div><div class="newspaper-desks__grid">'+
            ''.join('<article class="newspaper-desks__card"><span class="section-kicker">'+escape(r["category"].upper())+
            '</span><h3><a href="'+prefix+escape(r["article_path"],quote=True)+'">'+escape(r["title"])+
            '</a></h3><p>'+escape(r["abstract"])+'</p><p><a href="'+prefix+escape(r["article_path"],quote=True)+'">READ REPORT ↗</a></p></article>' for r in rows)+
            '</div></section>')

PARKING_REPORT = {
    "slug": "supermarket-parking-rules-21-december-2026-parent-child-bays",
    "title": "Supermarket parking changes on Monday. Can you spend the extra 10 minutes shopping?",
    "category": "UK News",
    "stamp": "2026-12-19T14:00:00Z",
    "abstract": "Drivers looking for a parent and child bay get time to find one under the new private parking code. The clock works differently when you leave.",
    "sections": [
        [
            "What changes on 21 December?",
            "A shopper who drives past a row of full family spaces may have to circle the car park before unloading a buggy. Under the government’s new code, the operator must take account of the time a driver needs to find and reach a suitable space. The examples include drivers looking for family bays and Blue Badge spaces."
        ],
        [
            "Which supermarkets are covered?",
            "The code takes effect on Monday 21 December 2026 on qualifying private land in England, Scotland and Wales. That includes eligible supermarket car parks. Northern Ireland is outside its scope. The government says some standards will have a transition period for enforcement, with details due on the start date."
        ],
        [
            "Two clocks, two different purposes",
            "Take a customer-only supermarket car park. Annex B sets a minimum of five minutes to consider the terms and ten minutes to leave after permitted parking ends. The first period can end early if you accept the terms, for example by buying a ticket. Larger public car parks offering free parking can have different timings."
        ],
        [
            "What if your parking ends at 4pm?",
            "If the ten-minute grace period applies and you have followed the other conditions, you need to be off the site by 4.10pm. Reaching the checkout at 4.10pm leaves no time to load the car and drive out. You cannot combine the arrival and departure periods into a free parking allowance. Designated short-stay locations have no minimum exit grace period under the table."
        ],
        [
            "What to keep if you receive a charge",
            "Check the entrance sign for the time limit and any requirement to validate your registration in store. Keep the receipt and a copy of the notice. If you dispute the timing, explain how long it took to find a bay and when you left, and follow the appeal instructions on the notice."
        ]
    ],
    "sources": [
        [
            "https://www.gov.uk/government/publications/private-parking-code-of-practice",
            "Ministry of Housing, Communities and Local Government • start date, coverage and transition"
        ],
        [
            "https://www.gov.uk/government/publications/private-parking-code-of-practice/private-parking-code-of-practice",
            "Private Parking Code of Practice • section 5 and Annex B, table B.1"
        ]
    ]
}

CHRISTMAS_REPORTS = [
    {
        "slug": "christmas-supermarket-price-war-1p-vegetables-turkey-meat-deals-2026",
        "title": "Christmas supermarket price war: 1p veg and £6.87 turkey — the loyalty-card catch that could cost you more",
        "category": "UK News",
        "stamp": "2026-12-21T07:00:00Z",
        "abstract": "Aldi and Morrisons have cut selected vegetables to a penny. We compare the Christmas offers at Aldi, Lidl, Morrisons, Tesco, Asda and Sainsbury’s, including fresh turkey, pork, beef and lamb.",
        "photo": {
            "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/af/VegetablesSupermarket.jpg/960px-VegetablesSupermarket.jpg",
            "image_source": "https://commons.wikimedia.org/wiki/File:VegetablesSupermarket.jpg",
            "image_credit": "Raysonho @ Open Grid Scheduler / Grid Engine",
            "image_license": "CC0 1.0",
            "image_license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            "image_alt": "Illustrative photograph of fresh vegetables in a supermarket display"
        },
        "sections": [
            [
                "The penny price war",
                "With Christmas just four days away, the most dramatic savings are in the vegetable aisle. Three ordinary ingredients for a roast — carrots, sprouts and parsnips — can cost three pence in total at Aldi. Morrisons matches those prices for More Card members and includes swede. But a low price on a few vegetables does not automatically make an entire shopping basket cheaper."
            ],
            [
                "Vegetables: Aldi — 1p",
                "Aldi’s offer started on 19 December: 1kg carrots, 500g Brussels sprouts and 500g parsnips are each 1p. A 2kg bag of white potatoes and individual red or white cabbages cost 5p each. Four packs of each promotional item are allowed per customer. Offers run to Christmas Eve, subject to availability."
            ],
            [
                "Vegetables: Morrisons — 1p",
                "From 18 to 27 December, More Card members can buy 1kg carrots, 500g parsnips, 500g sprouts and a whole swede for 1p each, online or in shops. The limit is six of each item per customer. Its 1.5kg roasting potatoes are advertised at £1. This is the longest confirmed penny promotion in this comparison."
            ],
            [
                "Vegetables: Lidl, Asda, Tesco and Sainsbury’s",
                "Lidl’s 17 December corporate announcement listed festive vegetables at 5p, while trade publication The Grocer subsequently reported that Lidl had cut selected lines to 1p, with the promotion running from 18 to 24 December. Lidl’s earlier online leaflet showed a different price, so check the current shelf ticket before buying. Asda announced 7p packs including carrots, sprouts, parsnips, broccoli and Maris Piper potatoes from 19 to 24 December. Tesco advertises selected vegetables at 8p with Clubcard; Sainsbury’s seven 8p Nectar lines run through 24 December."
            ],
            [
                "Best vegetable offers in this comparison",
                "For carrots, parsnips and sprouts, Aldi and Morrisons have the lowest directly confirmed pack price, at 1p. Morrisons also offers a 1p swede. For plain white potatoes, Aldi’s published 5p for 2kg is 2.5p per kilogram; Asda’s 7p for 2kg is 3.5p per kilogram and Sainsbury’s 8p for 2kg is 4p per kilogram. These are specific promotions, not a ranking of every supermarket or every potato variety."
            ],
            [
                "Meat: compare the turkey by weight",
                "Aldi advertises a fresh 3kg whole turkey at £6.87 (£2.29/kg), available until 24 December while stocks remain. Tesco advertises £2.35/kg with Clubcard (£7.05 for 3kg). Sainsbury’s standard fresh British whole turkey is £3/kg with Nectar (£9 for 3kg), or £4.50/kg without that discount, between 19 and 24 December. Aldi is the cheapest of these three published whole-turkey prices; check actual pack weight and stock."
            ],
            [
                "Meat: beef, lamb and pork",
                "Asda’s seasonal announcement lists beef joints at £5.47/kg, whole lamb legs at £5.92/kg and pork leg joints at £2.87/kg. That would work out at £10.94, £11.84 and £5.74 respectively for a 2kg joint. These are useful advertised offers for shoppers who do not want turkey, but the press announcement does not establish the precise dates or availability of every meat promotion. Verify the live offer in your branch. We have not independently established a market-wide cheapest beef, lamb or pork retailer."
            ],
            [
                "Trimmings and total dinner cost",
                "Aldi calculates an £8.05 basic dinner for eight, including its £6.87 turkey, the listed vegetables, stuffing, gravy and Yorkshire puddings. Tesco’s reported comparable basket is £8.47 for eight. Sainsbury’s advertises a £11.51 basket for up to ten with Nectar; its 24-pack of pigs in blankets is £4 with Nectar until 24 December. These are retailer-defined baskets, not identical recipes; exclude travel, cooking energy, drinks and optional extras."
            ],
            [
                "Before making a separate supermarket trip",
                "If the nearest shop has the meat and vegetables you need, travelling elsewhere to save a few pence may cost more than it saves. Check loyalty-card requirements before checkout, buy only what you can use and check meat use-by dates. Prices are advertised UK offers, checked on 21 December, and may vary by store or availability."
            ]
        ],
        "sources": [
            [
                "https://www.aldipresscentre.co.uk/product-news/aldi-announces-festive-super-six-deal-and-christmas-dinner-for-just-1-36-per-person-cheaper-than-any-other-supermarket/",
                "Aldi UK press office — vegetable and turkey prices"
            ],
            [
                "https://www.morrisons-corporate.com/media-centre/corporate-news/christmas-dinner-just-got-cheaper-morrisons-slashes-prices-on-four-british-festive-veg-favourites-to-just-1p/index.html",
                "Morrisons — dates, More Card terms and pack limits"
            ],
            [
                "https://corporate.lidl.co.uk/press-release-content/2026/lidl-gb-places-record-christmas-order-with-british-growers-as-festive-veg-demand-surges",
                "Lidl GB — earlier 5p promotion announcement"
            ],
            [
                "https://www.thegrocer.co.uk/news/aldi-lidl-and-morrisons-drop-christmas-veg-to-just-1p-in-new-low/727042.article",
                "The Grocer — subsequent reported Lidl price reduction"
            ],
            [
                "https://www.lidl.co.uk/c/store/pick-of-the-week/a10089839",
                "Lidl — check current weekly offers"
            ],
            [
                "https://corporate.asda.com/newsroom/2026-10-12/asda-to-offer-uks-lowest-priced-christmas-veg-at-just-7p-per-pack",
                "Asda — published vegetable and meat deals"
            ],
            [
                "https://www.tescoplc.com/tesco-unveils-a-cracker-of-a-christmas-dinner-deal-to-feed-the-family-for-just-over-1-a-head",
                "Tesco — Christmas dinner comparison"
            ],
            [
                "https://corporate.sainsburys.co.uk/news/press-releases/sainsbury-s-unwraps-great-christmas-value-with-13-off-british-turkey-and-festive-veg-for-8p-with-nectar/",
                "Sainsbury’s — Nectar prices and conditions"
            ]
        ]
    },
    {
        "slug": "energy-bills-january-2027-100-payment-council-tax-bands",
        "title": "January energy bill shock: 26% price cap rise — who could miss out on the £100 payment?",
        "category": "UK News",
        "stamp": "2026-12-21T06:59:00Z",
        "abstract": "The January energy price cap is set to climb to an annualised £2,166 for a typical dual-fuel direct-debit household. The separate £100 payment has a council tax eligibility test in England.",
        "photo": {
            "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e7/Electric_meter_-Broomfield_Road%2C_Coventry%2C_England-16Jan2014.jpg/960px-Electric_meter_-Broomfield_Road%2C_Coventry%2C_England-16Jan2014.jpg",
            "image_source": "https://commons.wikimedia.org/wiki/File:Electric_meter_-Broomfield_Road,_Coventry,_England-16Jan2014.jpg",
            "image_credit": "Gwydion M. Williams (resized illustrative photo)",
            "image_license": "CC BY 2.0",
            "image_license_url": "https://creativecommons.org/licenses/by/2.0/",
            "image_alt": "Illustrative photograph of a domestic electricity meter in Coventry"
        },
        "sections": [
            [
                "Why January matters",
                "Ofgem’s new price cap applies from 1 January through 31 March 2027. Its annualised illustration for a typical gas-and-electricity customer paying by direct debit is £2,166, compared with £1,723 previously — a difference of £443 at equivalent usage if those rates remained in force for a full year. The increase affects default tariffs in Great Britain; it is not a maximum total bill, and the cap is reviewed quarterly."
            ],
            [
                "The £100 payment has a different test",
                "The government's separate one-off payment is directed at households in England whose main or only home falls within council tax bands A, B, C or D on 4 January 2027. Around 20 million households are expected to qualify. It is one payment per eligible property household, not £100 per resident. Wales, Scotland and Northern Ireland receive funding for equivalent support, but their arrangements are separate."
            ],
            [
                "What to do if you pay by direct debit",
                "The government says eligible households should generally receive the money directly from their council, using existing council tax direct-debit details. Those without a direct debit may be invited to give payment information. Check your council’s official website independently rather than trusting a text message or unsolicited link. If bank details are not provided by 1 March, the council can apply a credit to your council tax account."
            ],
            [
                "What about higher council tax bands?",
                "Properties in bands E to H are outside the main scheme. A separate £100 million discretionary fund is intended to help households in greatest need that do not qualify automatically. Some exempt households in qualifying bands can still receive support, including eligible student-only households. If your landlord is liable for council tax on a house in multiple occupation, the main payment is not made for that property; ask your council about discretionary support."
            ],
            [
                "A £100 payment does not cancel a 26% cap rise",
                "The annualised figures are a way of comparing rates, not a forecast of what every household will pay in 2027. Fixed-rate customers do not face this cap increase during their current fixed term. Check your actual tariff, unit rates, standing charges, usage and any exit fee before deciding whether to switch. Verify your council tax band and the official payment criteria now."
            ]
        ],
        "sources": [
            [
                "https://www.gov.uk/government/publications/household-energy-payment-2027-factsheet-for-households/household-energy-payment-2027-factsheet-for-households",
                "Government — Household Energy Payment eligibility and delivery"
            ],
            [
                "https://www.gov.uk/government/news/millions-urged-to-take-steps-to-receive-100-household-energy-payment-from-government-they-are-entitled-to-this-winter",
                "Government — 16 December payment announcement"
            ],
            [
                "https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027",
                "Ofgem — January to March price cap and typical bill"
            ]
        ]
    },
    {
        "slug": "christmas-train-disruption-2026-redhill-gatwick-birmingham-paddington",
        "title": "Christmas rail disruption warning: closures threaten journeys to Gatwick, Birmingham and Paddington",
        "category": "UK News",
        "stamp": "2026-12-21T06:58:00Z",
        "abstract": "Major engineering work is already disrupting Redhill and Reigate, with Birmingham New Street and London Paddington affected later in the festive period. Here are the key dates.",
        "sections": [
            [
                "Redhill and Reigate: disruption is already under way",
                "The Redhill engineering project began on Sunday 20 December and continues through 3 January. Services that would go through Redhill station itself are replaced by buses. Some services on the fast tracks between Purley and Earlswood continue. GWR’s Reigate to Gatwick and Reigate to Redhill journeys use replacement buses on specified dates; no GWR trains or replacement buses operate on 25 or 26 December."
            ],
            [
                "Birmingham New Street: five days without trains",
                "National Rail says New Street is scheduled to have no trains from 24 to 28 December inclusive. Passengers heading into Birmingham should check alternative stations and their operator’s special timetable, particularly if connecting to another train."
            ],
            [
                "Paddington and Heathrow: after Christmas",
                "Between 27 December and 3 January, engineering work near Slough will alter journeys to or from Paddington on routes including the Thames Valley, western England and South Wales. Services between Paddington and Heathrow are affected until 30 December. That is a disruption notice, not a blanket claim that all services to the airport will stop."
            ],
            [
                "Waterloo and Liverpool Street",
                "Waterloo has a reduced or changed timetable on 27 and 28 December. Greater Anglia services between Liverpool Street and Shenfield are affected from 27 December to 3 January, with alternative services and Elizabeth line changes."
            ],
            [
                "What to check before leaving",
                "Enter the date and destination in National Rail's journey planner rather than relying on your usual weekday train time. Airport passengers should allow additional transfer time, check whether buses accept their ticket and plan how to travel if the last train is cancelled. Recheck shortly before leaving because festive timetables can change."
            ]
        ],
        "sources": [
            [
                "https://www.nationalrail.co.uk/travel-information/christmas/",
                "National Rail — Christmas and New Year engineering dates"
            ],
            [
                "https://www.nationalrail.co.uk/engineering-works/reigate-redhill-gatwick-20261219/",
                "National Rail — detailed Redhill, Reigate and Gatwick replacement services"
            ],
            [
                "https://www.nationalrail.co.uk/travel-information/christmas-eve-last-trains/",
                "National Rail — Christmas Eve last direct trains"
            ],
            [
                "https://www.nationalrail.co.uk/travel-information/airport-train-travel-on-bank-holidays/",
                "National Rail — airport travel over the holidays"
            ]
        ],
        "photo": {
            "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bf/GWR_Hitachi_train_at_Paddington_Station%2C_London.jpg/960px-GWR_Hitachi_train_at_Paddington_Station%2C_London.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
            "image_source": "https://commons.wikimedia.org/wiki/File:GWR_Hitachi_train_at_Paddington_Station,_London.jpg",
            "image_credit": "Vouliagmeni",
            "image_license": "CC BY-SA 4.0",
            "image_alt": "Illustrative photograph: GWR Hitachi train at Paddington Station, London.jpg",
            "image_license_url": "https://creativecommons.org/licenses/by-sa/4.0",
            "image_label": "Illustrative photograph — not an actual image of this specific news event"
        }
    }
]


NEWS_SWEEP_21 = [
    {
        "slug": "uk-ilr-50271-salary-hurdle-academic-researchers-december-2026",
        "category": "Immigration",
        "title": "The £50,271 ILR shock: researchers could face another five years in limbo",
        "stamp": "2026-12-21T19:02:00Z",
        "abstract": "University leaders are challenging the new Skilled Worker settlement rules before 27 January 2027. Some researchers face a longer wait for permanent residence, with exceptions that depend on the immigration route and occupation.",
        "photo": {
            "image_url": "https://upload.wikimedia.org/wikipedia/commons/0/0e/Chemistry_Reseach_Laboratory_Entrance.JPG",
            "image_source": "https://commons.wikimedia.org/wiki/File:Chemistry_Reseach_Laboratory_Entrance.JPG",
            "image_credit": "Chemistry Research Laboratory entrance, University of Oxford by M stone / English Wikipedia (2005; resized)",
            "image_license": "CC BY-SA 3.0",
            "image_license_url": "https://creativecommons.org/licenses/by-sa/3.0/",
            "image_alt": "Archive photograph of an Oxford research laboratory entrance; illustrative, not a photograph of the signatories"
        },
        "sections": [
            [
                "Another five years of uncertainty?",
                "A researcher planning a future in Britain could face a very different settlement timetable under the first phase of the government’s earned settlement framework. Universities warn that uncertainty over permanent status could make it harder to attract and retain academic workers, particularly those early in their careers."
            ],
            [
                "What changes on 27 January 2027",
                "The Home Office memorandum introducing HC 791 states that the usual Skilled Worker settlement period will become ten years. The five-year pathway remains available for workers paid at least £50,271 by their sponsor, subject to the other requirements and the applicable one-off application rules. Certain listed public service occupations at degree level or above can also retain a five-year route. Not every academic is subject to the same immigration conditions; other routes including Global Talent have separate requirements."
            ],
            [
                "Universities ask for protection",
                "A joint sector statement published by GuildHE calls for research and teaching professionals to be recognised among eligible public service occupations, for existing residents to receive transitional protection, for time on Student and Graduate visas to be reconsidered, and for a proper assessment of the impact on university recruitment. This is a request for changes, not a government concession."
            ],
            [
                "What triggered the latest backlash?",
                "The Guardian reported on 21 December that more than 60 Royal Society fellows planned to write to the Home Secretary, raising concerns over the impact on science. UK Live Brief has not independently obtained that letter; the earlier joint sector statement linked below is publicly available."
            ],
            [
                "What readers should check now",
                "The January changes are the first phase of a wider programme, not confirmation that every existing residence route changes on that date. Check your specific visa, occupation code, sponsored pay, relevant qualifying period and any transitional conditions. Seek regulated immigration advice before changing an application timetable."
            ]
        ],
        "sources": [
            [
                "https://guildhe.ac.uk/news-and-policy-insights/guildhe-raises-concerns-around-earned-settlement-reforms-joint-sector",
                "GuildHE: joint higher education sector statement requesting changes"
            ],
            [
                "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/explanatory-memorandum-to-the-statement-of-changes-in-immigration-rules-hc-791-10-december-2026-accessible",
                "Home Office: HC 791 explanatory memorandum, paragraphs 5.2–5.14"
            ],
            [
                "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026",
                "Home Office: published statement of changes"
            ],
            [
                "https://www.theguardian.com/science/2026/dec/21/uk-researchers-residency-rules-threat-science",
                "The Guardian: reporting of planned Royal Society fellows’ letter, 21 December"
            ]
        ]
    },
    {
        "slug": "burnham-christmas-rough-sleeping-5800-offers-december-2026",
        "category": "Politics",
        "title": "Christmas on the streets? Burnham’s 5,800 offers are no guarantee of a home",
        "stamp": "2026-12-21T19:02:00Z",
        "abstract": "The latest official figures show a rise in people receiving offers of help in England. They do not yet prove that everyone sleeping rough will be housed by Christmas.",
        "photo": {
            "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/34/Andy_Burnham_in_Belfast_-_geograph.org.uk_-_8393829.jpg/960px-Andy_Burnham_in_Belfast_-_geograph.org.uk_-_8393829.jpg",
            "image_source": "https://commons.wikimedia.org/wiki/File:Andy_Burnham_in_Belfast_-_geograph.org.uk_-_8393829.jpg",
            "image_credit": "Andy Burnham in Belfast by Rossographer / Geograph (27 August 2026; resized)",
            "image_license": "CC BY-SA 2.0",
            "image_license_url": "https://creativecommons.org/licenses/by-sa/2.0/",
            "image_alt": "Archive photograph of Andy Burnham in Belfast in August 2026, not today’s announcement"
        },
        "sections": [
            [
                "The Christmas promise faces its test",
                "With Christmas just four days away, the latest figures for the government's rough sleeping programme offer a measure of progress — and a reminder of the difference between making an offer and securing a lasting home. The data published on 21 December covers programme-funded areas in England."
            ],
            [
                "5,800 people received at least one offer",
                "November recorded 5,800 people known to be sleeping rough who received help in the form of at least one offer to leave the streets. That was 75% higher than October. The 8,703 total offers recorded in November are a different measure: they include repeat offers and assistance to some people at risk of homelessness. The department also cautions that better recording may explain some of the increase."
            ],
            [
                "Beds funded, beds occupied",
                "On 30 November, 4,181 places were reported as funded by the programme, with 62% occupied at that point. Areas anticipated 6,399 funded bedspaces by Christmas Day. This is a forecast, not a confirmed Christmas Day result; bedspace numbers are also affected by flexible provision and recording practices."
            ],
            [
                "What has the government promised?",
                "The government's own explanation says the commitment is to make an offer of a route away from rough sleeping, not to guarantee that every person has a permanent home by 25 December. Programme areas said they were confident in meeting the offer pledge. The question for the next release is how many people accepted help, whether it was suitable, and how many remained safely accommodated."
            ],
            [
                "What happens next",
                "The government's factsheet says more complete information will be published in January. Until those outcomes are available, claims that every person has already been housed are premature."
            ]
        ],
        "sources": [
            [
                "https://www.gov.uk/government/publications/rough-sleeping-programme-management-information-november-2026/rough-sleeping-programme-management-information-november-2026",
                "MHCLG: official November 2026 programme figures"
            ],
            [
                "https://www.gov.uk/government/news/rough-sleeping-programme-factsheet-and-mythbuster",
                "MHCLG: scope and definition of the Christmas pledge"
            ],
            [
                "https://www.theguardian.com/society/2026/dec/21/rough-sleepers-offered-route-off-streets-burnham-plan",
                "The Guardian: 21 December reporting and reaction"
            ]
        ]
    },
    {
        "slug": "ukraine-christmas-ceasefire-extension-uncertainty-december-2026",
        "category": "UK News",
        "title": "Christmas ceasefire fears: Ukraine could face renewed fighting after the holiday truces",
        "stamp": "2026-12-21T19:01:00Z",
        "abstract": "Ukraine has announced agreements for three holiday pauses in the war, but Moscow says it is unaware of a formal request to extend them. A durable peace has not been secured.",
        "photo": {
            "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9c/Volodymyr_Zelensky_Official_portrait.jpg/960px-Volodymyr_Zelensky_Official_portrait.jpg",
            "image_source": "https://commons.wikimedia.org/wiki/File:Volodymyr_Zelensky_Official_portrait.jpg",
            "image_credit": "Official portrait of Volodymyr Zelenskyy by President.gov.ua (2019; resized)",
            "image_license": "CC BY 4.0",
            "image_license_url": "https://creativecommons.org/licenses/by/4.0/",
            "image_alt": "Official archive portrait of Ukraine’s President Volodymyr Zelenskyy from 2019"
        },
        "sections": [
            [
                "The holiday agreement",
                "Ukraine’s President Volodymyr Zelenskyy announced on 14 December that negotiations with the United States had produced agreement on three periods of temporary ceasefire covering Christmas, New Year and Christmas observed under the old calendar. He said further work was required to finalise arrangements. The announcement was not a peace treaty."
            ],
            [
                "The next question: can it last?",
                "On 21 December, Anadolu reported that Kremlin spokesman Dmitry Peskov said Moscow was unaware of a formal Ukrainian request to extend the holiday pauses. The Russian spokesman indicated that the agreed pauses were still expected and negotiations could resume after the New Year. That represents Moscow’s stated position, not independent confirmation of compliance."
            ],
            [
                "Kyiv wants more than short pauses",
                "Zelenskyy has publicly expressed a wish for the ceasefire to develop into a broader peace effort. Reuters reported on 18 December that he intended to continue seeking US support and hoped for an extension beyond the holiday periods."
            ],
            [
                "What is still unknown",
                "There is no confirmed agreement that fighting will end permanently once the holidays are over. Readers should distinguish the announced intention to pause hostilities from verified implementation and a sustainable political settlement."
            ]
        ],
        "sources": [
            [
                "https://www.president.gov.ua/en/news/vdalosya-uzgoditi-pripinennya-vognyu-na-tri-periodi-rizdvo-n-107821",
                "President of Ukraine: official address announcing the holiday agreement, 14 December"
            ],
            [
                "https://www.aa.com.tr/en/russia-ukraine-war/russia-says-unaware-of-ukrainian-request-to-extend-holiday-ceasefires/4166074",
                "Anadolu: Kremlin response reported on 21 December"
            ],
            [
                "https://www.reuters.com/world/us/ukraines-zelenskiy-says-he-will-continue-push-us-support-2026-12-18/",
                "Reuters: Zelenskyy’s remarks on US support and extending the pause, 18 December"
            ],
            [
                "https://www.reuters.com/world/europe/russia-says-it-will-observe-ukraine-ceasefire-western-christmas-december-24-25-2026-12-14/",
                "Reuters: Russian confirmation of Christmas pause, 14 December"
            ]
        ]
    },
    {
        "slug": "nhs-62535-ae-twelve-hour-waits-winter-2026",
        "category": "Politics",
        "title": "NHS winter crisis: 62,535 waits for a hospital bed lasted over 12 hours in November",
        "stamp": "2026-12-21T19:01:00Z",
        "abstract": "Official NHS England figures confirm a sharp increase in November’s long admission delays. Liberal Democrats say the annual record has already been exceeded before December is counted.",
        "photo": {
            "image_url": "https://upload.wikimedia.org/wikipedia/commons/9/92/Accident_and_Emergency_Entrance%2C_North_Manchester_General_Hospital_-_geograph.org.uk_-_3879654.jpg",
            "image_source": "https://commons.wikimedia.org/wiki/File:Accident_and_Emergency_Entrance,_North_Manchester_General_Hospital_-_geograph.org.uk_-_3879654.jpg",
            "image_credit": "Accident and Emergency Entrance, North Manchester General Hospital by David Dixon / Geograph (2014; resized)",
            "image_license": "CC BY-SA 2.0",
            "image_license_url": "https://creativecommons.org/licenses/by-sa/2.0/",
            "image_alt": "Archive photograph of North Manchester General Hospital A&E entrance; illustrative, not evidence of waits at this hospital"
        },
        "sections": [
            [
                "The pressure behind the numbers",
                "England recorded 62,535 admission delays lasting more than 12 hours in November, according to NHS England’s official statistics. That is an average of 2,085 per day, 23.5% above the daily figure for November 2025. These are delays after a clinician has decided to admit a patient, rather than the time from their first arrival."
            ],
            [
                "The four-hour performance figure is falling",
                "England’s emergency departments recorded 2,470,936 attendances in November. Across all types of A&E department, 73% of attendances were dealt with within four hours, compared with 74.2% a year earlier. Attendance counts do not necessarily represent different people."
            ],
            [
                "Liberal Democrats challenge the government",
                "The party’s own analysis puts the number of post-decision delays lasting over 12 hours across January to November at 583,574, compared with 554,044 over the whole of 2025. UK Live Brief has cross-checked the November figure against NHS England, but has not independently recalculated the full annual series. Liberal Democrats call for action on corridor care and a £40 million community influenza vaccination programme; these are their proposals, not confirmed government policy."
            ],
            [
                "What comes next",
                "December figures are not yet published. An assessment of the full winter period must wait for official data. The numbers cover England and should not be treated as figures for the entire United Kingdom."
            ]
        ],
        "sources": [
            [
                "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/12/Statistical-commentary-November-2026-SQ21fr.pdf",
                "NHS England: accredited official statistics commentary for November 2026, page 2"
            ],
            [
                "https://www.libdems.org.uk/press/release/worst-year-ever-for-ae-trolley-waits-with-a-month-still-to-go",
                "Liberal Democrats: party analysis, response and proposed actions"
            ],
            [
                "https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/",
                "NHS England data series and methodology"
            ]
        ]
    }
]

YOUNG_REPORT = {
    "slug": "philip-young-life-sentence-24-year-minimum-december-2026",
    "category": "UK News",
    "title": "13 years of betrayal: Philip Young jailed for life for drugging and raping his wife",
    "stamp": "2026-12-21T17:00:00Z",
    "abstract": "The former husband of Joanne Young must serve at least 24 years after a life sentence at Winchester Crown Court. The case exposes prolonged sexual abuse within a marriage and the importance of consent.",
    "photo": {
        # Editorial reproduction permission supplied by Wiltshire Police Press Office, 22 December 2026.
        # Restricted to this sentencing coverage and its editorial previews; not a general reuse licence.
        "image_url": "https://www.uklivebrief.co.uk/assets/editorial/philip-young-wiltshire-police.jpg",
        "image_local": "assets/editorial/philip-young-wiltshire-police.jpg",
        "image_source": "https://www.wiltshire.police.uk/news/wiltshire/news/2026/november-2026/four-men-found-guilty-of-raping-or-sexually-assaulting-joanne-young/",
        "image_credit": "Wiltshire Police",
        "image_license": "Used with permission",
        "image_alt": "Official custody photograph of Philip Young supplied by Wiltshire Police"
    },
    "sources": [
        [
            "https://www.wiltshire.police.uk/news/wiltshire/news/2026/november-2026/four-men-found-guilty-of-raping-or-sexually-assaulting-joanne-young/",
            "Wiltshire Police: official investigation and November 2026 conviction announcement"
        ],
        [
            "https://www.cps.gov.uk/wessex/news/four-men-convicted-sexual-offences-against-joanne-young-legal-first-after-claiming-they",
            "Crown Prosecution Service: convictions and the legal issue of consent, 19 November 2026"
        ],
        [
            "https://www.reuters.com/legal/litigation/uk-man-pelicot-type-rape-case-presented-himself-perfect-husband-court-hears-2026-12-21/",
            "Reuters: reporting from Winchester on the life sentence, 21 December 2026"
        ],
        [
            "https://apnews.com/article/9d716f98d2a652986fb667d054e9fc7a",
            "Associated Press: independent confirmation of the sentence, 21 December 2026"
        ],
        [
            "https://www.gov.uk/leaving-prison/when-someone-can-leave-prison",
            "GOV.UK: release arrangements and parole for life sentences"
        ],
        [
            "https://www.nhs.uk/live-well/sexual-health/help-after-rape-and-sexual-assault/",
            "NHS: confidential help after rape and sexual assault"
        ]
    ],
    "sections": [
        [
            "A life sentence, not a fixed 24-year jail term",
            "Philip Young, 50, received a life sentence at Winchester Crown Court on Monday, 21 December 2026, for offences including rape and sexual abuse of his former wife. Reuters and Associated Press reported that Mr Justice Saini set a minimum term of 24 years. Young cannot expect automatic release after that period; any eventual release would depend on a parole decision assessing public safety."
        ],
        [
            "The abuse hidden behind a marriage",
            "Wiltshire Police says Young admitted 56 offences in total. The investigation established that he had repeatedly sexually abused his wife, including while she was incapacitated, and arranged for other men to commit sexual offences against her. The abuse extended over more than 13 years. Joanne Young chose to waive her legal anonymity. Her choice to speak publicly does not lessen her right to privacy."
        ],
        [
            "Four other men sentenced; one sentence remains due",
            "The CPS confirmed four further men were convicted following a jury trial in November; a fifth had already admitted sexual offences. According to Reuters, four of those five men received prison terms of nine to 14 years on Monday. The remaining defendant, Mohammed Hassan, is due to be sentenced on Tuesday, 22 December. That sentence has not yet been imposed."
        ],
        [
            "Why consent cannot be given by a partner",
            "The prosecution said the other defendants could not substitute a husband's assurances for establishing whether the woman herself was consenting. Consent must be a person's own free choice. Marriage is not consent, and someone who is unconscious cannot give consent. The CPS described the convictions as an unprecedented case in England involving a jury finding multiple defendants guilty in an organised drug-facilitated sexual assault case."
        ],
        [
            "Where survivors can find support",
            "The responsibility for sexual abuse rests with the offender, never the survivor. Anyone affected by rape or sexual assault can seek confidential care and emotional support through an NHS sexual assault referral centre, including without first reporting to police. The NHS guidance linked below explains how to access support. Call 999 if you are in immediate danger."
        ]
    ]
}

REFORM_REPORT = {
    "slug": "reform-uk-farage-five-country-visa-ban-december-2026",
    "category": "Politics",
    "title": "Reform’s visa-ban pledges cover nine countries: Pakistan included, work and family routes could be blocked",
    "stamp": "2026-12-21T18:48:00Z",
    "original_stamp": "2026-12-21T12:48:00Z",
    "abstract": "Separate Reform UK statements name nine countries in proposed visa restrictions, including Pakistan. The pledges are not current immigration law; the existing UK measure for Eritrea is limited to visit visas.",
    "photo": {
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/d/d3/Zia_Yusuf_addresses_Reform_UK_30th_June_2024_-_Birmingham_NEC.jpg",
        "image_source": "https://commons.wikimedia.org/wiki/File:Zia_Yusuf_addresses_Reform_UK_30th_June_2024_-_Birmingham_NEC.jpg",
        "image_credit": "Z979 / Wikimedia Commons (30 June 2024; resized)",
        "image_license": "CC0 1.0",
        "image_license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "image_alt": "Archive photograph of Zia Yusuf addressing a Reform UK event in Birmingham in June 2024, not a photograph of the December 2026 announcement"
    },
    "sources": [
        [
            "https://www.aol.com/articles/reform-ban-visas-migrant-crime-220000000.html",
            "Nigel Farage’s 20 December Telegraph interview, syndicated on AOL: five-country pledge"
        ],
        [
            "https://reformparty.uk/news/zia-yusuf-eritrea-visa-ban-gaslighting-labour",
            "Reform UK’s 11 December statement documenting Zia Yusuf’s six-country pledge"
        ],
        [
            "https://x.com/ZiaYusufUK/status/2131028790587588956",
            "Zia Yusuf’s 10 December post, embedded and reproduced in Reform UK’s official statement"
        ],
        [
            "https://www.thesun.co.uk/news/41465024/visa-applications-ban-five-countries/",
            "Independent reporting of the 20 December five-country announcement"
        ],
        [
            "https://www.gov.uk/government/news/uk-suspends-eritrean-visit-visas-in-first-of-its-kind-action",
            "Home Office: Eritrean visit visas suspended on 10 December 2026"
        ],
        [
            "https://questions-statements.parliament.uk/written-questions/detail/2026-12-14/52719/",
            "17 December parliamentary answer: restriction currently applies to visits only"
        ],
        [
            "https://www.gov.uk/government/news/conviction-data-by-nationality-fact-sheet",
            "Ministry of Justice: data interpretation and limitations"
        ],
        [
            "https://www.gov.uk/government/publications/pnc-conviction-data-by-nationality-adhoc-2020-2025",
            "Ministry of Justice: underlying dataset"
        ],
        [
            "https://www.gov.uk/guidance/immigration-rules",
            "Home Office: current Immigration Rules"
        ],
        [
            "https://www.gov.uk/check-uk-visa",
            "GOV.UK: check the rules for your visa route"
        ]
    ],
    "sections": [
        [
            "Nine countries named across Reform’s visa-ban pledges",
            "Reform UK’s immigration proposals cover nine countries when the lists put forward by Zia Yusuf and Nigel Farage are combined. On 10 December, Yusuf proposed ending visa issuance for nationals of six countries. The party published his announcement the next day. Farage’s five-country pledge, reported on 20 December, overlaps with that earlier list. A social-media graphic provided to UK Live Brief on 21 December combines the lists and attributes them to Yusuf. We could not independently retrieve the precise Instagram post; the nine names below are corroborated by the two separately documented announcements. These are party proposals, not changes to the Immigration Rules."
        ],
        [
            "Which nine countries could face restrictions?",
            "The combined list comprises Afghanistan, Albania, Pakistan, Somalia, Iran, Iraq, Eritrea, Sudan and Syria. Farage’s five-country list covered Afghanistan, Albania, Iran, Iraq and Somalia. Yusuf’s earlier pledge named Eritrea, Pakistan, Somalia, Syria, Afghanistan and Sudan. India was not named in either of these two visa-ban pledges. It would be inaccurate to conclude that India is exempt from all possible future immigration measures."
        ],
        [
            "What could happen to workers, students and families?",
            "If a future government introduced a blanket restriction that covered every visa category, an applicant from an affected country could be prevented from obtaining permission to come to Britain for a job, degree or family reunion even if they otherwise met the requirements. Employers, universities and relatives could face consequences. The exact exceptions, treatment of dual nationals, transitional arrangements and implementation timetable would depend on the final rules. The announcement itself does not cancel anyone’s existing immigration permission."
        ],
        [
            "One restriction is already in force — but it is not the same policy",
            "On 10 December the Home Office announced that it had suspended visit visa issuance to Eritrean nationals because of a dispute over returns cooperation. In a parliamentary answer on 17 December, the department confirmed this measure is currently confined to the visitor route; other visa routes could be considered if the dispute continues. Reform’s statements advocate wider restrictions. There is no enacted nine-country blanket visa ban established by the announcements cited here."
        ],
        [
            "The crime figures have important limitations",
            "Reform has argued that its policies would improve public safety and immigration compliance. The Ministry of Justice’s 18 December fact sheet says the Police National Computer data counts convictions, rather than unique people, and nationality recording is not independently verified. Some individuals recorded as foreign nationals may hold British citizenship. Not all convictions are covered. The figures cannot establish comparative conviction rates or demonstrate an individual’s risk of offending merely from their nationality."
        ],
        [
            "For applicants already planning a move to Britain",
            "Check the official Home Office rules relevant to the route and any new commencement or transitional provisions. Do not treat statements made by a party in opposition as a binding decision on an application. Anyone facing an individual immigration issue can seek advice from a regulated immigration adviser. UK Live Brief will update this report when a verifiable policy change or clarification is announced."
        ]
    ]
}

CHIEF_EDITOR = {
    "slug": "chief-editors-view-ilr-care-workers-215-salary-trap",
    "title": "The £1 Trap: Is Britain scamming its care workers?",
    "category": "Immigration",
    "stamp": "2026-12-21T08:39:00Z",
    "author": "Adarsh Reni John, Chief Editor",
    "abstract": "Editorial opinion: earning £24,999 instead of £25,000 could mean missing an earnings requirement by just £1. With a one-off settlement window, some care workers risk losing their five-year route.",
    "sections": [
        [
            "Five years of work. Five more years of uncertainty?",
            "They have worked, paid taxes and cared for some of Britain’s most vulnerable people. For eligible overseas care workers who have built their lives around five-year settlement, the new rules raise an uncomfortable question: what is the value of a pathway if its salary and timing conditions make it difficult to use? This is my criticism of the policy’s practical fairness, not an accusation of established fraud."
        ],
        [
            "The £1 Trap: could one pound put five years at risk?",
            "At £12.82 per hour for 37.5 paid hours a week over 52 weeks (1,950 hours), actual qualifying basic earnings would be £24,999 — exactly £1 below the £25,000 threshold. At £12.83, the same hours would produce £25,018.50. A payslip showing £12.82 as a rounded equivalent of a guaranteed £25,000 annual salary is not proof of a shortfall. The danger is where actual eligible earnings fall short and the applicant cannot meet the requirement within the applicable one-off window. Being £1 short does not by itself automatically extend settlement by five years; a missed deadline or refusal could close the route, subject to the rules and individual circumstances."
        ],
        [
            "The wider pay gap: a £215.50 example",
            "At 37.5 paid hours a week for 52 weeks, £12.21 an hour produces £23,809.50 gross; £12.71 produces £24,784.50. The latter is £215.50 below £25,000. Reaching £25,000 at those hours requires about £12.8205 an hour, or £12.83 when rounded up to a whole penny. This is an illustrative wage calculation, not evidence that a specific sponsored employee is lawfully paid at that rate. Current sponsorship guidance already requires at least £25,000 annually and £12.82 hourly for the relevant Health and Care visa sponsorship; some earlier grants were made under different thresholds."
        ],
        [
            "The April pay rise may come too late",
            "The government has announced £13.21 per hour for workers aged 21 and above from 1 April 2027. At 37.5 paid hours that annualises to £25,759.50. But the earnings test looks backwards: a hypothetical 52-week period made up of 44 weeks at £12.71 and eight weeks at £13.21 produces only £24,934.50. A worker may have a qualifying current salary yet fall £65.50 short on the historical calculation. A full year at the announced new rate clears the £25,000 general amount at these hours, so it would be inaccurate to claim that everyone reaching five years in 2027 or 2028 will fail. Occupation-specific going rates and other requirements still apply."
        ],
        [
            "Two separate salary tests",
            "HC 791, due to take effect on 27 January 2027, provides transitional five-year access for specified care workers and senior care workers who meet the conditions in SW 21.2, including the pre-12 May 2025 application requirement and qualifying work history. Under SW 23A.3 Row A, they must meet both the applicable salary and going-rate requirements AND show £25,000 of qualifying earnings from sponsored work in the preceding 12 months. The rules contain adjustments for specified unpaid or reduced-pay absences, including eligible maternity or sickness circumstances."
        ],
        [
            "Can extra work rescue the application?",
            "The rules cross-reference SW 14.2, which excludes fluctuating non-guaranteed pay, overtime, bonus and additional shift pay from the calculation. A night premium is therefore not a reliable solution, nor is income from unrelated supplementary work. A genuine increase in qualifying contractual basic pay is a different matter; check the precise pay arrangement with a qualified immigration adviser. The frustration is that a worker may have served extra hours without being able to count the extra pay in the relevant test."
        ],
        [
            "The 28-day window — and the exceptions",
            "For applicants subject to the one-time opportunity, SW 19.2(e) normally requires application within 28 days after completing five qualifying years. An important exception applies when the fifth anniversary falls within the permission held on 27 January 2027, or the applicant has already completed five years on that date: the applicable permission’s expiry date can instead be the deadline. Missing the applicable period, or a refusal of a Skilled Worker settlement application made on or after 27 January 2027, can prevent another application on this one-off pathway. Eligible transitional workers who lose that opportunity may have to complete ten qualifying years. Review or other legal remedies depend on individual circumstances; do not assume that every refusal is unchallengeable."
        ],
        [
            "What the government has not answered",
            "The Home Office says the earnings check is intended to demonstrate sustained contribution and genuine sponsored employment. I want to know how many workers on transitional arrangements are expected to meet the salary and historical earnings tests within their actual application period. What proportion could be excluded because of their pay history or employer circumstances? No verified data supports a claim that 90% will fail, or that any particular percentage will be refused. The government should publish the evidence, including how the risk differs across the 2027 and 2028 cohorts."
        ],
        [
            "The Chief Editor’s view",
            "Britain should measure five years of dedication with a system that is predictable, transparent and realistically achievable. A pay rise should not become a promise that arrives only after the clock has run out. Where employers control pay and hours, workers should not be left carrying all the consequences of changing eligibility rules. I call for a clear assessment of the affected workforce, a realistic opportunity for workers to correct a shortfall and fair transitional protections. The question is not whether everybody will fail; it is whether the government has made five-year settlement genuinely accessible to those it says it is protecting."
        ],
        [
            "Important information for readers",
            "This is commentary, not a finding of fraud or individual immigration advice. The £1 example assumes actual eligible basic pay of £12.82 per hour over 1,950 paid hours; the separate £215.50 example uses the 2026 hourly minimum throughout. Real qualifying pay and deadlines differ. Check your personal permission expiry, occupation code and pay history, and consult an appropriately regulated immigration adviser before submitting or delaying any settlement application."
        ]
    ],
    "sources": [
        [
            "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/explanatory-memorandum-to-the-statement-of-changes-in-immigration-rules-hc-791-10-december-2026-accessible",
            "Home Office explanatory memorandum, paragraphs 5.7–5.14"
        ],
        [
            "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026-accessible",
            "HC 791 — SW 19.2(e), SW 21.2 and SW 23A.3–23A.7"
        ],
        [
            "https://www.gov.uk/national-minimum-wage-rates",
            "Government National Minimum Wage and National Living Wage rates"
        ],
        [
            "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-skilled-worker",
            "Appendix Skilled Worker — SW 14.1 and SW 14.2"
        ],
        [
            "https://www.gov.uk/government/publications/sponsor-a-skilled-worker/workers-and-temporary-workers-sponsor-a-skilled-worker-accessible",
            "Home Office sponsorship guidance — SK4.38"
        ],
        [
            "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-590-14-march-2024/statement-of-changes-to-the-immigration-rules-hc-590-14-march-2024-accessible-version",
            "2024 Immigration Rules — historical salary thresholds"
        ]
    ]
}
CHIEF_EDITOR_ASSET = "assets/editorial/chief-editor-ilr-the-one-pound-trap-20261221.webp"
CHIEF_EDITOR_PORTRAIT = "assets/editorial/adarsh-reni-john.webp"

def chief_editor_byline(prefix, day):
    return news.signed_author_html(prefix,"Chief Editor · "+day)

def chief_editor_panel(row,prefix=""):
    title=escape(row["title"])
    href=prefix+escape(row["article_path"],quote=True)
    return ('<section class="container chief-editor-section newspaper-desks" id="chief-editors-view" aria-labelledby="chief-editor-heading">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">OPINION / UK LIVE BRIEF</span>'
            '<h2 id="chief-editor-heading">Chief Editor’s <em>View.</em></h2></div></div>'
            '<article class="newspaper-desks__card" style="max-width:100%;min-width:0">'+
            chief_editor_byline(prefix,"21 December 2026")+
            '<a href="'+href+'"><img src="'+prefix+CHIEF_EDITOR_ASSET+'" alt="Editorial concept showing an anonymous care worker outside a closed door" '
            'width="1440" height="810" loading="lazy" style="display:block;width:100%;max-width:100%;height:auto"></a>'
            '<p class="section-kicker">EDITORIAL OPINION</p>'
            '<h3><a href="'+href+'">'+title+'</a></h3><p>'+escape(row["abstract"])+'</p>'
            '<p><a href="'+href+'">READ THE CHIEF EDITOR’S VIEW ↗</a></p>'
            '<p>AI-generated conceptual illustration, not a photograph of an actual refusal.</p></article></section>')


def publish(site=SITE):
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    reports=[*NEWS_SWEEP_21,YOUNG_REPORT,REFORM_REPORT,*CHRISTMAS_REPORTS,CHIEF_EDITOR,PARKING_REPORT,*BRITAIN,CARE_REPORT,*DECEMBER_17,MEDIA_REPORT,*STORIES]
    rows=[make_row(s,site) for s in reports]
    # Cache the verified subject photographs for this edition; preserve remote attribution on failure.
    try:
        from .cache_news_photos import download_photo
    except ImportError:
        from cache_news_photos import download_photo
    for row in rows[:len(NEWS_SWEEP_21)+2+len(CHRISTMAS_REPORTS)]:
        if news.approved_custody_photo(row):
            continue
        try:
            _,local=download_photo(row["image_url"])
            if (site/local).is_file():
                row["image_local"]=local
        except (OSError,ValueError) as exc:
            print("Verified remote photo retained:",row["title"],type(exc).__name__)
    # Match photos already fetched with attribution and a checked licence.
    subjects={"supermarket parking":"Traffic_on_Romney","social media":"The_phone_lying","on the bus":"Richmond_-_Traffic_Hub",
              "council housing":"Battersea_Park_Road","house of lords":"Houses_of_Parliament",
              "public decision":"Royal_Courts_of_Justice_2019","train fare":"GWR_Hitachi",
              "driving test":"Traffic_on_Romney","tv licence":"Clock_Tower",
              "taxi licensing":"Richmond_-_Traffic","hydrogen":"Power_lines",
              "trade and ai":"Financial_District_At_Night","family court":"Royal_Courts_of_Justice."}
    for row in rows:
        keyword=next((v for k,v in subjects.items() if k in row["title"].lower()),None)
        if not keyword:continue
        for pic in data["items"]:
            if keyword in str(pic.get("image_source")) and is_reviewed_photo(pic) and pic.get("image_local") and (site/pic["image_local"]).is_file():
                replace_photo(row,reviewed_photo(pic))
                break
    for story,row in zip(reports,rows):
        path=site/row["article_path"]
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(article(story,row),encoding="utf-8")
    paths={r["article_path"] for r in rows}
    sources={r["url"].rstrip("/") for r in rows if not r.get("opinion")}
    # Preserve existing article paths in the feed; avoid removing prior reports.
    data["items"]=rows+[r for r in data.get("items",[]) if r.get("article_path") not in paths and str(r.get("url","")).rstrip("/") not in sources]
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sitemap=site/"sitemap.xml"
    xml=sitemap.read_text(encoding="utf-8")
    for row in rows:
        url=HOST+row["article_path"]
        if url not in xml:xml=xml.replace("</urlset>","<url><loc>"+escape(url)+"</loc></url>\n</urlset>",1)
    sitemap.write_text(xml,encoding="utf-8")
    sweep,rows=rows[:len(NEWS_SWEEP_21)],rows[len(NEWS_SWEEP_21):]
    young,rows=rows[0],rows[1:]
    reform,rows=rows[0],rows[1:]
    christmas,rows=rows[:len(CHRISTMAS_REPORTS)],rows[len(CHRISTMAS_REPORTS):]
    chief,rows=rows[0],rows[1:]
    parking,rows=rows[0],rows[1:]
    series,rows=rows[:len(BRITAIN)],rows[len(BRITAIN):]
    care,rows=rows[0],rows[1:]
    new_rows,rows=rows[:len(DECEMBER_17)],rows[len(DECEMBER_17):]
    def series_panel(items,prefix):
        return (cards(items,prefix,"18 December")
                .replace('18 December late edition','Britain 2036')
                .replace('New <em>headlines.</em>','Britain 2036 <em>What could change?</em>'))
    for topic in sorted({r["category"] for r in series}):
        path=site/"categories"/(news.TOPICS[topic]+".html")
        html=path.read_text(encoding="utf-8")
        marker='<section class="container category-results"'
        if marker in html and 'aria-label="Britain 2036"' not in html:
            panel=series_panel([r for r in series if r["category"]==topic],"../")
            path.write_text(html.replace(marker,panel+"\n"+marker,1),encoding="utf-8")
    for item in [*christmas,parking,care,*new_rows]:
        category_path=site/"categories"/(news.TOPICS[item["category"]]+".html")
        category_html=category_path.read_text(encoding="utf-8")
        marker='<section class="container category-results"'
        if item["article_path"] not in category_html:
            category_path.write_text(category_html.replace(marker,cards([item],"../",date.fromisoformat(item["published_at"][:10]).strftime("%d %B"))+"\n"+marker,1),encoding="utf-8")
    # Each new report has a single canonical page with a credited photo.
    for topic in sorted({r["category"] for r in sweep}):
        path=site/"categories"/(news.TOPICS[topic]+".html")
        html=path.read_text(encoding="utf-8")
        marker='<section class="container category-results"'
        items=[r for r in sweep if r["category"]==topic and r["article_path"] not in html]
        if not items or marker not in html:
            continue
        panel='<section class="container newspaper-desks" aria-label="21 December news desk"><div class="newspaper-desks__heading"><div><span class="section-kicker">21 DECEMBER / UK LIVE BRIEF</span><h2>Latest <em>reports.</em></h2></div></div><div class="newspaper-desks__grid">'
        for item in items:
            href="../"+item["article_path"]
            panel+=('<article class="newspaper-desks__card" style="max-width:100%;min-width:0"><a href="'+escape(href,quote=True)+'"><img src="'+escape(news.photo_src(item,"../"),quote=True)+'" alt="'+escape(item["image_alt"],quote=True)+'" loading="lazy" style="display:block;width:100%;max-width:520px;height:auto"></a>'
                    '<h3><a href="'+escape(href,quote=True)+'">'+escape(item["title"])+'</a></h3><p>'+escape(item["abstract"])+'</p>'+news.category_image_credit(item)+'</article>')
        path.write_text(html.replace(marker,panel+'</div></section>\n'+marker,1),encoding="utf-8")
    # The crime report uses the credited official custody photo under direct editorial permission.
    young_category=site/"categories"/(news.TOPICS[young["category"]]+".html")
    young_html=young_category.read_text(encoding="utf-8")
    young_marker='<section class="container category-results"'
    if young["article_path"] not in young_html and young_marker in young_html:
        href="../"+young["article_path"]
        panel=('<section class="container newspaper-desks" aria-label="Latest UK crime report"><div class="newspaper-desks__heading"><div><span class="section-kicker">UK NEWS</span><h2>Latest <em>report.</em></h2></div></div>'
               '<article class="newspaper-desks__card" style="max-width:100%;min-width:0"><a href="'+escape(href,quote=True)+'"><img src="'+escape(news.photo_src(young,"../"),quote=True)+'" alt="'+escape(young["image_alt"],quote=True)+'" loading="lazy" style="display:block;width:100%;max-width:520px;height:auto"></a>'
               '<h3><a href="'+escape(href,quote=True)+'">'+escape(young["title"])+'</a></h3><p>'+escape(young["abstract"])+'</p>'+news.category_image_credit(young)+'</article></section>')
        young_category.write_text(young_html.replace(young_marker,panel+"\n"+young_marker,1),encoding="utf-8")
    # One canonical report, accessible from both relevant desks; never duplicate the news feed row.
    for topic in ("politics","immigration"):
        category_path=site/"categories"/(topic+".html")
        category_html=category_path.read_text(encoding="utf-8")
        if reform["article_path"] not in category_html:
            marker='<section class="container category-results"'
            href="../"+reform["article_path"]
            photo=news.photo_src(reform,"../")
            panel=('<section class="container reform-news-feature newspaper-desks" aria-label="Latest immigration policy report">'
                   '<div class="newspaper-desks__heading"><div><span class="section-kicker">POLITICS / IMMIGRATION</span><h2>Latest <em>report.</em></h2></div></div>'
                   '<article class="newspaper-desks__card" style="max-width:100%;min-width:0"><a href="'+escape(href,quote=True)+'"><img src="'+escape(photo,quote=True)+'" alt="'+escape(reform["image_alt"],quote=True)+'" loading="lazy" style="display:block;width:100%;max-width:520px;height:auto"></a>'
                   '<h3><a href="'+escape(href,quote=True)+'">'+escape(reform["title"])+'</a></h3><p>'+escape(reform["abstract"])+'</p>'
                   '<p><a href="'+escape(href,quote=True)+'">READ REPORT ↗</a></p>'+news.category_image_credit(reform)+
                   '<p style="font-size:12px">Archive photograph · <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener noreferrer" target="_blank">CC0 1.0 public domain dedication</a>.</p></article></section>')
            if marker in category_html:
                category_path.write_text(category_html.replace(marker,panel+"\n"+marker,1),encoding="utf-8")
    opinion_category=site/"categories"/(news.TOPICS[chief["category"]]+".html")
    opinion_html=opinion_category.read_text(encoding="utf-8")
    opinion_marker='<section class="container category-results"'
    if 'id="chief-editors-view"' not in opinion_html and opinion_marker in opinion_html:
        opinion_category.write_text(opinion_html.replace(opinion_marker,chief_editor_panel(chief,"../")+"\n"+opinion_marker,1),encoding="utf-8")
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
    chief_marker='<section class="container newspaper-desks" id="news-desks"'
    if chief_marker in html and 'id="chief-editors-view"' not in html:
        html=html.replace(chief_marker,chief_editor_panel(chief)+"\n"+chief_marker,1)
        html=html.replace('<a href="./#latest">LATEST REPORTS</a>','<a href="./#chief-editors-view">CHIEF EDITOR’S VIEW</a><a href="./#latest">LATEST REPORTS</a>',1)
        home.write_text(html,encoding="utf-8")
    marker='<section class="container evening-edition newspaper-desks"' if 'aria-label="15 December evening edition"' in html else '<section class="container newspaper-desks" id="news-desks"'
    if marker in html and 'aria-label="15 December late edition"' not in html:
        home.write_text(html.replace(marker,series_panel(series,"")+cards([care],"","18 December")+cards(new_rows,"","17 December")+cards(rows,"")+"\n"+marker,1),encoding="utf-8")
    # Give the fresh newsroom edition prominent home-page visibility until it
    # is no longer fresh. Keep the existing automatic latest and trending feeds.
    if date.today() <= date(2026,12,23):
        html=home.read_text(encoding="utf-8")
        front_marker='<section class="container chief-editor-section newspaper-desks" id="chief-editors-view"'
        if front_marker not in html:
            front_marker='<section class="container newspaper-desks" id="news-desks"'
        if front_marker in html and 'id="newsroom-sweep-21"' not in html:
            panel='<section class="container fresh-newsroom newspaper-desks" id="newsroom-sweep-21" aria-label="Latest newsroom reports"><div class="newspaper-desks__heading"><div><span class="section-kicker">21 DECEMBER 2026</span><h2>From the <em>newsroom.</em></h2></div></div><div class="newspaper-desks__grid">'
            for item in sweep:
                href=item["article_path"]
                panel+=('<article class="newspaper-desks__card" style="max-width:100%;min-width:0"><a href="'+escape(href,quote=True)+'"><img src="'+escape(news.photo_src(item,""),quote=True)+'" alt="'+escape(item["image_alt"],quote=True)+'" loading="lazy" style="display:block;width:100%;max-width:520px;height:auto"></a>'
                        '<span class="section-kicker">'+escape(item["category"].upper())+'</span><h3><a href="'+escape(href,quote=True)+'">'+escape(item["title"])+'</a></h3><p>'+escape(item["abstract"])+'</p>'+news.category_image_credit(item)+'</article>')
            home.write_text(html.replace(front_marker,panel+'</div></section>\n'+front_marker,1),encoding="utf-8")
    for category in sorted({r['category'] for r in rows}):
        path=site/"categories"/(news.TOPICS[category]+".html")
        html=path.read_text(encoding="utf-8")
        marker='<section class="container category-results"'
        if marker in html and 'aria-label="15 December late edition"' not in html:
            path.write_text(html.replace(marker,cards([r for r in rows if r["category"]==category],"../")+"\n"+marker,1),encoding="utf-8")
    print("Late edition published:",len(reports),"original source-checked articles")

if __name__=="__main__":
    publish()

"""30 December desk: original source-checked news; consolidate duplicate official listings."""
import json
import re
from html import escape
from pathlib import Path
try:
    from . import feature_news_20261229 as morning
except ImportError:
    import feature_news_20261229 as morning

SITE=Path(__file__).resolve().parents[1]/'site'
STORIES=json.loads(r'''[
  {
    "slug": "england-bus-fares-disabled-pass-2027-transport-plan",
    "title": "£2 bus fares from January and all-day disabled bus passes from April: DfT sets out 2027 plans",
    "abstract": "The Department for Transport’s new equality plan confirms how previously announced measures are intended to reduce transport barriers in England, alongside a planned accessibility charter.",
    "category": "UK News",
    "region": "England",
    "stamp": "2026-12-30T15:26:32Z",
    "url": "https://www.gov.uk/government/publications/department-for-transport-equality-objectives-2026-to-2030",
    "photo": "Redhill_bus_station_-_geograph.org.uk_-_1799270.jpg",
    "caption": "Archive photograph of buses at Redhill bus station in Surrey, April 2010. It is not a photograph of the 2027 scheme or proof of a particular operator’s participation.",
    "sections": [
      [
        "Two dates for passengers",
        "The Department for Transport published its 2026–2030 equality objectives on 29 December. The plan reiterates that eligible single fares on participating bus services in England outside London are due to be capped at £2 between 1 January and 31 December 2027. From 1 April, the department says eligible disabled bus-pass holders will be able to use their concession at any time of day across England."
      ],
      [
        "Why access matters",
        "The report cites the 2024 National Travel Survey: disabled adults in England averaged 712 trips a year compared with 999 for non-disabled adults. The department says its 2025 rail research also found that disabled users more commonly experienced travel difficulties. It intends to publish an Accessible Travel Charter and work with operators and passenger groups to improve consistency and assistance."
      ],
      [
        "What remains unchanged today",
        "These measures were originally announced in July and August 2026; the new report sets out the delivery objectives and how progress will be assessed. The January and April start dates are distinct. The £2 scheme only covers eligible fares on participating services and does not include London. The all-day concession is for eligible disabled pass holders, not every older-person pass holder. Check current operator and council rules before travelling."
      ],
      [
        "What the plan does not promise",
        "The department says the fare and concession measures address cost and time restrictions, not every problem with service frequency, reliability or physical accessibility. The charter is a planned measure and is not a substitute for existing duties."
      ]
    ],
    "sources": [
      [
        "Department for Transport: equality objectives, 29 December",
        "https://www.gov.uk/government/publications/department-for-transport-equality-objectives-2026-to-2030/department-for-transport-equality-objectives-2026-to-2030"
      ],
      [
        "Written statement to Parliament: £2 bus fares from January 2027",
        "https://www.gov.uk/government/speeches/2-bus-fares-from-january-2027"
      ],
      [
        "Government announcement: all-day free bus travel for eligible disabled pass holders",
        "https://www.gov.uk/government/news/free-bus-travel-247-for-disabled-people-as-prime-minister-takes-further-action-to-ease-cost-of-living"
      ]
    ],
    "note": "Original UK Live Brief report based on the Department for Transport’s 29 December publication and its linked primary announcements. The dates were previously announced; this is a report on the new delivery plan, not a newly enacted fare rule."
  },
  {
    "slug": "coleraine-attempted-murder-investigation-december-2026",
    "title": "Police appeal for witnesses in Coleraine attempted murder investigation",
    "abstract": "The PSNI says a man was seriously injured in a shooting on 27 December. Detectives have appealed for information and are treating the incident as attempted murder.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-30T15:26:31Z",
    "url": "https://www.psni.police.uk/latest-news/attempted-murder-investigation-launched-coleraine",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Illustrative archive photograph of a PSNI vehicle, unrelated to the Coleraine incident.",
    "sections": [
      [
        "Police statement",
        "The Police Service of Northern Ireland confirmed on 28 December that detectives are investigating a shooting in Coleraine on Sunday 27 December as attempted murder. Police said a man in his late forties was in hospital receiving treatment for injuries described at the time as serious but not life-threatening."
      ],
      [
        "Witness appeal",
        "The force is asking anyone with relevant information to get in touch using its official witness appeal form or by calling 101 and quoting reference 1173 of 27/12/26. People can also contact Crimestoppers anonymously on 0800 555 111."
      ],
      [
        "Investigation continues",
        "Police have not established the outcome of the investigation in the two statements linked below. The classification of the incident is the police’s assessment, not a finding of guilt. We are not identifying suspects or speculating about motivation. Check the latest official information before sharing an appeal."
      ]
    ],
    "sources": [
      [
        "PSNI: attempted murder investigation, 28 December",
        "https://www.psni.police.uk/latest-news/attempted-murder-investigation-launched-coleraine"
      ],
      [
        "PSNI: initial appeal, 27 December",
        "https://www.psni.police.uk/latest-news/detectives-investigate-report-shooting-coleraine"
      ],
      [
        "Official PSNI witness appeal form",
        "https://reporting.psni.police.uk/appeals"
      ]
    ],
    "note": "Primary source: PSNI official public media release received on 28 December 2026; matched against the published official appeal and initial statement. This single report covers both statements, not two separate incidents."
  },
  {
    "slug": "scotland-swinney-year-end-family-support-bus-fares-2026",
    "title": "Scotland’s First Minister sets out family support and sporting priorities for 2027",
    "abstract": "John Swinney’s year-end statement points to cumulative family payments, a regional £2 bus fare cap and investment in sport. The figures are attributed to the Scottish Government.",
    "category": "UK News",
    "region": "Scotland",
    "stamp": "2026-12-30T15:26:30Z",
    "url": "https://www.gov.scot/news/first-minister-hails-remarkable-2026/",
    "photo": "First_Minister_John_Swinney.jpg",
    "caption": "First Minister John Swinney photographed on 19 May 2026; archive portrait, not a photograph of the December statement.",
    "sections": [
      [
        "Year-end review",
        "In a statement published on 27 December, First Minister John Swinney highlighted Scotland’s Commonwealth Games in Glasgow, the men’s national football team’s return to the World Cup and the government’s £20 million Summer of Sport programme for young people."
      ],
      [
        "Support for households",
        "Swinney said the Scottish Government’s five family payments had collectively delivered more than £2 billion since they were introduced. That is a cumulative figure across the schemes, not an announcement of £2 billion in additional payments for 2027. He also said more than seven million journeys had been made under the partially introduced £2 fare cap in the Highlands and Islands and Strathclyde. This is not a Scotland-wide fare cap."
      ],
      [
        "Looking towards 2027",
        "The First Minister identified family support, improved living standards and opportunities across Scotland as priorities for the coming year. His statement summarises the administration’s assessment of its own record; it does not announce new individual payment entitlements, a national extension of the bus cap or specific new funding for every household."
      ]
    ],
    "sources": [
      [
        "Scottish Government: First Minister’s year-end statement, 27 December",
        "https://www.gov.scot/news/first-minister-hails-remarkable-2026/"
      ]
    ],
    "note": "Original report of the Scottish Government’s statement, received via its daily news email on 28 December. Claims about spending and journeys are attributed to the First Minister; they are not an independent audit."
  },
  {
    "slug": "lisburn-woman-charged-police-craigavon-court-december-2026",
    "title": "Police charge woman following Lisburn incident; court appearance due",
    "abstract": "The PSNI confirmed that a 33-year-old woman faces charges and was scheduled to appear at Craigavon Magistrates’ Court on Wednesday 30 December.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-30T11:23:43Z",
    "url": "https://www.uklivebrief.co.uk/stories/lisburn-woman-charged-police-craigavon-court-december-2026.html",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive picture of a PSNI vehicle. It is unrelated to the incident and does not depict anyone involved.",
    "sections": [
      [
        "Police statement",
        "The Police Service of Northern Ireland announced on Wednesday 30 December that a 33-year-old woman had been charged in connection with an incident in Lisburn on the evening of Monday 28 December. The charges include attempted grievous bodily harm, assault occasioning actual bodily harm and criminal damage, according to the force."
      ],
      [
        "Court proceedings",
        "Police said the woman was due to appear before Craigavon Magistrates’ Court on 30 December. The force also noted that the Public Prosecution Service reviews the charges in the usual way. UK Live Brief has not independently confirmed the outcome of the scheduled hearing."
      ],
      [
        "Presumption of innocence",
        "The announcement concerns allegations, not convictions. No finding of guilt is implied. We have not named the person, repeated unverified accounts or included footage or other material concerning the alleged incident."
      ]
    ],
    "sources": [
      [
        "PSNI: public news and updates",
        "https://www.psni.police.uk/latest-news"
      ],
      [
        "Attorney General for Northern Ireland: caution when reporting on active criminal proceedings",
        "https://www.attorneygeneralni.gov.uk/news/attorney-general-northern-ireland-issues-reminder-need-caution-around-commentary-active"
      ]
    ],
    "note": "Primary source: PSNI official public media statement received by UK Live Brief at 11:14am on 30 December 2026. No specific public release URL was located at publication; the official news page is linked. This report is limited to the charging statement and scheduled court appearance."
  },
  {
    "slug": "russ-winstanley-northern-soul-dj-wigan-casino-dies-december-2026",
    "title": "Northern Soul pioneer Russ Winstanley dies aged 74",
    "abstract": "Tributes have been paid to the DJ who helped establish Wigan Casino’s renowned all-night soul music sessions. His family announced his death on 29 December.",
    "category": "Entertainment",
    "region": "Wigan, Greater Manchester",
    "stamp": "2026-12-30T11:23:43Z",
    "url": "https://www.wigantoday.net/news/people/northern-soul-dj-dies-9531293",
    "photo": "Grand_Arcade,_Wigan_-_geograph.org.uk_-_1414203.jpg",
    "caption": "Wigan’s Grand Arcade, photographed in 2009; the later development is associated with the former Casino site. This is an archive location photograph, not a portrait of Winstanley.",
    "sections": [
      [
        "Family announces death",
        "Northern Soul DJ and broadcaster Russ Winstanley has died at the age of 74. His death was announced on his social media page on 29 December, as reported by Wigan Today and The Guardian. His family has requested privacy while grieving. No verified medical cause has been reported."
      ],
      [
        "A musical legacy",
        "Winstanley was central to launching Wigan Casino’s all-night music events in 1973. They became a landmark of Britain’s Northern Soul culture, attracting fans of rare soul and Motown records and helping establish Wigan as an important centre of the scene. The events continued until the venue closed in 1981."
      ],
      [
        "Beyond Wigan Casino",
        "The DJ continued sharing soul music through promotions, live events and radio, including BBC local stations. Music colleagues and fans have paid tribute to his contribution to the scene. We are reporting the announcement and public career, not sharing private details about his death."
      ]
    ],
    "sources": [
      [
        "Wigan Today: local reporting of the family announcement",
        "https://www.wigantoday.net/news/people/northern-soul-dj-dies-9531293"
      ],
      [
        "The Guardian: tribute and career history",
        "https://www.theguardian.com/music/2026/dec/30/russ-winstanley-pioneering-northern-soul-dj-wigan-casino-dies"
      ],
      [
        "Northern Soul Foundation: biography and memorial",
        "https://northernsoul.foundation/people/russ-winstanley/"
      ]
    ],
    "note": "Original reporting compiled from the family announcement as reported by established outlets and biographical context from the Northern Soul Foundation. No family photograph or recording has been reproduced."
  },
  {
    "slug": "small-boat-activity-in-the-english-channel-bf8eae9816",
    "title": "France plans new Normandy police unit as Channel crossings remain under scrutiny",
    "abstract": "A French police unit is being established in Normandy, according to reports citing the Home Office. Updated official figures show no detected small-boat arrivals in the UK from 23 to 29 December.",
    "category": "UK News",
    "region": "United Kingdom",
    "stamp": "2026-12-27T00:00:00Z",
    "updated": "2026-12-30T13:06:00Z",
    "url": "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats",
    "photo": "Home_Office,_2_Marsham_Street.jpg",
    "caption": "Archive photograph of the Home Office building in London. It does not depict Channel crossing activity or French police operations.",
    "sections": [
      [
        "30 December update: new French unit",
        "A dedicated police unit is being established in Normandy with the aim of disrupting human-smuggling activity on the French coast, according to reports by the Press Association and The Guardian citing the Home Office. The new deployment forms part of wider cooperation between Britain and France. Details such as exact personnel numbers have not been confirmed in the reports, and the announcement does not itself establish the unit’s effectiveness."
      ],
      [
        "Latest seven-day figures",
        "The Home Office and Border Security Command’s 30 December update records zero people arriving by small boat, zero arriving boats and zero boats involved in uncontrolled landings on each date from 23 to 29 December inclusive. The previous daily release covered 22 to 28 December; the new release adds 29 December, also with zero detected arrivals. The separate weekly summary released on 29 December recorded zero UK arrivals and five people prevented from crossing for the week ending 20 December. The two reports cover different periods."
      ],
      [
        "The longer-term picture",
        "The rolling-year chart cited in our 29 December report recorded 25,653 arrivals during the preceding 365 days ending 20 December, 41% below the equivalent period a year earlier. The figure is not the final calendar-year total. Home Office operational data are provisional and may be revised."
      ],
      [
        "What the figures do and do not show",
        "The statistics include people detected after reaching the UK or intercepted by UK authorities and brought to the UK. They do not establish that nobody attempted a crossing, count all undetected arrivals or cover other migration routes. A police deployment is not a change to visa or asylum eligibility. The official quarterly immigration statistics provide the more thoroughly checked totals."
      ]
    ],
    "sources": [
      [
        "Press Association, via The Independent: announcement of new Normandy police unit",
        "https://www.independent.co.uk/news/uk/home-news/home-office-french-shabana-mahmood-hampshire-chris-philp-b3109875.html"
      ],
      [
        "The Guardian: new French unit, citing the Home Office",
        "https://www.theguardian.com/uk-news/2026/dec/30/french-police-unit-normandy-intercept-people-smuggling-taxi-boats-channel-uk"
      ],
      [
        "Home Office: official small-boat statistics and methodology",
        "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats"
      ],
      [
        "Home Office: daily figures, updated 30 December 2026",
        "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/migrants-detected-crossing-the-english-channel-in-small-boats-last-7-days"
      ],
      [
        "Home Office: official weekly summary updated 29 December",
        "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/weekly-summary-of-small-boat-arrivals-and-preventions"
      ]
    ],
    "note": "Originally published 27 December and updated 29 December. Updated on 30 December with media reporting about the Normandy unit and the subsequent Home Office daily statistics issued at 1:06pm. The police unit announcement is attributed to media reports; the figures are provisional. Original article address retained."
  },
  {
    "slug": "strangford-suspected-arson-police-appeal-december-2026",
    "title": "Police appeal after suspected arson causes extensive damage in Strangford",
    "abstract": "Police say an unoccupied property in the Downpatrick Road area was extensively damaged by a fire on Wednesday morning. Officers are seeking witnesses and footage.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-30T11:17:10Z",
    "url": "https://www.uklivebrief.co.uk/stories/strangford-suspected-arson-police-appeal-december-2026.html",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI police vehicle; it does not show the Strangford incident or any person connected with it.",
    "sections": [
      [
        "Police investigation",
        "The Police Service of Northern Ireland is investigating a fire at an unoccupied property in Strangford, County Down, on Wednesday 30 December. Firefighters were at the scene in the Downpatrick Road area when they contacted police. In its statement to UK Live Brief, the force described the damage as extensive and said it was treating the fire as arson."
      ],
      [
        "Witness appeal",
        "Local policing Sergeant Reid asked people who were in the area at around 1am on Wednesday to come forward if they noticed suspicious activity. Police also want any relevant CCTV or dashcam material."
      ],
      [
        "How to help",
        "Anyone with information can use the official PSNI witness appeal form or call police on 101, quoting reference 75 of 30/12/2026. Information can also be passed anonymously to Crimestoppers on 0800 555 111. The investigation is ongoing; no suspect or motive was confirmed in the release."
      ]
    ],
    "sources": [
      [
        "PSNI: official witness appeal reporting form",
        "https://reporting.psni.police.uk/appeals"
      ],
      [
        "PSNI: latest public news and appeals",
        "https://www.psni.police.uk/latest-news"
      ],
      [
        "Crimestoppers: report information anonymously",
        "https://crimestoppers-uk.org/"
      ]
    ],
    "note": "Primary source: PSNI official public media statement received directly by UK Live Brief at 10:42am on Wednesday 30 December 2026. No incident-specific public release URL was located at publication; the official reporting and news pages are linked. The canonical story URL is used for this direct-email report rather than treating the general appeal form as a unique source."
  },
  {
    "slug": "leverington-building-fire-cambridgeshire-december-2026",
    "title": "More than 20 firefighters tackle blaze in derelict Leverington building",
    "abstract": "Cambridgeshire Fire and Rescue Service says no injuries were reported after a fire spread to the roof of a vacant building on Roman Court. The cause is being investigated.",
    "category": "UK News",
    "region": "Cambridgeshire",
    "stamp": "2026-12-30T11:17:10Z",
    "url": "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026-12-29-building-fire-leverington",
    "photo": "Cambridge-TL-cab-2.jpg",
    "caption": "Cambridgeshire Fire and Rescue Service vehicle photographed in September 2006. Clearly labelled archive image, not an image of the Leverington incident.",
    "sections": [
      [
        "Emergency response",
        "Fire crews responded to a building fire on Roman Court in Leverington, near Wisbech, on the evening of Tuesday 29 December. Cambridgeshire Fire and Rescue Service said more than 20 firefighters were involved, with personnel from Wisbech, March and Chatteris supported by colleagues from King's Lynn in Norfolk."
      ],
      [
        "Building damaged; no injuries reported",
        "The fire service described the property as a derelict single-storey building and said the fire had reached its roof by the time crews arrived. Firefighters brought the blaze under control and extinguished it. The service reported no injuries, and crews had returned to their stations by 11:30pm."
      ],
      [
        "Cause under investigation",
        "An investigation is planned to establish what caused the fire. The incident update did not identify a cause, so it would be premature to speculate. UK Live Brief will update this report if a verified material development is released."
      ]
    ],
    "sources": [
      [
        "Cambridgeshire Fire and Rescue Service: official incident report",
        "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026-12-29-building-fire-leverington"
      ],
      [
        "Cambridgeshire Fire and Rescue Service: December incidents",
        "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026/12/"
      ]
    ],
    "note": "Primary source: Cambridgeshire Fire and Rescue Service public incident bulletin received by email at 10:01am on 30 December, independently checked against the service's official incident report. No incident photograph was supplied; the image is a public-domain archive photograph."
  },
  {
    "slug": "poundstretcher-administration-risk-jobs-december-2026",
    "title": "Poundstretcher faces administration with around 3,000 jobs at risk",
    "abstract": "The discount chain says it has taken a step towards appointing administrators while a sale process continues. Its stores were reported to be open as usual.",
    "category": "Business",
    "region": "United Kingdom",
    "stamp": "2026-12-30T07:20:00Z",
    "url": "https://www.reuters.com/world/uk/uk-retailer-poundstretcher-brink-administration-2026-12-29/",
    "photo": "Poundstretcher_-_geograph.org.uk_-_3813628.jpg",
    "caption": "A Poundstretcher shop in Kent photographed in November 2013. Archive photograph; not evidence of a current closure or of today's trading.",
    "sections": [
      [
        "What has happened",
        "Poundstretcher announced on 29 December that it had filed a notice of intention to appoint administrators. Reuters and ITV reported the company’s statement that its board was continuing efforts to protect shops and employment while seeking a sale. ITV put its workforce at approximately 3,000 people and the estate at around 300 stores."
      ],
      [
        "Why the distinction matters",
        "A notice of intention is a step towards a possible administration, not confirmation that an administrator has already been appointed. The retailer told ITV that shops were still trading normally. No verified nationwide closure programme or redundancy total was available in the statement. Employees and customers should not assume that any particular branch will shut."
      ],
      [
        "What happens next",
        "A buyer or restructuring arrangement could change the outcome. The next material development would be a confirmed sale, formal appointment or another statement from the company. Until then the position remains uncertain. We will update this report when a verified announcement changes the status."
      ]
    ],
    "sources": [
      [
        "Reuters: company statement and reported filing, 29 December",
        "https://www.reuters.com/world/uk/uk-retailer-poundstretcher-brink-administration-2026-12-29/"
      ],
      [
        "ITV News: company statement and reported store and workforce figures, 29 December",
        "https://www.itv.com/news/2026-12-29/poundstretcher-files-to-appoint-administrators-with-thousands-of-jobs-at-risk"
      ]
    ],
    "note": "Original report compiled 30 December from the retailer's statement as reported independently by Reuters and ITV. UK Live Brief has not obtained the filing directly; job losses and store closures are not confirmed."
  },
  {
    "slug": "uk-house-prices-fall-nationwide-december-2026",
    "title": "UK house prices record first annual fall since January 2024",
    "abstract": "Nationwide’s December index records prices 0.1% below a year earlier and down 0.4% from November on a seasonally adjusted basis.",
    "category": "Business",
    "region": "United Kingdom",
    "stamp": "2026-12-30T07:21:00Z",
    "url": "https://www.nationwide.co.uk/media/hpi/reports/annual-house-price-growth-grinds-to-a-halt-in-2026",
    "photo": "Close-up_of_the_key_with_house_keychain.jpg",
    "caption": "Illustrative photograph of house keys, not a photograph of a particular home or transaction.",
    "sections": [
      [
        "The December figures",
        "Nationwide published its monthly house price report on 30 December. Its representative house price was £270,693 for December, against £273,104 in November, before seasonal adjustment. The index’s adjusted monthly change was minus 0.4%; its annual change was minus 0.1%. The annual measure is the weakest since January 2024."
      ],
      [
        "Different markets, different results",
        "The national figure conceals substantial regional differences. Nationwide’s fourth-quarter comparison recorded the North region up 5.4% against the same period of 2025 and the East Midlands down 2.3%. The lender also reported that terraced homes were up 0.7% over the year while flats were down 1.2%."
      ],
      [
        "What this means for buyers and sellers",
        "This is a lender’s index based on its representative mortgage transactions, not a valuation of every British home. A small national decline should not be treated as a prediction for an individual property or proof of a housing crash. Nationwide forecasts roughly 1% price growth in 2027, but stresses that economic and market conditions could change."
      ]
    ],
    "sources": [
      [
        "Nationwide: December 2026 primary house price release",
        "https://www.nationwide.co.uk/media/hpi/reports/annual-house-price-growth-grinds-to-a-halt-in-2026"
      ],
      [
        "Nationwide: how the index is calculated",
        "https://www.nationwide.co.uk/house-price-index/methodology"
      ],
      [
        "Reuters: reporting on the December index",
        "https://www.reuters.com/world/uk/uk-house-prices-fell-annual-terms-during-december-nationwide-says-2026-12-30/"
      ]
    ],
    "note": "Original source-linked reporting from Nationwide's 30 December release. The lender's measures and forecasts are attributed; this article is not personalised financial guidance."
  },
  {
    "slug": "girish-ad-dileep-film-rumour-denial-december-2026",
    "title": "Girish AD says no film with Dileep is currently in development",
    "abstract": "The Malayalam filmmaker has told Cinema Express that a reported collaboration is not in the works, following unverified reports about his next film.",
    "category": "Entertainment",
    "region": "Malayalam cinema",
    "stamp": "2026-12-30T07:19:00Z",
    "url": "https://www.cinemaexpress.com/malayalam/news/2026/Dec/29/girish-ad-refutes-claims-of-collaboration-with-dileep",
    "photo": "Dileep_2016.jpg",
    "caption": "Malayalam actor Dileep photographed at a public appearance in April 2016. Archive portrait, not a film still or evidence of a meeting with Girish AD.",
    "sections": [
      [
        "What the filmmaker confirmed",
        "Cinema Express reported on 29 December that director Girish AD had directly addressed speculation suggesting Dileep would be the lead actor in his next project. The director told the outlet that no such project was being developed at present. Times of India subsequently reported the clarification on 30 December."
      ],
      [
        "No confirmed collaboration",
        "The clarification is limited to the current status of the reported project. It is not a statement that the pair will never work together. Girish has not formally announced his next film in the report. Readers should distinguish a circulated casting claim from an announcement by the filmmaker or a production company."
      ],
      [
        "What to watch for",
        "A formal announcement from a director, production house or the actor would be the appropriate basis for a further report. We have not reproduced any promotional stills, film clips or copyrighted music."
      ]
    ],
    "sources": [
      [
        "Cinema Express: direct clarification from Girish AD, 29 December",
        "https://www.cinemaexpress.com/malayalam/news/2026/Dec/29/girish-ad-refutes-claims-of-collaboration-with-dileep"
      ],
      [
        "Times of India: coverage of the clarification, 30 December",
        "https://timesofindia.indiatimes.com/entertainment/malayalam/movies/news/girish-ad-dismisses-rumors-of-collaboration-with-dileep-clarifies-no-project-is-currently-in-development/articleshow/137155484.cms"
      ]
    ],
    "note": "Original reporting based on the published direct clarification; UK Live Brief did not conduct the interview or independently obtain a film contract. Licensed archive photograph of Dileep only."
  },
  {
    "slug": "hmp-leyhill-97-new-prison-places-december-2026",
    "title": "Gloucestershire prison gains 97 new places in government expansion",
    "abstract": "The Ministry of Justice says HMP Leyhill has added 97 places as part of a wider programme to increase prison capacity across England and Wales.",
    "category": "UK News",
    "region": "Gloucestershire",
    "stamp": "2026-12-30T07:18:00Z",
    "url": "https://www.gov.uk/government/news/100-places-added-to-south-west-prison-to-keep-streets-safe",
    "photo": "Leyhill_prison_-_geograph.org.uk_-_343694.jpg",
    "caption": "HMP Leyhill photographed in February 2007. Archive photograph, not a view of the new cells.",
    "sections": [
      [
        "What has been delivered",
        "The Ministry of Justice announced on 30 December that 97 rapid-deployment cell places have been added to HMP Leyhill. The Gloucestershire prison is marking 80 years since it opened in 1946. The department said that the additional accommodation is part of its prison-capacity programme."
      ],
      [
        "How the expansion fits into national plans",
        "The department says more than 3,600 additional places have been delivered nationally since July 2024. Its stated ambition is to provide 14,000 additional places by 2031. Other projects are under way in Devon and Wiltshire, according to the announcement. The 2031 number is a target rather than completed capacity."
      ],
      [
        "Beyond extra accommodation",
        "According to the Ministry of Justice, three serving prisoners took part in the construction work at Leyhill through temporary-release arrangements, gaining practical experience. The governor described employment skills and preparation for release as part of the prison’s work. Adding accommodation is a capacity measure; the release does not establish that the new places alone will reduce crime."
      ]
    ],
    "sources": [
      [
        "Ministry of Justice: official release, 30 December",
        "https://www.gov.uk/government/news/100-places-added-to-south-west-prison-to-keep-streets-safe"
      ]
    ],
    "note": "Original, attributed reporting from the official announcement. The number is 97 places, not 100 completed places; quoted policy objectives are distinguished from verified delivery."
  }
]''')
WEATHER_PATH='stories/uk-new-year-weather-snow-ice-rain-december-2026.html'
COLD_URL='https://www.gov.uk/government/news/ukhsa-issues-first-cold-health-alert-of-winter-202627'

def redirect(site,path,target):
    # Keep any previously indexed automated URL usable via an explicit canonical link.
    # Avoid timed navigations while responsive checks or assistive technology read the page.
    if path==target or not re.fullmatch(r'stories/[a-z0-9-]+\.html',path or ''):
        return
    if not (site/path).is_file():
        return
    canonical=escape(morning.news.BASE+target,quote=True)
    relative=escape(target.split('/')[-1],quote=True)
    body=f'<div class="article-shell container"><h1>Report updated</h1><p>Read the <a href="{relative}">updated UK Live Brief report</a>.</p></div>'
    page=morning.news.template("Report updated","This story has been consolidated into our updated report.",body,canonical=morning.news.BASE+target,indexable=False)
    (site/path).write_text(page,encoding='utf-8')

def publish(site=SITE):
    feed=site/'data/news.json'; data=json.loads(feed.read_text(encoding='utf-8'))
    channel_path='stories/small-boat-activity-in-the-english-channel-bf8eae9816.html'
    existing_channel=next((r for r in data.get('items',[]) if r.get('article_path')==channel_path),None)
    if existing_channel and existing_channel.get('published_at'):
        for item in STORIES:
            if item['slug']=='small-boat-activity-in-the-english-channel-bf8eae9816':
                item['stamp']=existing_channel['published_at']
    rows=[morning.row_for(s,site) for s in STORIES]
    if site==SITE:
        try: from .feature_news_20261226 import cache_edition_photos
        except ImportError: from feature_news_20261226 import cache_edition_photos
        cache_edition_photos(rows)
    targets={r['url'].rstrip('/'):r['article_path'] for r in rows}
    if (site/WEATHER_PATH).is_file():
        targets[COLD_URL.rstrip('/')]=WEATHER_PATH
    paths={r['article_path'] for r in rows}
    redundant=set()
    for old in data.get('items',[]):
        path=old.get('article_path')
        target=targets.get(str(old.get('url','')).rstrip('/'))
        old_title=str(old.get('title','')).lower()
        old_date=str(old.get('published_at',''))[:10]
        if old_date in ('2026-12-29','2026-12-30'):
            if 'strangford' in old_title and ('fire' in old_title or 'arson' in old_title):
                target='stories/strangford-suspected-arson-police-appeal-december-2026.html'
            elif 'leverington' in old_title and ('fire' in old_title or 'blaze' in old_title):
                target='stories/leverington-building-fire-cambridgeshire-december-2026.html'
            elif 'lisburn' in old_title and 'woman' in old_title and ('charg' in old_title or 'court' in old_title):
                target='stories/lisburn-woman-charged-police-craigavon-court-december-2026.html'
            elif 'russ winstanley' in old_title and ('die' in old_title or 'death' in old_title or 'tribute' in old_title):
                target='stories/russ-winstanley-northern-soul-dj-wigan-casino-dies-december-2026.html'
        if old_date in ('2026-12-27','2026-12-28','2026-12-29','2026-12-30'):
            if ('coleraine' in old_title and ('shooting' in old_title or 'attempted murder' in old_title)) or str(old.get('url','')).rstrip('/') in ('https://www.psni.police.uk/latest-news/detectives-investigate-report-shooting-coleraine','https://www.psni.police.uk/latest-news/attempted-murder-investigation-launched-coleraine'):
                target='stories/coleraine-attempted-murder-investigation-december-2026.html'
            elif 'department for transport equality objectives' in old_title:
                target='stories/england-bus-fares-disabled-pass-2027-transport-plan.html'
            elif 'first minister hails remarkable 2026' in old_title:
                target='stories/scotland-swinney-year-end-family-support-bus-fares-2026.html'
        if target and path and path!=target:
            redirect(site,path,target)
            redundant.add(path)
    for s,r in zip(STORIES,rows):
        dest=site/r['article_path'];dest.parent.mkdir(parents=True,exist_ok=True)
        h=morning.article(s,r).replace('29 DECEMBER 2026</span>','30 DECEMBER 2026</span>').replace('editorial desk · 29 December 2026','editorial desk · 30 December 2026')
        if s['category'] in ('Entertainment','Business'):
            h=h.replace('› <a href="../categories/uk-news.html">', '› <a href="../categories/'+s['category'].lower()+'.html">', 1).replace('Official sources and verification','Sources and verification')
        if r['article_path']==channel_path:
            h=h.replace('Published 29 December 2026 · Updated 30 December 2026','Originally published 27 December 2026 · Updated 30 December 2026')
        dest.write_text(h,encoding='utf-8')
    data['items']=sorted(rows,key=lambda r:r['published_at'],reverse=True)+[r for r in data.get('items',[]) if r.get('article_path') not in paths and r.get('article_path') not in redundant and str(r.get('url','')).rstrip('/') not in targets]
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    sm=site/'sitemap.xml';xml=sm.read_text(encoding='utf-8')
    for path in redundant:
        url=escape(morning.news.BASE+path)
        xml=re.sub(r'<url>\s*<loc>'+re.escape(url)+r'</loc>.*?</url>','',xml,flags=re.S)
    for r in rows:
        u=morning.news.BASE+r['article_path']
        if u not in xml:xml=xml.replace('</urlset>','<url><loc>'+escape(u)+'</loc></url>\n</urlset>',1)
    sm.write_text(xml,encoding='utf-8')
    panels=[
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','news-desk-30-dec','30 December news desk',rows),
        ('categories/business.html','../','<section class="container category-results"','business-30-dec','Business · 30 December',[r for r in rows if r['category']=='Business']),
        ('categories/entertainment.html','../','<section class="container category-results"','entertainment-30-dec','Entertainment · 30 December',[r for r in rows if r['category']=='Entertainment']),
        ('categories/uk-news.html','../','<section class="container category-results"','uk-news-30-dec','UK news · 30 December',[r for r in rows if r['category']=='UK News'])]
    for filename,prefix,marker,ident,title,selected in panels:
        p=site/filename
        if not p.exists():continue
        h=p.read_text(encoding='utf-8')
        if redundant:
            h=re.sub(r'<article class="category-row[^"]*">.*?</article>',lambda m:'' if any(prefix+path in m.group(0) for path in redundant) else m.group(0),h,flags=re.S)
        if marker in h and 'id="'+ident+'"' not in h:
            panel=morning.panel(selected,prefix,ident,title).replace('object-fit:cover;','object-fit:contain;background:#10161f;')
            h=h.replace(marker,panel+'\n'+marker,1)
        p.write_text(h,encoding='utf-8')
    print('Published updated news desk and consolidated duplicate official listings.')
if __name__=='__main__':publish()

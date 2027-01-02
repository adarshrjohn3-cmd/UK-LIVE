"""30 December desk: original source-checked news; consolidate duplicate official listings."""
import base64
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
    "slug": "northern-ireland-road-closures-portstewart-katesbridge-ballyclare-january-2027",
    "title": "Northern Ireland road closures: Portstewart collision, Katesbridge tanker and icy roads",
    "abstract": "PSNI and TrafficWatchNI reported several road incidents on Saturday, including a serious collision in Portstewart and an overturned tanker in Katesbridge. Check live updates before travelling.",
    "category": "Traffic",
    "region": "Northern Ireland",
    "stamp": "2027-01-02T15:54:00Z",
    "url": "https://trafficwatchni.com/twni/",
    "photo": "Wet_along_Drumbarley_Road_-_geograph.org.uk_-_8419237.jpg",
    "caption": "Archive photograph of a wet road in Northern Ireland; not taken at any of the reported incidents.",
    "sections": [
      [
        "Portstewart: serious road collision",
        "In a public alert received by UK Live Brief at 3:13pm, police reported the closure of Coleraine Road in Portstewart after a serious collision. TrafficWatchNI's 3:24pm bulletin still listed the closure, with diversions via the Dundooan Road junction, Kiltinny Road and Cappa Green Road. Drivers were advised to avoid the area."
      ],
      [
        "Katesbridge and Ballyclare",
        "An overturned oil tanker prompted the closure of Ballyroney Road in Katesbridge, according to a police notice received at 12:22pm. Police reported another closure on Hillhead Road in Ballyclare at 1:21pm following a collision. Both remained listed in TrafficWatchNI's 3:24pm bulletin. Follow signed diversions and check whether restrictions have changed."
      ],
      [
        "Cloughmills, Ballymena and Belfast",
        "Police reported a northbound closure on Frosses Road in Cloughmills at 10:34am, with a diversion at Lisnasoo Junction. TrafficWatchNI still listed it at 3:24pm. An earlier southbound closure of Crankill Road in Ballymena was reported by PSNI at 11:34am but was no longer listed in the 3:24pm bulletin; reopening has not been independently confirmed. TrafficWatchNI also reported a collision near the Circular Road junction on Holywood Road in Belfast and asked drivers to avoid the area."
      ],
      [
        "Ice warning overnight",
        "A fresh Met Office yellow ice warning is scheduled for all six Northern Ireland counties from 8pm Saturday until 11am Sunday. TrafficWatchNI said salting was planned for at-risk roads on Saturday evening and Sunday morning. There is no official confirmation that ice caused the individual collisions reported above."
      ],
      [
        "Check road conditions before leaving",
        "These are time-stamped reports, not a live guarantee that any road remains closed. Check TrafficWatchNI's latest bulletin and follow local directions. No confirmed injury or casualty details have been published in the alerts reviewed."
      ]
    ],
    "sources": [
      [
        "TrafficWatchNI: official live traffic and winter bulletins",
        "https://trafficwatchni.com/twni/"
      ],
      [
        "PSNI: official news and public information",
        "https://www.psni.police.uk/latest-news"
      ],
      [
        "Met Éireann: UK Met Office ice warning",
        "https://www.met.ie/warnings/today/down"
      ],
      [
        "Met Office: live UK weather warnings",
        "https://weather.metoffice.gov.uk/warnings-and-advice/uk-warnings"
      ]
    ],
    "note": "Based on five OFFICIAL [PUBLIC] traffic releases received directly from PSNI between 10:34am and 3:13pm, plus the TrafficWatchNI bulletin updated at 3:24pm and the UK Met Office warning published by Met Éireann. Times are UK local. Road status may change; this is not a live incident feed."
  },
  {
    "slug": "prime-minister-s-statement-on-the-middle-east-2-january-2027-45c207da42",
    "title": "Burnham says UK does not support new Iran strikes, warns of pressure on household bills",
    "abstract": "After a COBR meeting on 2 January, the Prime Minister said Britain was not involved in the latest strikes and warned of potential consequences for petrol, groceries and household costs.",
    "category": "Politics",
    "region": "United Kingdom / International",
    "stamp": "2027-01-02T13:45:00Z",
    "updated": "2027-01-02T15:54:00Z",
    "url": "https://www.gov.uk/government/news/prime-ministers-statement-on-the-middle-east-2-january-2027",
    "photo": "Andy_Burnham_in_Belfast_-_geograph.org.uk_-_8393829.jpg",
    "caption": "Archive photograph of Andy Burnham in Belfast; not taken at the 2 January COBR meeting.",
    "sections": [
      [
        "UK's position after emergency meeting",
        "Prime Minister Andy Burnham chaired a COBR meeting on Saturday in response to the Middle East situation. In his published statement, he said the UK had not participated in the latest strikes and did not support them. He said he had spoken with US President Donald Trump the previous evening and advocated renewed economic pressure rather than military action."
      ],
      [
        "Why households are concerned",
        "Burnham warned that further conflict could worsen existing cost-of-living pressures, including fuel, food and household bills. This is a government warning about potential consequences, not a confirmed increase in prices or a quantified forecast. Actual prices will depend on developments in the region and wider markets."
      ],
      [
        "Diplomacy and safety",
        "The Prime Minister condemned actions by the Iranian regime and reiterated the UK's position that Iran must not develop a nuclear weapon. He said the government would work with European and Gulf partners towards a diplomatic resolution and protect British people and interests."
      ],
      [
        "Advice for British nationals",
        "The statement asks British nationals in the region to follow up-to-date FCDO travel advice and use the registration arrangements where offered. Anyone with a flight booking should check their airline's current status. Our separate travel report details Emirates cancellations and country-specific advice."
      ]
    ],
    "sources": [
      [
        "Prime Minister's Office: 2 January statement",
        "https://www.gov.uk/government/news/prime-ministers-statement-on-the-middle-east-2-january-2027"
      ],
      [
        "FCDO: foreign travel advice",
        "https://www.gov.uk/foreign-travel-advice"
      ],
      [
        "UK Live Brief: Emirates flight cancellations and Gulf travel advice",
        "https://www.uklivebrief.co.uk/stories/dubai-emirates-flight-cancellations-gulf-travel-advice-january-2027.html"
      ]
    ],
    "note": "Original reporting based on the Prime Minister's official statement, replacing the earlier source brief at the same URL. Statements about possible household price impacts are attributed to the Prime Minister, not presented as market forecasts."
  },
  {
    "slug": "dubai-emirates-flight-cancellations-gulf-travel-advice-january-2027",
    "title": "Emirates cancels London Heathrow–Dubai flights as Gulf travel warnings continue",
    "abstract": "Emirates' 1pm UK-time update lists EK5 and EK6 among cancelled services on 2 January, as well as flights to and from Chennai and other destinations. Passengers travelling on 2 or 3 January should check their flight status.",
    "category": "Traffic",
    "region": "United Kingdom / International",
    "stamp": "2027-01-02T09:03:12Z",
    "url": "https://www.gov.uk/foreign-travel-advice/united-arab-emirates",
    "photo": "A2613-Dubai_Airport-Emirates.jpg",
    "caption": "Archive photograph of an Emirates aircraft at Dubai International Airport in August 2025. Not a photograph of the current disruption.",
    "sections": [
      [
        "2 January afternoon update: Heathrow and Chennai cancellations confirmed",
        "Emirates issued its latest notice at 5pm Dubai time (1pm in the UK). It lists the Heathrow–Dubai flights EK5 and EK6 and the Chennai services EK546 and EK547 among cancellations on 2 January. The list covers multiple other destinations on the same date and several Gulf routes on 3 January. This does not mean every UK–Dubai or India–Dubai service has been cancelled. Consult the live list for your individual flight."
      ],
      [
        "Latest advice replaces earlier airport notice",
        "The latest notice instructs passengers booked for 2 or 3 January to check their flight status before travelling to the airport. It also directs affected passengers to Manage Your Booking for available rebooking or refund options; travel-agent customers should contact their agent. Earlier check-in suspension instructions are included below as historical context, not as a claim that check-in remains suspended."
      ],
      [
        "Earlier morning check-in suspension",
        "In a travel notice timestamped 8:31am Dubai time (4:31am UK time) on 2 January, Emirates said it was working to gradually resume departures from Dubai. Check-in was temporarily paused at the time of that notice, and passengers were asked not to go to the airport until advised. The airline listed cancellations covering multiple routes, including services within the Gulf and to other regions. This is not a blanket statement that every Dubai flight is cancelled."
      ],
      [
        "Current Foreign Office alerts for the Gulf",
        "The FCDO's advice checked on 2 January recommends avoiding non-essential travel to the UAE, Qatar, Bahrain and Kuwait. In Saudi Arabia, it advises avoiding all travel within 10km of the Yemeni border, and all but essential travel elsewhere in the country. Oman has a regional security advisory, including a new registration link, but its page does not carry the same countrywide non-essential travel warning. The guidance varies by destination and may change."
      ],
      [
        "British nationals: register for government updates",
        "The FCDO updated its advice for these six Gulf countries on 2 January to provide registration links for British nationals already there. People can use the country-specific official pages linked below to register and receive updates. Registration is not an evacuation booking or a guarantee that assistance will be available."
      ],
      [
        "What passengers should check",
        "The Foreign Office warns that flights and airspace may be affected by the renewed regional tensions. Check your booking directly with the airline, including onward connections, and contact your travel insurer about cover or cancellation options. If you are in an affected area, follow local authorities and current FCDO advice. Do not rely on screenshots or old flight information."
      ],
      [
        "Why this differs from the Iran advice",
        "The UK has already withdrawn its embassy staff from Iran temporarily, with the embassy operating remotely and advice against all travel. The latest Gulf guidance concerns specific additional destinations and flight disruption, rather than replacing that Iran advisory."
      ]
    ],
    "sources": [
      [
        "Emirates: official live travel updates",
        "https://www.emirates.com/uk/english/help/travel-updates/"
      ],
      [
        "FCDO: United Arab Emirates",
        "https://www.gov.uk/foreign-travel-advice/united-arab-emirates"
      ],
      [
        "FCDO: Qatar",
        "https://www.gov.uk/foreign-travel-advice/qatar"
      ],
      [
        "FCDO: Bahrain",
        "https://www.gov.uk/foreign-travel-advice/bahrain"
      ],
      [
        "FCDO: Kuwait",
        "https://www.gov.uk/foreign-travel-advice/kuwait"
      ],
      [
        "FCDO: Saudi Arabia",
        "https://www.gov.uk/foreign-travel-advice/saudi-arabia"
      ],
      [
        "FCDO: Oman",
        "https://www.gov.uk/foreign-travel-advice/oman"
      ],
      [
        "UK Live Brief: Iran embassy staff withdrawal",
        "https://www.uklivebrief.co.uk/stories/uk-iran-travel-advice-foreign-office-staff-withdrawn-january-2027.html"
      ]
    ],
    "note": "Originally published on 2 January; updated the same afternoon using Emirates' notice timestamped 17:00 Dubai time, together with the earlier country-specific FCDO advice. The cancellation list may change. No duplicate article created.",
    "updated": "2027-01-02T15:54:00Z"
  },
  {
    "slug": "uk-new-year-weather-snow-ice-rain-december-2026",
    "title": "Met Office ice warning for Northern Ireland from 8pm as cold weather continues",
    "abstract": "A fresh yellow ice warning covers all six Northern Ireland counties from 8pm Saturday until 11am Sunday. Drivers should check live warnings and road conditions before travel after Storm Eric.",
    "category": "UK News",
    "region": "United Kingdom",
    "stamp": "2026-12-29T07:15:00Z",
    "updated": "2027-01-02T15:54:00Z",
    "url": "https://weather.metoffice.gov.uk/forecast/uk?playlistVideoId=6264452258001",
    "photo": "Wet_along_Drumbarley_Road_-_geograph.org.uk_-_8419237.jpg",
    "caption": "Archive photograph of wet conditions in Northern Ireland. It does not depict the current weather.",
    "sections": [
      [
        "Saturday evening and Sunday: fresh Northern Ireland ice warning",
        "A Met Office yellow ice warning issued at 11:12am on 2 January covers Antrim, Armagh, Down, Fermanagh, Tyrone and Derry from 8pm Saturday until 11am Sunday. Rain, sleet and snow over higher ground may lead to icy stretches overnight. TrafficWatchNI's winter update at 2:40pm said salting of at-risk scheduled roads was planned for Saturday evening and Sunday morning. Conditions on untreated surfaces may remain hazardous. Check the warning map as timings and locations can change."
      ],
      [
        "Earlier Saturday morning warning (expired as scheduled)",
        "Earlier yellow ice warnings were scheduled through 11am on Saturday 2 January for affected parts of Scotland, Northern Ireland, England and Wales. They should not be assumed to remain in force. Check the live warning map for any replacement warnings."
      ],
      [
        "Weekend forecast",
        "The Met Office's national outlook calls for a cold Saturday with sunny intervals and showers, some wintry over high ground. Its early-morning regional forecasts indicate a maximum of 6°C in London and South East England and 4°C in North East England. Those forecasts refer to regional conditions, not every location."
      ],
      [
        "Cold-health alerts",
        "The UKHSA schedule previously confirmed amber cold-health alerts for North East England, North West England and Yorkshire and the Humber until 8am on 4 January, subject to review. The alerts concern the effects of cold weather on health and care services. Check the live dashboard for changes."
      ],
      [
        "New Year’s Day disruption",
        "Storm Eric brought snow, rain and travel disruption on Friday. Cheltenham Racecourse cancelled its New Year’s Day fixture and said ticket refunds would be processed automatically. Check current transport information and avoid relying on yesterday's expired snow and wind warnings."
      ]
    ],
    "sources": [
      [
        "Met Éireann: UK Met Office warning for Northern Ireland, issued 2 January",
        "https://www.met.ie/warnings/today/down"
      ],
      [
        "TrafficWatchNI: current road and winter notices",
        "https://trafficwatchni.com/twni/"
      ],
      [
        "Met Office: regional forecast for London and South East England, issued 2 January",
        "https://weather.metoffice.gov.uk/forecast/gcpvj0udg?locId=352409&tab=fiveDay"
      ],
      [
        "Met Office: regional forecast for North East England, issued 2 January",
        "https://weather.metoffice.gov.uk/forecast/gcybg8fct"
      ],
      [
        "Met Office: live warning map",
        "https://weather.metoffice.gov.uk/warnings-and-advice/uk-warnings"
      ],
      [
        "Met Office: national forecast",
        "https://weather.metoffice.gov.uk/forecast/uk?playlistVideoId=6264452258001"
      ],
      [
        "Met Office: Storm Eric and New Year outlook",
        "https://www.metoffice.gov.uk/about-us/news-and-media/media-centre/weather-and-climate-news/2026/further-warnings-issued-as-cold-weather-brings-in-the-new-year"
      ],
      [
        "UKHSA: live regional cold-health alerts",
        "https://ukhsa-dashboard.data.gov.uk/weather-health-alerts/cold?type=cold"
      ],
      [
        "Met Office: New Year's Day forecast",
        "https://www.metoffice.gov.uk/syndication/syndicated-articles/msn-news/2026/december/met-office-weather-snow-and-strong-winds-to-mark-the-start-of-2027"
      ],
      [
        "Cheltenham Racecourse: cancellation and refunds",
        "https://www.thejockeyclub.co.uk/cheltenham/events-tickets/new-years-day/"
      ],
      [
        "National Rail: weather disruption and travel updates",
        "https://www.nationalrail.co.uk/disruptions/poor-weather-20261230/"
      ]
    ],
    "note": "Updated 2 January afternoon using the new UK Met Office warning displayed by Met Éireann and TrafficWatchNI's winter bulletin. Earlier warnings are timestamped to avoid presenting an expired alert as current."
  },
  {
    "slug": "north-belfast-carlisle-parade-attempted-murder-arrest-december-2026",
    "title": "Second man arrested after north Belfast assault; first suspect released unconditionally",
    "abstract": "PSNI says a 39-year-old man was detained on suspicion of attempted grievous bodily harm with intent and assault on police. A 49-year-old previously arrested on suspicion of attempted murder has been released without conditions.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-31T16:19:48Z",
    "url": "https://www.psni.police.uk/latest-news/attempted-murder-arrest-after-man-found-head-injury",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle; not a photograph of this incident.",
    "sections": [
      [
        "2 January: second arrest in Carlisle Parade investigation",
        "A public police media release received at 10:19am on Saturday confirms that detectives have arrested a second man in the investigation into the 31 December assault. The 39-year-old was arrested on suspicion of attempted grievous bodily harm with intent and assault on police. He remained in custody when the force issued that statement. No charge or finding of guilt was announced."
      ],
      [
        "New Year's Day police update",
        "Police investigating an assault in the Carlisle Parade area of north Belfast on 31 December have released a 49-year-old man unconditionally. He had been arrested on suspicion of attempted murder. The PSNI confirmed the release in a public media statement sent to UK Live Brief on 1 January."
      ],
      [
        "Injured man receiving treatment",
        "Police said the injured man, who is in his 30s, was taken to hospital with a head injury. His injuries are serious but are less severe than officers initially feared. Police have not announced the end of the investigation."
      ],
      [
        "Witness appeal remains open",
        "Anyone with information is asked to contact the Police Service of Northern Ireland on 101, quoting reference 509 31/12/26. Information can also be submitted using the force's online witness appeal service. An arrest is not a finding of guilt; no conclusion about criminal responsibility is stated in the update."
      ]
    ],
    "sources": [
      [
        "PSNI: original public statement, 31 December",
        "https://www.psni.police.uk/latest-news/attempted-murder-arrest-after-man-found-head-injury"
      ],
      [
        "PSNI: 1 January investigation update",
        "https://www.psni.police.uk/latest-news/police-continue-investigation-north-belfast-assault"
      ],
      [
        "PSNI: online witness appeal reporting form",
        "https://reporting.psni.police.uk/report/witness-appeals"
      ]
    ],
    "note": "Originally published 31 December; updated 1 January and again 2 January following an OFFICIAL [PUBLIC] media release sent directly to UK Live Brief at 10:19am. The linked police statements provide the earlier published background. All references to arrests are allegations, not findings of guilt.",
    "updated": "2027-01-02T15:54:00Z"
  },
  {
    "slug": "mbr-acres-wyton-dogs-burglary-seven-released-bail-january-2027",
    "title": "MBR Acres: seven released on bail after 52 dogs reported taken from Cambridgeshire site",
    "abstract": "Cambridgeshire Police said on 2 January that all seven people arrested on suspicion of burglary at MBR Acres in Wyton had been bailed until 1 April. Police reported recovering 13 of the 52 dogs.",
    "category": "UK News",
    "region": "Cambridgeshire",
    "stamp": "2027-01-02T09:03:12Z",
    "url": "https://www.cambs.police.uk/news/cambridgeshire/news/seven-arrests-following-burglary-at-protest-site/",
    "photo": "Beagle-dog.jpg",
    "caption": "Illustrative archive photo of a beagle. It is not one of the dogs involved in the Wyton incident.",
    "sections": [
      [
        "2 January: police confirm release on bail",
        "Cambridgeshire Constabulary told UK Live Brief in an updated media release sent at 8:23am on Saturday that seven people arrested following a reported burglary at MBR Acres had been released on bail until 1 April. Officers had arrested four men and three women on suspicion of burglary following reports of a break-in in Wyton on New Year's Day."
      ],
      [
        "13 dogs recovered",
        "The force's original statement said that 52 dogs had been taken from the site and that officers had recovered and returned 13 to the company. On those published figures, 39 remained unaccounted for; police have not announced in this update that further dogs were recovered."
      ],
      [
        "Police response and animal welfare",
        "Police acknowledged the public concern about the dogs' welfare and said officers had no lawful basis to retain the recovered animals. The force emphasised that it must balance lawful protest with its duty to investigate suspected offences and protect people conducting lawful work. Anyone who encounters a missing dog and is concerned for its welfare should contact the RSPCA on 0300 1230346, as police advise."
      ],
      [
        "Investigation continues",
        "The release on bail is neither a conviction nor an indication that charges have been brought. We have not identified any arrested person or repeated unverified social media allegations. Further updates will be reported when confirmed."
      ]
    ],
    "sources": [
      [
        "Cambridgeshire Constabulary: initial official public statement, 1 January",
        "https://www.cambs.police.uk/news/cambridgeshire/news/seven-arrests-following-burglary-at-protest-site/"
      ],
      [
        "RSPCA: official website",
        "https://www.rspca.org.uk/"
      ]
    ],
    "note": "The bail development is verified by Cambridgeshire Constabulary's 2 January public media release to the newsroom. The earlier counts and scene information are from their published statement. No allegation is treated as established guilt."
  },
  {
    "slug": "graduate-visa-january-2027-shortage-list-explained",
    "title": "UK Graduate visa now lasts 18 months for most new applicants: January 2027 rules explained",
    "abstract": "From 1 January 2027 most new Graduate visa applicants receive 18 months instead of two years. Doctoral graduates retain three years. A revised Temporary Shortage List also applies to new sponsorship certificates.",
    "category": "Immigration",
    "region": "United Kingdom",
    "stamp": "2026-12-15T07:40:00Z",
    "updated": "2027-01-02T09:03:12Z",
    "url": "https://commonslibrary.parliament.uk/research-briefings/cbp-10267/",
    "photo": "British_biometric_passport.jpg",
    "caption": "Archive image illustrating a British passport design; not an applicant's document or visa.",
    "sections": [
      [
        "Graduate visa reduction now in force",
        "Under Immigration Rules Appendix Graduate, eligible applicants with a qualifying non-doctoral award who apply on or after 1 January 2027 receive 18 months of permission. Those applying before that date receive two years under the previous rule. Eligible PhD and other doctoral graduates continue to receive three years."
      ],
      [
        "Application date matters",
        "The cut-off is the date of the application, rather than the date a course ended or when a decision is made. A Graduate visa begins when it is granted. Applicants must meet the current eligibility rules, including applying from within the UK before their Student permission expires and after their education provider has reported successful completion. The duration change is not a blanket cancellation or shortening of an existing grant."
      ],
      [
        "Can graduates stay longer?",
        "Graduate leave itself cannot be extended. Some holders may qualify to switch to another immigration route, such as Skilled Worker, but that is not automatic: the eligibility, employer sponsorship, occupation and salary rules must be satisfied."
      ],
      [
        "New sponsorship list from 1 January",
        "The Home Office confirms that the revised Appendix Temporary Shortage List applies to Certificates of Sponsorship assigned from 1 January 2027. Its published impact assessment identifies 28 occupations on the revised list; 32 occupations on the interim list will lose that particular access. Transitional provisions and other eligibility routes may apply, so employers should check the specific occupation and circumstances."
      ],
      [
        "Settlement remains a separate issue",
        "The Commons Library's December briefing discusses wider planned reforms, but a change to Graduate duration or occupation eligibility is not itself a change to every migrant's settlement entitlement. Read the official rules for individual circumstances and seek regulated advice if needed."
      ]
    ],
    "sources": [
      [
        "Home Office: Immigration Rules Appendix Graduate, GR 8.1",
        "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-graduate"
      ],
      [
        "GOV.UK: Graduate visa overview",
        "https://www.gov.uk/graduate-visa"
      ],
      [
        "Home Office: revised worker sponsorship guidance",
        "https://www.gov.uk/government/publications/sponsor-a-skilled-worker/workers-and-temporary-workers-sponsor-a-skilled-worker-accessible"
      ],
      [
        "Home Office: Temporary Shortage List impact assessment",
        "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/impact-assessment-revision-of-the-temporary-shortage-list-for-work-routes-eligibility-accessible"
      ],
      [
        "House of Commons Library: original December briefing",
        "https://commonslibrary.parliament.uk/research-briefings/cbp-10267/"
      ]
    ],
    "note": "Originally published 15 December 2026. Updated 2 January 2027 to confirm the Graduate visa reduction and revised Temporary Shortage List are in force, based on current official guidance. Original URL preserved."
  },
  {
    "slug": "uk-iran-travel-advice-foreign-office-staff-withdrawn-january-2027",
    "title": "UK withdraws embassy staff from Iran: Foreign Office travel advice and what it means for British nationals",
    "abstract": "The Foreign Office has temporarily withdrawn UK staff from Iran over security concerns. The embassy is operating remotely and the advice against travelling to Iran remains in force.",
    "category": "UK News",
    "region": "United Kingdom / International",
    "stamp": "2027-01-02T06:34:15Z",
    "url": "https://www.gov.uk/foreign-travel-advice/iran",
    "photo": "Foreign_&_Commonwealth_Office_(15787730718).jpg",
    "caption": "Archive photograph of the Foreign Office building in London, not the British Embassy in Tehran or a photograph of the withdrawal.",
    "sections": [
      [
        "What changed on 1 January",
        "The Foreign, Commonwealth and Development Office (FCDO) has temporarily removed its UK staff from Iran as a precaution because of the security situation. Its 1 January update, still current on 2 January, says the British embassy is continuing its work remotely."
      ],
      [
        "What British nationals need to know",
        "The department's existing advice against any travel to Iran remains unchanged. It warns that British nationals and dual British-Iranian nationals may face detention, questioning or arrest. People already in Iran should review the risks of remaining there using the latest government advice."
      ],
      [
        "Consular support and travel insurance",
        "The FCDO says in-person consular help is unavailable in an emergency. Travelling contrary to official advice may invalidate insurance. Anyone affected should check the FCDO's live travel guidance, including its getting-help page, and contact their airline or travel provider about changes to bookings."
      ],
      [
        "What is confirmed",
        "The staff withdrawal is a confirmed government decision; it does not on its own establish that any particular military action is imminent. Security conditions and flight arrangements can change quickly. The advice must be checked again before making a journey."
      ]
    ],
    "sources": [
      [
        "FCDO: Iran travel advice, updated 1 January, current 2 January",
        "https://www.gov.uk/foreign-travel-advice/iran"
      ],
      [
        "FCDO: getting help in Iran",
        "https://www.gov.uk/foreign-travel-advice/iran/getting-help"
      ],
      [
        "Sky News: staff withdrawal, 1 January",
        "https://news.sky.com/story/uk-staff-in-iran-temporarily-withdrawn-foreign-office-says-13629110"
      ]
    ],
    "note": "Original reporting based on the official FCDO update and corroborating coverage. The photograph is a licensed archive image. Security advice is time-sensitive; refer to GOV.UK for the current position."
  },
  {
    "slug": "ballyhornan-county-down-murder-charge-court-january-2027",
    "title": "Man charged with murder after death of 85-year-old woman in Ballyhornan, County Down",
    "abstract": "PSNI says a 61-year-old man has been charged in connection with the death of an 85-year-old woman in Ballyhornan. He is due before Belfast Magistrates’ Court on 2 January.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2027-01-02T06:34:15Z",
    "url": "https://www.psni.police.uk/latest-news/murder-charge-follows-ballyhornan-death",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle; it is unrelated to the specific investigation.",
    "sections": [
      [
        "Police announce murder charge",
        "The Police Service of Northern Ireland confirmed on 1 January that detectives in its Major Investigation Team have charged a 61-year-old man with murder. The charge concerns the death of an 85-year-old woman in the Killard Drive area of Ballyhornan on 29 November 2026."
      ],
      [
        "Court appearance expected",
        "The force said the man was due to appear at Belfast Magistrates’ Court on Saturday 2 January. The Public Prosecution Service will review the charge in the usual way. No outcome of that hearing had been confirmed when this article was prepared."
      ],
      [
        "Proceedings remain active",
        "A criminal charge is an allegation and does not establish guilt. UK Live Brief will report further verified developments without speculating about the circumstances of the death or the accused."
      ]
    ],
    "sources": [
      [
        "PSNI: official murder charge announcement, 1 January",
        "https://www.psni.police.uk/latest-news/murder-charge-follows-ballyhornan-death"
      ],
      [
        "UTV: corroborating report",
        "https://www.itv.com/news/utv/2027-01-01/man-charged-with-murdering-elderly-woman-in-co-down"
      ]
    ],
    "note": "Verified against an OFFICIAL [PUBLIC] PSNI media release sent directly to the UK Live Brief newsroom and the force's published statement. Active proceedings: presumption of innocence applies."
  },
  {
    "slug": "east-belfast-castlereagh-road-serious-assault-witness-appeal-january-2027",
    "title": "East Belfast assault leaves man seriously injured: PSNI appeals for CCTV and dashcam footage",
    "abstract": "Police are seeking witnesses after a man in his 30s suffered serious injuries in the Castlereagh Road area of east Belfast over New Year.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2027-01-02T06:34:15Z",
    "url": "https://www.psni.police.uk/latest-news/appeal-information-following-east-belfast-assault-1",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Licensed archive photograph of a PSNI vehicle, not a photograph from Castlereagh Road or of the incident.",
    "sections": [
      [
        "Police investigation",
        "Police say a man in his 30s suffered serious facial injuries following a reported assault near commercial premises in the Castlereagh Road area of east Belfast over the New Year period. The force said on 1 January that he remained in hospital. Enquiries were continuing."
      ],
      [
        "How witnesses can help",
        "Anyone with relevant information or recordings from CCTV, dashcams or doorbell cameras is asked to contact police. The PSNI witness appeal reference is 50 of 01/01/27."
      ],
      [
        "Report information safely",
        "Information can be submitted using the PSNI online witness appeal form or by calling 101. People can also contact Crimestoppers anonymously on 0800 555 111. This appeal relates to the east Belfast incident, not the separate north Belfast investigation reported earlier."
      ]
    ],
    "sources": [
      [
        "PSNI: east Belfast assault appeal, 1 January",
        "https://www.psni.police.uk/latest-news/appeal-information-following-east-belfast-assault-1"
      ],
      [
        "PSNI: submit witness information",
        "https://reporting.psni.police.uk/report/witness-appeals"
      ],
      [
        "Crimestoppers: anonymous reporting",
        "https://crimestoppers-uk.org/"
      ]
    ],
    "note": "Verified from the OFFICIAL [PUBLIC] media statement received directly by UK Live Brief and the matching police website appeal. No suspects have been identified by this report."
  },
  {
    "slug": "cheltenham-new-years-day-racing-cancelled-automatic-ticket-refunds-2027",
    "title": "Cheltenham New Year's Day racing cancelled: full refunds for ticket holders",
    "abstract": "Heavy rain and settling snow forced the Jockey Club to abandon its sold-out 1 January meeting. Ticket holders will receive automatic refunds.",
    "category": "UK News",
    "region": "Cheltenham, Gloucestershire",
    "stamp": "2027-01-01T12:36:55Z",
    "url": "https://www.thejockeyclub.co.uk/cheltenham/events-tickets/new-years-day/",
    "photo": "Cheltenham.racecourse.arp.jpg",
    "caption": "Archive view of Cheltenham Racecourse photographed by Adrian Pingstone in June 2006. This is not a photograph of today's weather or cancellation.",
    "sections": [
      [
        "Why the meeting was cancelled",
        "Cheltenham Racecourse has cancelled its sold-out New Year's Day fixture after a morning inspection found areas of standing water on the track. The Jockey Club said rainfall had been heavier than predicted and snow was starting to settle. The organisers decided that conditions would not become suitable for today's racing."
      ],
      [
        "Will ticket holders get their money back?",
        "The official event page confirms that ticket holders will receive a full refund automatically. People who were planning to attend should not travel to the racecourse for this fixture. Check the organiser's refund and abandonment policy for further details about your booking; the announcement does not give an exact payment-processing timetable."
      ],
      [
        "Check travel conditions",
        "This cancellation comes as the Met Office has issued weather warnings across parts of Britain. Anyone making an unrelated journey in affected areas should check current road and rail conditions and the latest warnings before leaving."
      ]
    ],
    "sources": [
      [
        "Jockey Club: official cancellation and automatic refund confirmation",
        "https://www.thejockeyclub.co.uk/cheltenham/events-tickets/new-years-day/"
      ],
      [
        "Jockey Club: pre-event press release confirming sold-out meeting",
        "https://www.thejockeyclub.co.uk/cheltenham/media/press-releases/2026/12/cheltenham-news-new-years-day-sold-out-with-record-crowd-expected/"
      ],
      [
        "Met Office: current official warnings",
        "https://weather.metoffice.gov.uk/warnings-and-advice/uk-warnings"
      ]
    ],
    "note": "Original consumer news report based on the organiser's official event notice and prior press release; not betting advice. The image is an archive photograph, not event evidence."
  },
  {
    "slug": "birmingham-a38m-aston-expressway-collision-police-dashcam-appeal-january-2027",
    "title": "Birmingham A38(M) collision: police appeal for dashcam footage after three-car crash",
    "abstract": "West Midlands Police reported injuries following a collision on the Aston Expressway on New Year's Day and asked witnesses and motorists with recordings to come forward.",
    "category": "UK News",
    "region": "Birmingham, West Midlands",
    "stamp": "2027-01-01T08:41:00Z",
    "url": "https://www.westmidlands.police.uk/news/west-midlands/news/news/2027/january/appeal-following-collision-on-a38m-aston-expressway/",
    "photo": "A38(M)_Aston_Expressway_-_geograph.org.uk_-_3794152.jpg",
    "caption": "Archive image of the A38(M) Aston Expressway in Birmingham, taken in 2013. Not a photograph of the collision or the present traffic situation.",
    "sections": [
      [
        "Police investigate collision",
        "West Midlands Police say three cars were involved in a collision on Birmingham's A38(M) Aston Expressway on Friday 1 January. One driver was taken to hospital for assessment and the two other drivers sustained minor injuries. Officers are continuing their enquiries."
      ],
      [
        "Travel update",
        "In its statement issued at 8.41am, the force reported that both directions of the road were closed. This was the situation at the time of that statement, not confirmation that the closure is continuing. Motorists should check current conditions with National Highways before travelling."
      ],
      [
        "Witnesses and dashcam recordings",
        "Police have appealed to anyone who witnessed the collision or has dashcam footage to contact them on 101 and quote log 1301. The force's initial statement does not establish legal responsibility for the crash."
      ]
    ],
    "sources": [
      [
        "West Midlands Police: official 1 January appeal",
        "https://www.westmidlands.police.uk/news/west-midlands/news/news/2027/january/appeal-following-collision-on-a38m-aston-expressway/"
      ],
      [
        "National Highways: live travel updates",
        "https://nationalhighways.co.uk/roads-and-travel/live-travel-updates/"
      ]
    ],
    "note": "Original source-checked news report. Road status is attributed to the time of the police statement, and no current closure is asserted without independent confirmation."
  },
  {
    "slug": "groomsport-house-fire-suspected-cannabis-factory-two-arrests-january-2027",
    "title": "House fire exposes suspected cannabis factory in Groomsport as two people are arrested",
    "abstract": "Police say suspected cannabis plants were found after a residential fire in County Down. A man and a woman have been arrested and released on bail while enquiries continue.",
    "category": "UK News",
    "region": "Groomsport, County Down",
    "stamp": "2027-01-01T09:15:46Z",
    "url": "https://www.psni.police.uk/latest-news/fire-leads-cannabis-discovery-groomsport",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle; not the scene of the Groomsport fire or the arrests.",
    "sections": [
      [
        "Fire leads to discovery",
        "An investigation into suspected cannabis production is under way in Groomsport after firefighters attended a residential property on 30 December. The Police Service of Northern Ireland said a small number of plants were discovered after the blaze had been extinguished. No cause of the fire was established in the police statement."
      ],
      [
        "Two people arrested and released on bail",
        "Police arrested a 51-year-old man and a 58-year-old woman on suspicion of permitting premises to be used for the production of a Class B controlled drug. Both have since been released on bail while officers continue their enquiries. An arrest is not a finding of guilt."
      ],
      [
        "Police appeal for information",
        "Chief Inspector Hutchinson said the force is continuing its work against illegal drug supply in Ards and North Down. Anyone with information that may assist should contact the PSNI on 101 and quote reference 915 30/12/26. Information can also be provided anonymously through Crimestoppers on 0800 555 111."
      ]
    ],
    "sources": [
      [
        "PSNI: official Groomsport press release, 1 January 2027",
        "https://www.psni.police.uk/latest-news/fire-leads-cannabis-discovery-groomsport"
      ],
      [
        "PSNI: non-emergency online reporting",
        "https://www.psni.police.uk/report"
      ]
    ],
    "note": "Original UK Live Brief report based on a public PSNI media release received directly on 1 January, cross-checked against the force's published announcement. The investigation is ongoing; the cause of the fire and guilt of either arrested person have not been established."
  },
  {
    "slug": "slough-new-years-day-murder-investigation-two-arrests-january-2027",
    "title": "Two men arrested in Slough murder investigation after New Year’s Day death",
    "abstract": "Thames Valley Police have opened a murder inquiry after a man died in Slough. Two men are in custody on suspicion of murder, and police are asking for witnesses.",
    "category": "UK News",
    "region": "Slough, Berkshire",
    "stamp": "2027-01-01T07:25:12Z",
    "url": "https://www.thamesvalley.police.uk/news/thames-valley/news/2026/december/281226/murder-investigation-launched-following-triple-stabbing--slough/",
    "photo": "Thames_Valley_Police_Station,_Slough_(geograph_7293792).jpg",
    "caption": "Thames Valley Police Station in Slough, photographed in 2022 by JThomas. Archive image; not the scene of this incident.",
    "sections": [
      [
        "Police confirm murder inquiry",
        "Thames Valley Police announced on Friday 1 January that a man in his 40s had died following an incident in Slough. Two other people were injured, including a man who was receiving hospital treatment in a serious condition. The deceased man had not been formally identified when police issued their statement, but his family had been notified and was being offered specialist support."
      ],
      [
        "Two arrests",
        "Police said two local men were arrested on suspicion of murder and remained in custody at the time of the announcement. Investigators have not concluded what happened. Police said they did not believe the wider community was at risk and that residents should expect officers to remain in the area as inquiries continue."
      ],
      [
        "Police request information",
        "Anyone who witnessed anything or has relevant CCTV or dashcam material can contact Thames Valley Police on 101 or through the force’s online reporting service, quoting incident reference 43270000018. The investigation is ongoing. An arrest does not establish guilt, and neither person has been convicted in connection with this incident."
      ]
    ],
    "sources": [
      [
        "Thames Valley Police: official statement and witness appeal, 1 January 2027",
        "https://www.thamesvalley.police.uk/news/thames-valley/news/2026/december/281226/murder-investigation-launched-following-triple-stabbing--slough/"
      ],
      [
        "Thames Valley Police: report information online",
        "https://www.thamesvalley.police.uk/ro/report/"
      ]
    ],
    "note": "Original UK Live Brief report based on the police statement issued on 1 January. The investigation remains active; no speculation about motives or suspects."
  },
  {
    "slug": "london-new-years-day-parade-2027-route-road-closures",
    "title": "London New Year’s Day Parade starts at 1pm: route, free viewing and road closures",
    "abstract": "The capital’s annual New Year’s Day procession is scheduled for 1pm to 4.30pm, with road restrictions in central London and free viewing along the route.",
    "category": "UK News",
    "region": "Central London",
    "stamp": "2027-01-01T07:25:12Z",
    "url": "https://www.visitlondon.com/things-to-do/event/42844535-new-year-s-day-in-london",
    "photo": "London_New_Year's_Day_Parade_2019_-_01.jpg",
    "caption": "London New Year's Day Parade on 1 January 2019, photographed by Garry Knight. This is an archive image, not today's event.",
    "sections": [
      [
        "What is happening today",
        "London's New Year’s Day Parade is due to bring marching bands, dancers and other entertainers to the West End on Friday 1 January. Visit London lists the event as free to watch from the streets, with the procession scheduled to begin at 1pm and end at approximately 4.30pm. It is a separate event from the ticketed New Year’s Eve fireworks."
      ],
      [
        "Where to watch",
        "The route begins on Piccadilly at the Green Park end and proceeds via Piccadilly Circus, Regent Street St James’s, Pall Mall, the Trafalgar Square area and Whitehall towards Westminster. Green Park and Westminster are the suggested Tube stations near the beginning and end respectively. Expect large crowds and allow additional travel time."
      ],
      [
        "Road closures and travelling",
        "The Residents’ Society of Mayfair and St James’s advised that central route closures would be in place by 3.30am on New Year’s Day and that roads were expected to reopen by 8pm. Some streets are subject to separate parking suspensions. Bank holiday rail and Tube services may be less frequent; check current Transport for London information before leaving home."
      ],
      [
        "Weather conditions",
        "With Met Office warnings for wintry weather affecting parts of the country, visitors should monitor the latest forecast and any event or transport updates. Timings may change if conditions require it."
      ]
    ],
    "sources": [
      [
        "Visit London: event times and route",
        "https://www.visitlondon.com/things-to-do/event/42844535-new-year-s-day-in-london"
      ],
      [
        "Residents’ Society of Mayfair and St James’s: traffic arrangements",
        "https://www.rsmsj.com/london-parade-returns-on-new-years-day"
      ],
      [
        "Transport for London: status updates",
        "https://tfl.gov.uk/tube-dlr-overground/status/"
      ],
      [
        "Met Office: UK weather warnings",
        "https://weather.metoffice.gov.uk/warnings-and-advice/uk-warnings"
      ]
    ],
    "note": "Original UK Live Brief event and travel guide. All times are UK local time; arrangements are scheduled, not guaranteed. Archive image marked clearly."
  },
  {
    "slug": "itv-new-years-day-2027-lee-mack-romesh-ranganathan-specials",
    "title": "Lee Mack and Romesh Ranganathan headline ITV’s New Year’s Day quiz specials",
    "abstract": "ITV1 schedules a New Year edition of The 1% Club at 9.05pm, followed by Romesh Ranganathan’s Parents’ Evening at 10pm.",
    "category": "Entertainment",
    "region": "United Kingdom",
    "stamp": "2027-01-01T07:25:12Z",
    "url": "https://www.itv.com/watch/tv-guide/2027-01-01",
    "photo": "Romesh_Ranganathan_in_2015.jpg",
    "caption": "Comedian Romesh Ranganathan in Hyde Park in 2015, photographed by Rory James. Archive portrait, not footage or a still from tonight’s programme.",
    "sections": [
      [
        "Two back-to-back quiz specials",
        "ITV’s New Year’s Day schedule offers two celebrity-led entertainment programmes on Friday evening. The broadcaster lists The 1% Club at 9.05pm on ITV1 and Romesh Ranganathan’s Parents’ Evening immediately afterwards at 10pm."
      ],
      [
        "A family twist for The 1% Club",
        "Lee Mack hosts the first show, with the New Year special grouping contestants with relatives while each contestant still competes individually. The broadcaster says the potential top prize is £100,000. The ITV guide places the programme after Coronation Street, which is scheduled from 8.30pm."
      ],
      [
        "Romesh welcomes celebrity families",
        "ITV’s programme information names Guz Khan and his nephew Obi, Shaun Ryder and his daughter Pearl, and AJ Odudu and her mother Florence as the guest pairs. The quiz is based on how well relatives believe they know one another’s capabilities."
      ],
      [
        "When to watch",
        "The published ITV1 schedule includes Emmerdale at 8pm, Coronation Street at 8.30pm, The 1% Club at 9.05pm and Parents’ Evening at 10pm. Check ITVX’s live guide for last-minute or regional schedule changes. This is a preview; no result or winner is being reported."
      ]
    ],
    "sources": [
      [
        "ITV official 1 January TV guide",
        "https://www.itv.com/watch/tv-guide/2027-01-01"
      ],
      [
        "ITV official festive programme information",
        "https://www.itv.com/presscentre/presscentre/sites/default/files/2026-12/Week%2052-53%20Confirmed%20ITV%20Highlights.pdf#page=7"
      ]
    ],
    "note": "Original UK Live Brief entertainment preview of the public broadcast schedule. No programme stills, film footage or copyrighted music used."
  },
  {
    "slug": "britain-big-cats-leopard-dna-evidence-wildlife-fact-check-2027",
    "title": "Are big cats roaming Britain? What leopard DNA evidence really tells us",
    "abstract": "Police records reveal reported big-cat sightings from Devon and Cornwall to Surrey and Wales. Documented Scottish captures and reported DNA findings do not establish a breeding population.",
    "category": "UK News",
    "region": "Great Britain",
    "stamp": "2027-01-01T06:13:40Z",
    "updated": "2027-01-01T07:13:49Z",
    "url": "https://www.highlifehighland.com/attractions/inverness-museum-and-art-gallery/collections/collection-highlights/felicity",
    "photo": "A_black_panther_(melanistic_african_leopard),_yawning.jpg",
    "caption": "A melanistic leopard named Giza, photographed in Kenya in November 2025 by FlyTheMouse. Illustrative wildlife photograph — NOT a British sighting.",
    "sections": [
      [
        "A question that has never quite gone away",
        "Reports of unusually large cats in rural Britain have generated decades of speculation, from the alleged Beast of Bodmin to sightings in Scotland and southern England. Some witnesses describe dark animals with long tails, but distance, perspective and the absence of independently verified scale can make an ordinary cat appear far larger than it is. This feature reviews existing evidence rather than announcing a new sighting."
      ],
      [
        "Where have people reported seeing big cats?",
        "Devon and Cornwall Police disclosed 13 reports logged between January 2021 and March 2025. In Devon, callers reported animals resembling large cats at Torrington (January 2021), South Molton (November 2021), Kingsbridge and Exminster (August 2022), and Plymouth (August 2022 and October 2023). In Cornwall, reports came from Helston (June 2021), Redruth (December 2021), the Porthleven and Helston area (June 2024), the Camel Trail at Bodmin (July 2024), Newquay (August 2024), Tregony (November 2024) and Penzance (March 2025). The police record confirms that reports were made, not that the animals were identified as non-native wild cats."
      ],
      [
        "Surrey, Wales and the Peak District",
        "Surrey's Police and Crime Commissioner records 362 reported sightings investigated between September 1964 and August 1966. In August 2025, BBC News reported accounts from the Waterers Park area of Knaphill, near Woking, and an investigator gathering reports around Guildford. Dyfed-Powys Police disclosed 23 reports for 2020–2025 across Carmarthenshire, Ceredigion, Pembrokeshire and Powys, including reported panthers, lynx and a leopard. BBC Wildlife has also described unconfirmed reports near Jacob's Ladder, Edale, in the Peak District, around Walton near Tamworth, and near Blackdog, north of Aberdeen. None of these reports establishes a breeding population."
      ],
      [
        "Scotland: confirmed individual animals, not a wild population",
        "In addition to the 1980 puma capture, four lynx were captured near Drumguish, Kingussie, in the Cairngorms in January 2025. The Royal Zoological Society of Scotland described them as illegally released animals. Three survived and were taken into care. This is a documented incident involving non-native cats, not evidence that leopards or pumas are breeding in Britain."
      ],
      [
        "A real puma was captured in Scotland",
        "Inverness Museum and Art Gallery records that a female puma was caught near Cannich, Glen Affric, on 29 October 1980. She was subsequently named Felicity and moved to Highland Wildlife Park. The museum says specialists believed she had been outside captivity for fewer than two days: she was overweight and accustomed to humans. Felicity's preserved remains are held in the museum's collection. This proves an individual puma was present, not that pumas were breeding freely in the Highlands."
      ],
      [
        "Why 1976 is often mentioned",
        "The Dangerous Wild Animals Act 1976 introduced licensing controls for keeping specified dangerous animals, including many non-domestic cats. Some researchers have suggested that owners released animals to avoid these requirements. The legislation is real; the proposed scale of releases and their role in establishing any population are not demonstrated by the act itself."
      ],
      [
        "The two widely reported DNA cases",
        "In May 2023, BBC Wildlife reported that hairs collected near a sheep carcass in Gloucestershire the previous year had produced a 99.9% mitochondrial DNA match to leopard. The laboratory involved was not named in the report. In May 2024, the same publication reported that a swab from a sheep carcass found in Cumbria in October 2023 had yielded DNA assigned to the Panthera genus, probably a leopard, in testing by Professor Robin Allaby's team at the University of Warwick. Neither report establishes that a leopard killed the sheep, that the same animal was involved in both cases, or that the specimens came from a resident wild breeding group. The precise upland location of the Cumbria carcass has not been publicly disclosed in the BBC Wildlife report; it should not be treated as a pinpointed sighting."
      ],
      [
        "Dental marks and competing explanations",
        "Researchers including Professor Andrew Hemmings at the Royal Agricultural University have examined indentations in the bones of prey animals as a possible way to distinguish predators. Media reporting on this work has described some potentially feline-compatible marks, but tooth-mark measurements alone cannot reliably settle the identity of a particular animal or demonstrate a population. A previous government investigation into the Bodmin reports found no confirmed big-cat involvement in the livestock deaths it examined, according to the 1998 parliamentary record. Those historical findings do not rule out every later escape or sighting."
      ],
      [
        "What evidence would settle the question?",
        "A positive DNA identification can be important, but its significance depends on how the sample was collected, whether contamination or other sources were excluded, and whether independent laboratories can reproduce the finding. Allaby has described the need for genetic material from multiple different individuals that can establish relationships and support a living population. Repeated independently verified camera-trap images, reliable genetic sampling and confirmed evidence of reproduction would make the case much stronger."
      ],
      [
        "Our assessment",
        "The historical puma capture and the reported DNA results are worth taking seriously. They do not establish how many non-native big cats exist in Britain today, if any are resident, or whether they reproduce in the wild. Numerical estimates circulating online should not be presented as a verified census. Neither the unverified photographs shared on social media nor witness descriptions alone are proof. If you encounter an unfamiliar animal, keep a safe distance, record the time and general location only if it is safe, and contact the relevant authorities if there is a risk to people or livestock."
      ]
    ],
    "sources": [
      [
        "Inverness Museum and Art Gallery: Felicity the puma (collection record)",
        "https://www.highlifehighland.com/attractions/inverness-museum-and-art-gallery/collections/collection-highlights/felicity"
      ],
      [
        "UK legislation: Dangerous Wild Animals Act 1976",
        "https://www.legislation.gov.uk/ukpga/1976/38"
      ],
      [
        "BBC Wildlife: 2023 report on the Gloucestershire hair sample",
        "https://www.discoverwildlife.com/news/new-dna-evidence-confirms-presence-of-big-cats-in-the-uk"
      ],
      [
        "BBC Wildlife: May 2024 report on the Cumbrian swab",
        "https://www.discoverwildlife.com/animal-facts/mammals/big-cat-british-countryside"
      ],
      [
        "University of Warwick: ecological forensic testing service",
        "https://warwick.ac.uk/fac/sci/lifesci/research/archaeobotany/ecological_forensics/cats/"
      ],
      [
        "BBC Wildlife: further review of the evidence and research needed",
        "https://www.discoverwildlife.com/animal-facts/mammals/big-cats-in-british-countryside"
      ],
      [
        "UK Parliament: 2 February 1998 debate on big cats and the Bodmin investigation",
        "https://hansard.parliament.uk/commons/1998-02-02/debates/4641fb49-7cfa-4ecb-9388-9c7b3916cc52/CommonsChamber"
      ],
      [
        "The Guardian: independent expert responses in 2024",
        "https://www.theguardian.com/world/2024/feb/22/it-was-a-big-cat-claimed-cumbrian-leopard-sighting-fails-to-convince-experts"
      ],
      [
        "Devon & Cornwall Police: 2025 FOI disclosure, incident locations and dates",
        "https://www.devon-cornwall.police.uk/foi-ai/devon--cornwall-police/disclosure-logs/2025-disclosures/big-cat-sightings/"
      ],
      [
        "Surrey Police and Crime Commissioner: historical Surrey puma reports",
        "https://www.surrey-pcc.gov.uk/175th-anniversary-of-surrey-police/the-surrey-puma/"
      ],
      [
        "Dyfed-Powys Police: big cat sightings 449/2026",
        "https://www.dyfed-powys.police.uk/foi-ai/dyfed-powys-police/disclosure-2026/june/big-cat-sightings-4492026/"
      ],
      [
        "BBC Wildlife: locations of historic and reported sightings",
        "https://www.discoverwildlife.com/animal-facts/mammals/big-cats-in-uk"
      ],
      [
        "Royal Zoological Society of Scotland: January 2025 Cairngorms lynx captures",
        "https://www.rzss.org.uk/news/three-captured-lynx-thriving-edinburgh-zoo"
      ],
      [
        "Surrey Panther Watch: independent investigator's witness reporting project",
        "https://surreypantherwatch.co.uk/"
      ]
    ],
    "note": "UK Live Brief original evidence-check feature, published 1 January 2027. Historical reports and secondary laboratory accounts are attributed. The newsroom has not independently tested the DNA or authenticated the social-media collage; an explicitly labelled licensed photograph from Kenya is used instead. No newly confirmed breeding population or current sighting is claimed."
  },
  {
    "slug": "biggest-great-british-rail-sale-yet-4-million-half-price-tickets-on-offer-900e441607",
    "title": "Four million half-price train tickets go on sale from 5 January",
    "abstract": "Britain’s biggest rail sale yet is scheduled for 5–11 January, with discounted fares on selected journeys between 12 January and 24 March.",
    "category": "UK News",
    "region": "Great Britain",
    "stamp": "2027-01-01T00:01:08Z",
    "updated": "2027-01-01T06:09:00Z",
    "url": "https://www.gov.uk/government/news/biggest-great-british-rail-sale-yet-4-million-half-price-tickets-on-offer",
    "photo": "GWR_Hitachi_train_at_Paddington_Station,_London.jpg",
    "caption": "A Great Western Railway Hitachi train at London Paddington. Illustrative archive photograph.",
    "sections": [
      [
        "When can passengers buy tickets?",
        "The Department for Transport announced on New Year's Day that approximately four million tickets will be offered at a discount of at least 50% during a week-long promotion starting on 5 January. The booking window ends on 11 January; eligible journeys are scheduled from 12 January through 24 March 2027."
      ],
      [
        "Examples of advertised fares",
        "The department’s examples include £3.40 between Liverpool and Manchester, £4.50 from Birmingham to London, £12 from London to Exeter and £28.90 from Edinburgh to London. These are examples of promotional fares, not a promise that any particular train or date will be available at that price."
      ],
      [
        "Which tickets are included?",
        "The savings apply to selected Advance and Off-Peak tickets. The government says nearly all train operators are participating, including ScotRail and Transport for Wales. Passengers should compare prices on participating operators' booking sites once the offer begins, and check ticket-specific restrictions or refund terms before buying."
      ],
      [
        "Separate fare cap planned for later this year",
        "The announcement also restates a future cap of 60p per mile for long-distance Anytime tickets after Great British Railways is established in late 2027. This is a separate policy and is not the January promotion."
      ]
    ],
    "sources": [
      [
        "Department for Transport: 1 January rail sale announcement",
        "https://www.gov.uk/government/news/biggest-great-british-rail-sale-yet-4-million-half-price-tickets-on-offer"
      ],
      [
        "National Rail: journey planning and ticket information",
        "https://www.nationalrail.co.uk/"
      ]
    ],
    "note": "Original UK Live Brief consumer report, checked against the Department for Transport announcement received by the newsroom on 1 January. Prices are indicative and subject to availability."
  },
  {
    "slug": "historic-day-in-fight-against-harms-of-smoking-90b401b282",
    "title": "New tobacco sales law starts today: birth-date cutoff and rules for retailers",
    "abstract": "People born on or after 1 January 2009 can no longer legally be sold tobacco, herbal smoking products or cigarette papers in the UK. The rule also covers online sales.",
    "category": "UK News",
    "region": "United Kingdom",
    "stamp": "2027-01-01T00:01:08Z",
    "updated": "2027-01-01T06:09:00Z",
    "url": "https://www.gov.uk/government/news/historic-day-in-fight-against-harms-of-smoking",
    "photo": "No_smoking_sign_@_Canary_Wharf.jpg",
    "caption": "A no-smoking sign at Canary Wharf in 2011. Illustrative archive photo; the new law concerns sales, not a general ban on smoking.",
    "sections": [
      [
        "The birth-date rule is now in force",
        "The Department of Health and Social Care confirmed on 1 January that the new restriction applies across the UK. Retailers must not sell cigarettes, other tobacco products, herbal smoking products or cigarette papers to people whose date of birth is 1 January 2009 or later. The cutoff stays fixed rather than rising with the buyer's age."
      ],
      [
        "What about buying for someone else?",
        "The government also says an adult aged 18 or over commits an offence if they buy or attempt to buy covered products as a proxy for someone whose birth date makes the sale unlawful. The ban covers retail sales both in stores and online. It is not a prohibition on possession or smoking itself."
      ],
      [
        "How the law will be enforced",
        "Trading Standards enforces the new sales rules in England, Scotland and Wales; in Northern Ireland, responsibility rests with district councils. The government's announcement identifies fixed penalties of £200 in England and Wales for unlawful sales, with larger fines possible following prosecution. Retailers should display the revised age-of-sale notice and follow the published guidance for their nation."
      ],
      [
        "What the government says it will do next",
        "The department says it is supporting enforcement and public awareness, while continuing efforts to assist adults who want to stop smoking. Further measures are separate from today's age-of-sale restriction. Existing purchasers who were born before the cutoff remain subject to the usual legal age and other applicable rules."
      ]
    ],
    "sources": [
      [
        "Department of Health and Social Care: 1 January announcement",
        "https://www.gov.uk/government/news/historic-day-in-fight-against-harms-of-smoking"
      ],
      [
        "GOV.UK: retailer guidance",
        "https://www.gov.uk/guidance/selling-tobacco-herbal-smoking-products-and-cigarette-papers"
      ],
      [
        "NHS: support to quit smoking",
        "https://www.nhs.uk/better-health/quit-smoking/"
      ]
    ],
    "note": "Original UK Live Brief report on the law entering force and the newly confirmed enforcement details. The separate six-law overview remains a summary of the wider 2027 timetable."
  },
  {
    "slug": "dependent-family-members-in-work-routes-caseworker-guidance-7510be1a9b",
    "title": "Home Office clarifies Skilled Worker dependant visa rules for medium-skilled jobs",
    "abstract": "Updated guidance published today explains the transitional protections, restrictions when workers change jobs, and exceptions for certain children and prison or approved-premises roles.",
    "category": "Immigration",
    "region": "United Kingdom",
    "stamp": "2027-01-01T00:01:07Z",
    "updated": "2027-01-01T06:09:00Z",
    "url": "https://www.gov.uk/government/publications/dependent-family-members-in-work-routes-immigration-staff-guidance",
    "photo": "Home_Office,_2_Marsham_Street.jpg",
    "caption": "The Home Office building at 2 Marsham Street, London. Archive photograph.",
    "sections": [
      [
        "What has changed today?",
        "UK Visas and Immigration published version 21.0 of its caseworker guidance on work-route dependants on 1 January 2027. It clarifies how restrictions on family members apply to medium-skilled jobs and to certain prison officer and approved-premises roles. This is updated guidance explaining the rules, not a new blanket ban on every Skilled Worker dependant."
      ],
      [
        "The July 2025 protection",
        "For covered medium-skilled occupations, the guidance explains that the lead worker generally needs continuous Skilled Worker permission under the pre-22 July 2025 rules, including a previous grant in a medium-skilled role. The original Certificate of Sponsorship (CoS) must have been assigned before 22 July 2025. Where those conditions are met, eligible dependants may apply even if they did not apply at the same time as the worker."
      ],
      [
        "What happens if someone changes role?",
        "A worker moving into a restricted medium-skilled position without the required earlier medium-skilled grant may be unable to sponsor further dependant applications. The Home Office gives an example of a worker sponsored in a higher-skilled position after July 2025 who moves to a medium-skilled job. Their family's existing dependant permission remains valid until its original expiry, but the family cannot extend on that basis and will need another eligible immigration route or depart when that permission ends. The circumstances and dates matter."
      ],
      [
        "Care workers and limited exceptions",
        "Care and senior care workers have a separate transitional regime applying to continuous permission under the pre-11 March 2024 rules in relevant care occupation codes, with the original application having been made before that date. The guidance also sets out limited child exceptions, including UK-born children and certain applications for permission to stay where the relevant parental-responsibility conditions are satisfied. Prison officers and residential workers in approved premises have a separate exception for in-country dependant applications or applications for UK-born children."
      ],
      [
        "Check the sponsorship list and your own circumstances",
        "The Home Office has also published a revised Temporary Shortage List table effective on 1 January. A job's inclusion on that list does not itself guarantee permission for new dependants. Check the occupation code, sponsorship date, previous grants and relevant Immigration Rules before changing employment or submitting family applications."
      ]
    ],
    "sources": [
      [
        "UKVI: 1 January update to dependant caseworker guidance",
        "https://www.gov.uk/government/publications/dependent-family-members-in-work-routes-immigration-staff-guidance"
      ],
      [
        "UKVI: version 21.0 full guidance, including examples",
        "https://www.gov.uk/government/publications/dependent-family-members-in-work-routes-immigration-staff-guidance/dependent-family-members-in-work-routes"
      ],
      [
        "UKVI: updated Temporary Shortage List",
        "https://www.gov.uk/government/publications/skilled-worker-visa-temporary-shortage-list"
      ],
      [
        "Immigration Rules: Appendix Skilled Worker",
        "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-skilled-worker"
      ]
    ],
    "note": "Original UK Live Brief immigration explainer, based on the Home Office's published guidance and change history. Eligibility depends on the individual circumstances and rules; this is not individual immigration advice."
  },
  {
    "slug": "world-welcomes-2027-edinburgh-hogmanay-uk-countdown-december-2026",
    "title": "UK welcomes 2027 with fireworks in London and Edinburgh",
    "abstract": "London’s Thames-side fireworks and Edinburgh’s Hogmanay celebrations marked midnight as Britain welcomed the new year.",
    "category": "UK News",
    "region": "UK and world",
    "stamp": "2026-12-31T22:35:00Z",
    "url": "https://news.sky.com/story/new-years-eve-latest-first-country-to-enter-2027-at-10am-as-thousands-queue-for-record-breaking-fireworks-13610194?postid=13132529",
    "photo": "Preemptive_Strike_-_geograph.org.uk_-_1642711.jpg",
    "caption": "Fireworks over Edinburgh Castle on New Year’s Eve in 2009. Archive image, not a photograph from tonight.",
    "sections": [
      [
        "Britain welcomes the new year",
        "The UK entered 2027 at midnight GMT. Sky News reported a large fireworks display over the Thames in London, while crowds in Edinburgh watched fireworks near the castle as Hogmanay celebrations continued. The celebrations followed New Year's events across Asia, Oceania and other time zones."
      ],
      [
        "London’s midnight show",
        "The London event marked the beginning of 2027 with a display over the Thames. Sky News reported that organisers had planned approximately 12,000 fireworks. The official London event was ticketed, and the published programme ran through 12.30am."
      ],
      [
        "Edinburgh’s Hogmanay",
        "The city’s organisers had planned street-party entertainment for around 45,000 people, with DJ sets and traditional music. Sky News confirmed the midnight fireworks took place near Edinburgh Castle. The organisers' audience figure is not a verified count of actual attendance."
      ],
      [
        "New Year's Day",
        "Edinburgh’s official programme includes a free music trail on 1 January. Visitors planning to travel today should check transport services and current weather alerts."
      ]
    ],
    "sources": [
      [
        "Sky News: post-midnight coverage, updated 04:03 GMT",
        "https://news.sky.com/story/new-years-eve-latest-first-country-to-enter-2027-at-10am-as-thousands-queue-for-record-breaking-fireworks-13610194?postid=13133646"
      ],
      [
        "Sky News: New Year’s Eve live coverage (updated 21:26 UK time)",
        "https://news.sky.com/story/new-years-eve-latest-first-country-to-enter-2027-at-10am-as-thousands-queue-for-record-breaking-fireworks-13610194?postid=13132529"
      ],
      [
        "Edinburgh Hogmanay: official street party programme",
        "https://edwinterfest.com/hogmanay/news/your-guide-to-the-world-famous-street-party"
      ],
      [
        "Edinburgh Hogmanay: New Year programme",
        "https://edwinterfest.com/hogmanay/news/your-guide-to-hogmanay-31-december-01-january"
      ],
      [
        "City Hall: London New Year's Eve event",
        "https://www.london.gov.uk/events/londons-new-years-eve-2026?source=vanityurl"
      ]
    ],
    "note": "Original UK Live Brief report first published before midnight on 31 December; updated on 1 January to confirm the UK celebrations took place. Archive photographs are clearly labelled.",
    "updated": "2027-01-01T06:09:00Z"
  },
  {
    "slug": "uk-carbon-border-tax-importers-records-january-2027",
    "title": "New UK carbon border tax begins on 1 January: what importers need to know",
    "abstract": "HMRC says businesses handling specified carbon-intensive imports must start keeping records from New Year's Day, with a £50,000 registration threshold and a separate 2028 registration timetable.",
    "category": "Business",
    "region": "United Kingdom",
    "stamp": "2026-12-31T22:35:00Z",
    "url": "https://www.gov.uk/government/collections/carbon-border-adjustment-mechanism",
    "photo": "Containers,_Port_of_Felixstowe_-_geograph.org.uk_-_3307675.jpg",
    "caption": "Shipping containers at the Port of Felixstowe, photographed in 2012. Illustrative archive image.",
    "sections": [
      [
        "What changes from New Year's Day",
        "The UK's Carbon Border Adjustment Mechanism (CBAM) begins on 1 January 2027. It applies to selected imported goods made in the aluminium, cement, fertiliser, hydrogen, iron and steel sectors. The policy seeks to reflect the carbon emissions associated with eligible imported goods in their tax treatment."
      ],
      [
        "Which businesses may need to register",
        "HMRC sets a £50,000 minimum registration threshold. Importers must consider both their expected in-scope import value during the next 30 days and, on the first day of each month, the value during the previous 12 months. Meeting either test can trigger liability. Exemptions apply, including certain goods imported for non-commercial use and goods from specified origins. Check the exact commodity codes and exemptions before drawing conclusions."
      ],
      [
        "Keep records from 1 January 2027",
        "Importers of covered goods should retain the applicable commodity classification, import date, value, weight, origin and evidence supporting any exemption. The obligation to retain records can apply even when a business does not have a tax liability. Businesses should coordinate with suppliers and customs representatives to obtain supporting documents."
      ],
      [
        "Registration is not open until 2028",
        "Under the first-year arrangements, registration opens on 1 January 2028. Businesses that become liable during 2027 generally have until 31 January 2028 to register. The delayed portal opening does not postpone the start of the tax or record-keeping obligations. Check the official policy and HMRC guidance for the rules relevant to individual imports."
      ]
    ],
    "sources": [
      [
        "HMRC: prepare for CBAM",
        "https://www.gov.uk/government/collections/carbon-border-adjustment-mechanism"
      ],
      [
        "HM Treasury and HMRC: policy summary",
        "https://www.gov.uk/government/publications/carbon-border-adjustment-mechanism-cbam-policy-summary/carbon-border-adjustment-mechanism-cbam-policy-summary"
      ],
      [
        "HMRC: record-keeping guidance",
        "https://www.gov.uk/guidance/keeping-records-for-carbon-border-adjustment-mechanism-cbam"
      ],
      [
        "HMRC: registration eligibility guidance",
        "https://www.gov.uk/government/collections/check-if-youll-need-to-register-for-carbon-border-adjustment-mechanism"
      ]
    ],
    "note": "Original UK Live Brief explainer based on current official government guidance. This is general information, not personalised tax advice; individual obligations depend on the goods and applicable exemptions."
  },
  {
    "slug": "bradford-shopping-centre-police-witness-appeal-december-2026",
    "title": "Police appeal for witnesses after reported sexual assault in Bradford shopping centre",
    "abstract": "West Yorkshire Police say a man aged 21 has been arrested in connection with an allegation involving a child. Detectives are asking witnesses to come forward.",
    "category": "UK News",
    "region": "West Yorkshire",
    "stamp": "2026-12-31T20:45:00Z",
    "url": "https://www.westyorkshire.police.uk/news-appeals/appeal-after-sexual-assault-bradford",
    "photo": "Bradford_City_Centre_-_geograph.org.uk_-_8058919.jpg",
    "caption": "Bradford city centre in May 2025. Archive photograph; it does not show the incident or identify anyone involved.",
    "sections": [
      [
        "Police appeal",
        "West Yorkshire Police issued a witness appeal on 31 December after a reported sexual assault involving a girl under 13 at the Flip Out venue in the Broadway Shopping Centre on 30 December. A 21-year-old man was arrested on suspicion of sexual assault and was in custody when the appeal was issued."
      ],
      [
        "How witnesses can help",
        "Police are asking people who visited the venue on Wednesday afternoon and may have relevant information to contact them on 101 or use their online live chat. Quote reference 13260735420. The investigation is ongoing."
      ]
    ],
    "sources": [
      [
        "West Yorkshire Police: official witness appeal",
        "https://www.westyorkshire.police.uk/news-appeals/appeal-after-sexual-assault-bradford"
      ],
      [
        "West Yorkshire Police: live chat",
        "https://www.westyorkshire.police.uk/livechat"
      ]
    ],
    "note": "Original source-checked report. No identifying information about the child is published. An arrest is not a finding of guilt."
  },
  {
    "slug": "aberdeen-325000-drug-recovery-three-charged-december-2026",
    "title": "Three charged after police report £325,000 drug recovery in Aberdeen",
    "abstract": "Police Scotland says two men and a woman have been charged after a search operation on 30 December.",
    "category": "UK News",
    "region": "Scotland",
    "stamp": "2026-12-31T20:45:00Z",
    "url": "https://www.scotland.police.uk/what-s-happening/news/2026/december/three-people-arrested-following-325-000-drugs-recovery-in-aberdeen/",
    "photo": "Aberdeen_Sheriff_Court_-_geograph.org.uk_-_852698.jpg",
    "caption": "Archive photograph of Aberdeen Sheriff Court, taken in 2008. It does not show the defendants or proceedings.",
    "sections": [
      [
        "Police announce recovery",
        "Police Scotland reported that searches in Aberdeen on Wednesday 30 December led to the recovery of controlled drugs and a sum of cash. The force estimated the street value of the drugs at £325,000."
      ],
      [
        "Court process",
        "Two men aged 51 and 21, and a woman aged 51, were arrested and charged in connection with the recovery. Police said the three were due at Aberdeen Sheriff Court on 31 December. UK Live Brief has not verified the outcome of that scheduled appearance."
      ],
      [
        "Reporting concerns",
        "Police Scotland encourages people with information about suspected drug supply to contact 101 or Crimestoppers anonymously."
      ]
    ],
    "sources": [
      [
        "Police Scotland: recovery and charges",
        "https://www.scotland.police.uk/what-s-happening/news/2026/december/three-people-arrested-following-325-000-drugs-recovery-in-aberdeen/"
      ]
    ],
    "note": "Source: Police Scotland release dated 30 December, reviewed on 31 December. Estimated value and allegations are attributed to the force. No finding of guilt is implied."
  },
  {
    "slug": "edinburgh-hogmanay-drone-restricted-airspace-warning-december-2026",
    "title": "Edinburgh police remind drone users of Hogmanay airspace rules after man reported",
    "abstract": "A 32-year-old man has been reported to the Procurator Fiscal in connection with an alleged drone flight during the city's torchlight procession.",
    "category": "UK News",
    "region": "Scotland",
    "stamp": "2026-12-31T20:45:00Z",
    "url": "https://www.scotland.police.uk/what-s-happening/news/2026/december/man-reported-in-edinburgh-after-drone-flown-in-restricted-airspace/",
    "photo": "Edinburgh_,_Scottish_Parliament_Building_-_geograph.org.uk_-_4960135.jpg",
    "caption": "Archive photograph of Edinburgh's Scottish Parliament building; not an image of the incident or Hogmanay celebrations.",
    "sections": [
      [
        "Police announcement",
        "Police Scotland said that a man aged 32 has been reported to the Procurator Fiscal over an alleged drone flight in restricted airspace during the Royal Mile torchlight procession on 29 December."
      ],
      [
        "Hogmanay restrictions",
        "Ahead of the street party, the force reminded drone operators that temporary airspace restrictions apply in the city centre on New Year's Eve and into New Year's Day. Drone operators must check the published aviation notices and applicable restrictions before any flight. The restriction is in place for public safety and security."
      ],
      [
        "Check the aviation notices",
        "The force links to the official aviation circular covering the restrictions and recommends checking current notices and the drone safety map. Reporting a person to prosecutors does not establish guilt."
      ]
    ],
    "sources": [
      [
        "Police Scotland: announcement and official aviation notice",
        "https://www.scotland.police.uk/what-s-happening/news/2026/december/man-reported-in-edinburgh-after-drone-flown-in-restricted-airspace/"
      ],
      [
        "Civil Aviation Authority: drone guidance",
        "https://www.caa.co.uk/drones/"
      ]
    ],
    "note": "Original reporting based on the Police Scotland release of 31 December. Check official live aviation information; the police release contains a year typo in its end date, so precise expiry details are not reproduced."
  },
  {
    "slug": "susan-boyle-new-year-eve-documentary-music-return-december-2026",
    "title": "Susan Boyle hints at dance music return as BBC documentary airs on New Year's Eve",
    "abstract": "The Scottish singer has spoken about future music projects alongside a new documentary exploring her life and career. No release date or James Bond theme deal has been confirmed.",
    "category": "Entertainment",
    "region": "Scotland",
    "stamp": "2026-12-31T20:45:00Z",
    "url": "https://people.com/susan-boyle-bond-theme-unexpected-genre-pivot-new-music-12434457",
    "photo": "Susan_Boyle.jpg",
    "caption": "Susan Boyle performing at Edinburgh Festival Theatre in 2013. Archive photo; not footage from the documentary.",
    "sections": [
      [
        "A New Year's Eve documentary",
        "There’s Only One Susan Boyle is scheduled for BBC One Scotland and BBC iPlayer on 31 December. The programme traces Boyle's journey from West Lothian to international fame following her 2009 Britain's Got Talent appearance, with contributions from people close to her."
      ],
      [
        "What she has said about music",
        "A BBC interview reported by People on 31 December described Boyle’s hopes for new music, including a dance record, and possible live performances in the future. The documentary also explores her return to music."
      ],
      [
        "No confirmed Bond deal",
        "Boyle expressed interest in a future James Bond theme if approached, according to the interview. There has been no confirmed appointment or release schedule for such a song."
      ]
    ],
    "sources": [
      [
        "People: new interview coverage, 31 December",
        "https://people.com/susan-boyle-bond-theme-unexpected-genre-pivot-new-music-12434457"
      ],
      [
        "PA Media: documentary announcement and broadcast date",
        "https://pa.media/blogs/pa-uplifting/susan-boyles-life-story-to-be-told-in-new-documentary/"
      ]
    ],
    "note": "Original write-up based on published interview coverage and PA Media's documentary announcement. No movie footage or unlicensed music is used."
  },
  {
    "slug": "energy-bills-january-2027-100-payment-council-tax-bands",
    "title": "Energy bills rise 26% today: £100 household payments start from 4 January",
    "abstract": "The January cap is now in force, taking the typical annualised figure from £1,723 to £2,166. Eligible households in England can receive a separate £100 payment from 4 January.",
    "category": "UK News",
    "region": "Great Britain",
    "stamp": "2026-12-21T06:59:00Z",
    "url": "https://www.gov.uk/government/publications/household-energy-payment-2027-factsheet-for-households/household-energy-payment-2027-factsheet-for-households",
    "photo": "Electric_meter_-Broomfield_Road,_Coventry,_England-16Jan2014.jpg",
    "caption": "Archive photograph of an electricity meter. Not an illustration of a specific customer's current bill.",
    "sections": [
      [
        "1 January update: new rates now in force",
        "The new Ofgem price cap takes effect today. Around 20 million households on default tariffs are affected, while fixed deals remain protected until the end of their agreed term. Payments under the separate English Household Energy Payment scheme are due to begin on Monday 4 January, not today. The government expects most payments by 31 March and says the scheme is scheduled to close on 31 May. Never rely on an unsolicited link to supply bank details: check your local council’s official website directly."
      ],
      [
        "31 December update: April forecast",
        "Energy consultancy Cornwall Insight estimates the annualised cap for April to June could be £2,148 for a household using typical amounts of gas and electricity and paying by direct debit. That is £18 below the January figure, a reduction of less than 1%. The consultancy says lower wholesale energy costs are expected to be largely offset by higher electricity network costs. The estimate is not an Ofgem announcement and may change."
      ],
      [
        "Confirmed January rise",
        "The regulator has confirmed a £2,166 annualised illustration for 1 January to 31 March 2027, up £443 from £1,723 at equivalent typical usage. Average direct-debit electricity unit rates change from 26.32p to 32.69p per kWh and gas from 7.97p to 10.96p per kWh. Rates vary by region and payment method. The cap limits relevant unit rates and standing charges, not total household bills."
      ],
      [
        "Separate £100 household payment",
        "In England the government says the one-off payment applies to people whose only or main home is in council tax bands A–D on 4 January 2027. The payment is per eligible household, not per person. Devolved administrations have separate arrangements."
      ],
      [
        "Receiving support",
        "Councils will normally use existing council tax direct-debit payment details for eligible households. Other households may be invited to supply bank details through official council channels. If details are not provided by 1 March, the council may credit the council tax account. Some exempt or discounted households may also qualify. The £100 million discretionary fund is intended to support households in hardship outside the automatic scheme."
      ],
      [
        "What this means for bills",
        "Customers on fixed tariffs are not subject to the January cap rise during their current fixed deal. Actual bills depend on energy use and tariff terms. The £100 payment is separate from the price cap and cannot be treated as a permanent reduction in rates."
      ]
    ],
    "sources": [
      [
        "Ofgem: confirmed cap and unit rates",
        "https://www.ofgem.gov.uk/your-energy-supply/your-energy-bill/energy-price-cap-unit-rates-and-standing-charges"
      ],
      [
        "Ofgem: original November announcement",
        "https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027"
      ],
      [
        "Cornwall Insight: December 31 April forecast",
        "https://www.cornwall-insight.com/press-releases/energy-bills-forecast-to-fall-by-just-1-in-april-as-grid-costs-offset-wholesale-drop/"
      ],
      [
        "Government: household payment eligibility",
        "https://www.gov.uk/government/publications/household-energy-payment-2027-factsheet-for-households/household-energy-payment-2027-factsheet-for-households"
      ],
      [
        "Government: discretionary fund",
        "https://www.gov.uk/government/news/100-household-energy-payment-factsheet"
      ]
    ],
    "note": "Originally published 21 December 2026. Updated 31 December with the regulator's confirmed rates and the new Cornwall Insight forecast. April is a forecast only; original article address and household payment coverage retained. Updated again on 1 January when the new cap took effect; payment dates clarified.",
    "updated": "2027-01-01T07:25:12Z"
  },
  {
    "slug": "improvements-to-administrative-review-processing-times-8a1c4ffb07",
    "title": "UK visa reviews: Home Office targets 12-week decisions for new applications in 2027",
    "abstract": "UKVI says administrative reviews can currently take a year or longer. It expects most new overseas reviews from July 2027 and UK-based reviews from December 2027 to be resolved in 12 weeks, but does not guarantee the timescale.",
    "category": "Immigration",
    "region": "United Kingdom",
    "stamp": "2026-12-31T14:58:42Z",
    "url": "https://www.gov.uk/government/publications/improvements-to-administrative-review-processing-times",
    "photo": "Home_Office,_2_Marsham_Street.jpg",
    "caption": "Archive photograph of the Home Office building, London.",
    "sections": [
      [
        "What has changed",
        "UK Visas and Immigration has published a timetable for improving administrative review processing. An administrative review is a way of asking UKVI to reconsider an eligible immigration decision where a caseworking error may have been made. The announcement addresses the speed of reviews, rather than changing which applicants qualify."
      ],
      [
        "Two different target dates",
        "The forecast applies to applications received from July 2027 if made outside the UK, and from December 2027 if made within the UK. UKVI expects most of those applications to be decided within 12 weeks. It explicitly does not promise that older applications will be resolved within that period, or that every new review will meet the target."
      ],
      [
        "How UKVI intends to reduce delays",
        "The department plans to identify invalid submissions earlier, improve case preparation, introduce a replacement system for overseas reviews and recruit more decision makers. It says the new staff will need training and supervision before the full effect is felt. The forecasts are due to be reassessed in six months."
      ],
      [
        "Already waiting for a decision?",
        "The official guidance says UKVI will contact applicants with an update if their review remains undecided after six months, and that delays do not themselves affect their rights. Individual immigration circumstances differ; applicants should use the official administrative review guidance and obtain regulated advice where needed."
      ]
    ],
    "sources": [
      [
        "UKVI: new processing-time guidance",
        "https://www.gov.uk/government/publications/improvements-to-administrative-review-processing-times/improvements-to-administrative-review-processing-times"
      ],
      [
        "Home Office: response to administrative review inspection",
        "https://www.gov.uk/government/publications/response-to-a-report-on-an-inspection-of-administrative-reviews"
      ],
      [
        "GOV.UK: administrative review process",
        "https://www.gov.uk/ask-for-a-visa-administrative-review"
      ]
    ],
    "note": "Original reporting based on the Home Office email alert and official guidance published 31 December. The 12-week figures are forecasts, not a new guaranteed service standard. Consolidates two related government listings into one article."
  },
  {
    "slug": "lurgan-man-charged-driving-offences-december-2026",
    "title": "Man, 35, charged after Lurgan dangerous driving investigation",
    "abstract": "Police say the man faces resisting police and driving-related charges and is expected to appear in court on 27 January.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-31T17:15:14Z",
    "url": "https://www.psni.police.uk/latest-news/man-charged-following-dangerous-driving-lurgan",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle; not a photograph of this incident.",
    "sections": [
      [
        "Latest police update",
        "A man aged 35 who was arrested in Lurgan on New Year’s Eve has now been charged, the Police Service of Northern Ireland confirmed in an evening update. Police said the allegations include resisting officers and several motoring offences."
      ],
      [
        "Court hearing",
        "The man is expected at Craigavon Magistrates’ Court on Wednesday 27 January 2027. The charges are subject to review by the Public Prosecution Service. No court finding has been made in this case."
      ]
    ],
    "sources": [
      [
        "PSNI: official incident update",
        "https://www.psni.police.uk/latest-news/man-charged-following-dangerous-driving-lurgan"
      ],
      [
        "PSNI: earlier arrest announcement",
        "https://www.psni.police.uk/latest-news/man-arrested-lurgan-following-dangerous-driving"
      ]
    ],
    "note": "Original report combines the morning arrest and evening charge releases into one story. A charge is not a finding of guilt."
  },
  {
    "slug": "belfast-king-street-fight-two-arrests-december-2026",
    "title": "Two men arrested and treated in hospital after Belfast city centre fight",
    "abstract": "Police say two men aged 41 and 43 were arrested on suspicion of causing grievous bodily harm with intent after an incident in King Street.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-31T17:03:24Z",
    "url": "https://www.psni.police.uk/latest-news/police-belfast-make-two-arrests-following-report-men-fighting",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle; not a photograph of this incident.",
    "sections": [
      [
        "Two men treated",
        "Police were called to King Street on 31 December after reports of injured men fighting. Officers located two men, aged 41 and 43, and both received hospital treatment. The PSNI said neither man's injuries were believed to be life-threatening at the time of its statement."
      ],
      [
        "Investigation and public appeal",
        "Both men were arrested on suspicion of grievous bodily harm with intent. Police said they remained in custody when the statement was issued. Witnesses and anyone with footage are asked to contact police on 101, quoting reference 712 of 31/12/26."
      ]
    ],
    "sources": [
      [
        "PSNI: official incident update",
        "https://www.psni.police.uk/latest-news/police-belfast-make-two-arrests-following-report-men-fighting"
      ],
      [
        "PSNI: witness appeal reporting form",
        "https://reporting.psni.police.uk/report/witness-appeals"
      ]
    ],
    "note": "Original report from PSNI's public release to the newsroom. Suspicions are not findings of guilt; custody and injury information may change."
  },
  {
    "slug": "cookstown-kidnapping-renewed-witness-appeal-december-2026",
    "title": "Police renew appeal for witnesses to Cookstown kidnapping investigation",
    "abstract": "Detectives are seeking witnesses and dashcam footage in connection with the reported kidnapping of a 28-year-old man on 18 December.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-31T16:17:18Z",
    "url": "https://www.psni.police.uk/latest-news/renewed-appeal-information-following-cookstown-kidnapping",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle; not a photograph of this incident.",
    "sections": [
      [
        "Renewed investigation appeal",
        "Detectives investigating a reported kidnapping in Cookstown on 18 December are seeking additional witnesses. The alleged victim was a 28-year-old man. The PSNI said a 17-year-old male was previously arrested and subsequently charged."
      ],
      [
        "Who police want to hear from",
        "The renewed appeal is directed at people who were in Cookstown town centre late on 17 December or in the early hours of 18 December, and motorists travelling towards Cookstown on Dungannon Road that morning. The official appeal gives the precise time windows. Witnesses can call 101 and quote CW 74 18/12/26, or submit relevant footage using the PSNI appeal form."
      ]
    ],
    "sources": [
      [
        "PSNI: official incident update",
        "https://www.psni.police.uk/latest-news/renewed-appeal-information-following-cookstown-kidnapping"
      ],
      [
        "PSNI: witness appeal form",
        "https://reporting.psni.police.uk/appeals"
      ]
    ],
    "note": "Original reporting on the renewed appeal received 31 December. The young person is not identified and no finding of guilt is implied."
  },
  {
    "slug": "portadown-a3-kernan-loop-collision-five-hospitalised-december-2026",
    "title": "Five taken to hospital after two-vehicle collision in Portadown",
    "abstract": "The A3 Kernan Loop has reopened following the New Year’s Eve collision; police are appealing for witnesses and dashcam footage.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-31T15:24:17Z",
    "url": "https://www.psni.police.uk/latest-news/appeal-information-following-two-vehicle-collision-portadown",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle; not a photograph of this incident.",
    "sections": [
      [
        "Five people treated",
        "Police and ambulance teams attended a two-vehicle road collision in the A3 Kernan Loop area on 31 December. Five people were taken to hospital. The PSNI said their injuries were not believed to be life-threatening at the time of its update."
      ],
      [
        "Road reopened; witnesses sought",
        "The road restriction announced earlier in the day has been lifted. Police are investigating and want to hear from witnesses or people with dashcam or other video evidence. Call 101 and quote 482 31/12/26, or use the online witness appeal service."
      ],
      [
        "Separate collision",
        "This incident is separate from the fatal collision earlier in December for which PSNI issued a renewed appeal on 30 December."
      ]
    ],
    "sources": [
      [
        "PSNI: official incident update",
        "https://www.psni.police.uk/latest-news/appeal-information-following-two-vehicle-collision-portadown"
      ],
      [
        "PSNI: witness appeal form",
        "https://reporting.psni.police.uk/appeals"
      ]
    ],
    "note": "Original report based on two PSNI updates received on 31 December. Latest road and casualty information is attributed to police."
  },
  {
    "slug": "belfast-tomb-street-homeless-outreach-eggs-police-appeal-december-2026",
    "title": "Police investigate reports of eggs thrown at Belfast homeless people and volunteers",
    "abstract": "Officers are investigating suspected criminal damage and common assault during an outreach session in Tomb Street on 29 December.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-31T10:08:00Z",
    "url": "https://www.psni.police.uk/latest-news/police-belfast-investigating-after-report-criminal-damage",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle; not a photograph of this incident.",
    "sections": [
      [
        "Outreach incident",
        "Belfast police are investigating an incident reported during a volunteer outreach session in the Tomb Street area on 29 December. According to the PSNI, eggs were allegedly thrown at volunteers and people experiencing homelessness. The investigation concerns reported common assault and criminal damage."
      ],
      [
        "Witnesses sought",
        "Police are asking anyone who knows about the incident to call 101 and quote 1050 30/12/26. Anonymous information can also be submitted to Crimestoppers on 0800 555 111. No suspect or motive was confirmed in the release."
      ]
    ],
    "sources": [
      [
        "PSNI: official incident update",
        "https://www.psni.police.uk/latest-news/police-belfast-investigating-after-report-criminal-damage"
      ],
      [
        "PSNI: witness appeal reporting form",
        "https://reporting.psni.police.uk/report/witness-appeals"
      ]
    ],
    "note": "Original reporting based on the public PSNI press release sent to UK Live Brief and the official police website."
  },
  {
    "slug": "scotland-emergency-services-new-year-honours-2027",
    "title": "Six Scottish emergency service personnel recognised in New Year Honours",
    "abstract": "Two police officers, three fire service personnel and an ambulance paramedic are among the Scottish recipients of the King's 2027 honours.",
    "category": "UK News",
    "region": "Scotland",
    "stamp": "2026-12-31T16:06:58Z",
    "url": "https://www.gov.scot/news/the-kings-new-year-honours-2027-police-fire-and-ambulance/",
    "photo": "Edinburgh_,_Scottish_Parliament_Building_-_geograph.org.uk_-_4960135.jpg",
    "caption": "Archive photograph of the Scottish Parliament building in Edinburgh; illustrative, not a photograph of the people or projects in this report.",
    "sections": [
      [
        "Police medals",
        "Constable Paul Morgan and Special Constable Stephen Ferguson receive the King's Police Medal. The Scottish Government highlighted Morgan's mountain rescue leadership and support for families, while Ferguson has contributed more than 28,000 hours of voluntary policing over more than 38 years."
      ],
      [
        "Fire and ambulance services",
        "David Bennett, David Farries and John Irving of the Scottish Fire and Rescue Service are recipients of the King's Fire Service Medal. Their contributions include firefighter safety, support for on-call services and long-standing community service. Scottish Ambulance Service special operations paramedic Steven Band receives the King's Ambulance Service Medal."
      ],
      [
        "Recognition across Scotland",
        "The six names were announced in a dedicated Scottish Government release on 30 December, covering the emergency services. The official list gives the full individual citations."
      ]
    ],
    "sources": [
      [
        "Scottish Government: emergency service honours and citations",
        "https://www.gov.scot/news/the-kings-new-year-honours-2027-police-fire-and-ambulance/"
      ]
    ],
    "note": "Original report based on the official Scottish Government news briefing received 31 December. This Scottish list is separate from the Northern Ireland police honours report."
  },
  {
    "slug": "scotland-changing-places-accessible-toilets-funding-december-2026",
    "title": "Scotland funds nearly 40 new Changing Places toilets with £4.3m investment",
    "abstract": "Funding will support specialist accessible toilets across 22 council areas, including community buildings, leisure venues and visitor attractions.",
    "category": "UK News",
    "region": "Scotland",
    "stamp": "2026-12-31T16:06:58Z",
    "url": "https://www.gov.scot/news/improving-facilities-for-people-with-disabilities/",
    "photo": "Edinburgh_,_Scottish_Parliament_Building_-_geograph.org.uk_-_4960135.jpg",
    "caption": "Archive photograph of the Scottish Parliament building in Edinburgh; illustrative, not a photograph of the people or projects in this report.",
    "sections": [
      [
        "New accessible facilities",
        "The Scottish Government has allocated £4.3 million in its second round of Changing Places toilet funding. It says the money will support nearly 40 additional installations across 22 local authority areas. The fund is being administered by Inspiring Scotland."
      ],
      [
        "Why Changing Places matter",
        "Changing Places toilets are larger than standard accessible toilets and are fitted with equipment such as a height-adjustable changing bench and hoist. They help people who need more space and assistance to use a toilet safely when away from home, including people with profound and multiple learning disabilities."
      ],
      [
        "Where projects are planned",
        "Examples of funded projects include sports centres in Angus, Benmore Botanic Garden, North Edinburgh Arts, a community hub in Fife and a campus in Shetland. The Scottish Government says that the two funding rounds together could deliver up to 116 new facilities. Announced funding does not mean all locations are already open."
      ]
    ],
    "sources": [
      [
        "Scottish Government: announcement and list of examples",
        "https://www.gov.scot/news/improving-facilities-for-people-with-disabilities/"
      ]
    ],
    "note": "Original report based on Scottish Government announcement dated 30 December and daily news briefing received 31 December."
  },
  {
    "slug": "cambridgeshire-fire-service-waterbeach-outwell-incidents-december-2026",
    "title": "Fire crews tackle Waterbeach house blaze and free man after Outwell crash",
    "abstract": "Cambridgeshire Fire and Rescue Service has confirmed details of two separate incidents on 30 December, including an accidental house fire and an A1101 collision.",
    "category": "UK News",
    "region": "Cambridgeshire",
    "stamp": "2026-12-31T10:01:00Z",
    "url": "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026-12-30-house-fire-waterbeach",
    "photo": "Cambridge-TL-cab-2.jpg",
    "caption": "Archive photograph of a Cambridge fire appliance, not an image of either incident.",
    "sections": [
      [
        "Waterbeach house fire",
        "Fire crews from Cambridge, Sawston and Burwell attended Wiles Close on Wednesday evening after a first-floor bedroom fire spread towards the roof. The house had been evacuated before firefighters reached it. The service said the blaze was accidental and that crews had returned to their stations by 11.20pm."
      ],
      [
        "Outwell road collision",
        "Earlier that day, firefighters from Wisbech attended a two-vehicle collision on the A1101 near Outwell. Crews freed a man using specialist equipment and handed him into the care of ambulance staff. His subsequent condition was not confirmed by the fire service."
      ],
      [
        "Two separate reports",
        "Both incidents occurred on 30 December and were included in the service's incident email update on 31 December. They are not connected."
      ]
    ],
    "sources": [
      [
        "Cambridgeshire Fire and Rescue Service: Waterbeach house fire",
        "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026-12-30-house-fire-waterbeach"
      ],
      [
        "Cambridgeshire Fire and Rescue Service: A1101 collision",
        "https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026-12-30-road-traffic-collision-a1101"
      ]
    ],
    "note": "Original regional incident roundup based on the official fire service notification; no claim about unconfirmed injuries."
  },
  {
    "slug": "six-uk-law-changes-to-watch-2027",
    "title": "Six UK law and policy changes in 2027: what is confirmed and what is still planned",
    "abstract": "From today’s tobacco sales restrictions to April’s minimum wage rise and planned May social media age rules, here is the verified timetable for six changes in 2027.",
    "category": "UK News",
    "region": "United Kingdom",
    "stamp": "2026-12-31T14:53:03Z",
    "url": "https://www.gov.uk/guidance/selling-tobacco-herbal-smoking-products-and-cigarette-papers",
    "photo": "Westminster_palace.jpg",
    "caption": "Archive photograph of the Palace of Westminster. The photograph does not depict the passage of any of the measures discussed.",
    "sections": [
      [
        "1 January: new tobacco sales restriction",
        "As of 1 January 2027, retailers across the UK must not sell tobacco, herbal smoking products or cigarette papers to anyone born on or after 1 January 2009. The birth-date cutoff remains the same as those individuals get older. This is a restriction on sales, not a general ban on smoking or possession."
      ],
      [
        "1 April: higher minimum wage",
        "The UK National Living Wage for eligible workers aged 21 and over rises from £12.71 to £13.21 an hour, an increase of 3.9%. The minimum for people aged 18 to 20 becomes £11.27, and the rate for workers aged 16 to 17 and qualifying apprentices becomes £8.31. The apprentice rate has specific age and first-year eligibility rules."
      ],
      [
        "1 April and 1 November: leaseholder protections in England",
        "The government has set out phased changes to help leaseholders obtain information about service charges and challenge unfair costs. From April, the reforms include improved access to charge records and protections over landlords’ litigation costs. Further requirements on billing and insurance information are scheduled for November 2027, with some social-landlord reporting requirements following in November 2028. These are separate from the wider Commonhold and Leasehold Reform Bill, which was introduced in November 2026 and is still subject to the legislative process."
      ],
      [
        "19 May: England’s restrictions on plastic wet wipes",
        "Businesses in England will generally be prohibited from selling or supplying single-use wet wipes containing plastic to consumers. Plastic-free and genuinely reusable products remain available. The rules provide exceptions for medical use, certain pharmacy sales on request and business-to-business supply. The devolved nations have separate implementation dates."
      ],
      [
        "26 May: proposed minimum social media account age",
        "Draft regulations laid before Parliament on 8 December would require covered services to prevent children under 16 from accessing accounts. The government has announced 26 May 2027 as its intended start date, subject to approval by Parliament. Ofcom is expected to confirm the covered services in May. The proposed restriction does not prohibit all internet use by children; educational, messaging and music streaming services are among those the government says will remain accessible."
      ],
      [
        "Spring 2027: Martyn’s Law expected to begin",
        "The Security Industry Authority says the Terrorism (Protection of Premises) Act 2025 is expected to take effect in spring 2027. The Act creates preparedness duties for qualifying publicly accessible premises and events, with requirements designed to improve public safety. The regulator published preparation guidance on 15 December. A specific commencement date should not be assumed until officially confirmed."
      ],
      [
        "What to watch in the new year",
        "The tobacco sales rule is now in force, while the wage change and English wet-wipe rules have published dates. The leaseholder measures are phased, the social media plans remain draft regulations, and Martyn’s Law has an expected implementation window. Readers should check the linked official guidance for eligibility, territorial coverage and any subsequent announcements."
      ]
    ],
    "sources": [
      [
        "Department of Health and Social Care: commencement confirmed 1 January",
        "https://www.gov.uk/government/news/historic-day-in-fight-against-harms-of-smoking"
      ],
      [
        "GOV.UK: tobacco sales guidance from 1 January",
        "https://www.gov.uk/guidance/selling-tobacco-herbal-smoking-products-and-cigarette-papers"
      ],
      [
        "Low Pay Commission: April 2027 wage rates",
        "https://www.gov.uk/government/news/lpc-recommendations-take-the-national-living-wage-to-1321"
      ],
      [
        "Housing ministry: leaseholder service charge reforms",
        "https://www.gov.uk/government/news/flat-owners-handed-massive-boost-to-fight-rip-off-service-charges"
      ],
      [
        "Legislation: Service and Administration Charges (England) Regulations 2026",
        "https://www.legislation.gov.uk/uksi/2026/1190/made"
      ],
      [
        "GOV.UK: England wet wipes guidance",
        "https://www.gov.uk/guidance/plastic-wet-wipes-ban"
      ],
      [
        "GOV.UK: planned social media account age requirements",
        "https://www.gov.uk/government/news/childhood-first-government-raises-social-media-age-to-16-from-may-2027"
      ],
      [
        "UK Parliament: draft affirmative statutory instrument",
        "https://statutoryinstruments.parliament.uk/instrument/z5Gku103/"
      ],
      [
        "Security Industry Authority: Martyn’s Law preparations",
        "https://www.gov.uk/government/news/sia-encourages-premises-and-events-to-get-ready-for-martyns-law"
      ],
      [
        "Housing ministry: Commonhold and Leasehold Reform Bill",
        "https://www.gov.uk/government/collections/commonhold-and-leasehold-reform-bill"
      ]
    ],
    "note": "Original UK Live Brief year-end explainer, independently checked on 31 December 2026 against legislation, parliamentary records and official announcements. Planned measures are distinguished from confirmed dates. No third-party social media artwork has been reproduced. Updated 1 January to confirm the tobacco sales rule is in force; the other dates and planned status remain unchanged.",
    "updated": "2027-01-01T06:09:00Z"
  },
  {
    "slug": "erasmus-student-visa-changes-31-december-2026",
    "title": "UK student visa rules change today as Erasmus+ returns in 2027",
    "abstract": "Home Office guidance published on 31 December explains new flexibility for eligible Erasmus+ placements, including study at licensed schools and longer course-related work placements.",
    "category": "Immigration",
    "region": "United Kingdom",
    "stamp": "2026-12-31T07:33:02Z",
    "url": "https://www.gov.uk/government/publications/student-route-caseworker-guidance/student-and-child-student",
    "photo": "British_biometric_passport.jpg",
    "caption": "Archive illustration of a British passport. It is not a visa or evidence of an individual immigration decision.",
    "sections": [
      [
        "What changes on 31 December",
        "The UK is due to rejoin Erasmus+ on 1 January 2027. Changes to the Student and Child Student immigration routes were introduced in stages on 8 October and 31 December 2026; the Home Office's updated caseworker guidance explains how they apply to qualifying exchange participants coming to the UK."
      ],
      [
        "Schools and courses",
        "For qualifying exchanges, a licensed participating state-funded school or academy can sponsor students under the applicable Student or Child Student rules. Some eligible courses can be below degree level, and do not have to result in an approved qualification. Check the specific route, age, course level and provider requirements."
      ],
      [
        "Course-related work placements",
        "Under the special Erasmus+ provisions, the usual restriction on the proportion of an eligible course spent on its work placement does not apply. That flexibility is for the sponsored course and scheme, not unrestricted permission to work in any job."
      ],
      [
        "Evidence is still required",
        "The applicant needs written evidence of the placement, including its nature, location and dates. The sponsor must be participating in the programme and have received the relevant funding before issuing a Confirmation of Acceptance for Studies that relies on these flexibilities. All remaining applicable visa requirements still apply."
      ],
      [
        "Who is not automatically covered",
        "Erasmus+ is an education, training, youth and sport exchange programme. Rejoining it does not automatically grant a visa, change the general Graduate route, or give every student the right to work full time. Applicants should check the scheme and relevant immigration rules with their participating institution before applying."
      ]
    ],
    "sources": [
      [
        "Home Office: Student and Child Student caseworker guidance, updated 31 December 2026",
        "https://www.gov.uk/government/publications/student-route-caseworker-guidance/student-and-child-student"
      ],
      [
        "Home Office: Statement of Changes HC 791, 10 December 2026",
        "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026-accessible"
      ],
      [
        "UK government: agreement to rejoin Erasmus+ in 2027",
        "https://www.gov.uk/government/news/uk-and-eu-finalise-agreement-to-bring-uk-into-erasmus-in-2027"
      ]
    ],
    "note": "Original explanation checked against Home Office guidance and the published rule changes. General information, not personalised immigration advice."
  },
  {
    "slug": "aldi-christmas-sales-65-million-transactions-december-2026",
    "title": "Aldi reports record 65 million Christmas transactions but sales stay flat at £1.65bn",
    "abstract": "The discount supermarket says shoppers bought nine million more items in the four weeks to Christmas Eve, while lower prices helped keep revenue level with 2025.",
    "category": "Business",
    "region": "United Kingdom",
    "stamp": "2026-12-31T07:33:01Z",
    "url": "https://www.reuters.com/business/retail-consumer/aldis-british-arm-reports-record-christmas-transactions-price-cuts-keep-sales-2026-12-30/",
    "photo": "Aldi_Superstore_-_geograph.org.uk_-_1013876.jpg",
    "caption": "Archive photograph of an Aldi shop on Manchester Road in Hyde; not a photograph taken during the 2026 Christmas trading period.",
    "sections": [
      [
        "More shopping, similar revenue",
        "Aldi's UK business reported its festive trading figures on 30 December. Over the four weeks ending on Christmas Eve, customers completed 65 million transactions and the supermarket recorded £1.65 billion in turnover. The total sales value was broadly unchanged from a year earlier."
      ],
      [
        "Why turnover did not rise",
        "The retailer said it sold nine million additional items during the period, but its prices averaged 1.1% below those a year earlier. The two measures help explain why higher sales volumes did not translate into higher cash takings."
      ],
      [
        "Cost pressure in January",
        "The company said it intends to keep competing on grocery prices in 2027. That is a company commitment rather than an independent finding that every product will be the cheapest. Household bills remain under pressure as Ofgem's next energy cap period begins on 1 January."
      ],
      [
        "What the figures mean",
        "A transaction is a checkout purchase, so the 65 million figure is not a count of separate customers. The £1.65 billion represents revenue over four weeks, not profit for the year. Other supermarket trading reports will provide a wider picture of Christmas demand."
      ]
    ],
    "sources": [
      [
        "Reuters: Aldi Christmas trading update, 30 December 2026",
        "https://www.reuters.com/business/retail-consumer/aldis-british-arm-reports-record-christmas-transactions-price-cuts-keep-sales-2026-12-30/"
      ],
      [
        "PA reporting via The Independent, 30 December 2026",
        "https://www.the-independent.com/news/business/aldi-britain-ireland-holly-williams-b3109968.html"
      ],
      [
        "Ofgem: January to March 2027 price-cap changes",
        "https://www.ofgem.gov.uk/news/changes-energy-price-cap-between-1-january-and-31-march-2027"
      ]
    ],
    "note": "Original UK Live Brief write-up of the company's reported results, cross-checked against Reuters and PA. No direct company statement was obtained by the newsroom."
  },
  {
    "slug": "nick-park-lando-norris-new-year-honours-2027",
    "title": "Wallace & Gromit creator Nick Park awarded knighthood; F1 champion Lando Norris receives MBE",
    "abstract": "The 2027 New Year Honours list recognises the animator for creative and charitable service and the racing driver for his contribution to motorsport and charity.",
    "category": "Entertainment",
    "region": "United Kingdom",
    "stamp": "2026-12-31T07:33:00Z",
    "url": "https://www.gov.uk/government/publications/new-year-honours-list-2027",
    "photo": "Nick_Park_2018.jpg",
    "caption": "Nick Park pictured in Berlin in 2018. Archive photograph; not taken at an honours ceremony.",
    "sections": [
      [
        "A knighthood for Nick Park",
        "The government published the 2027 New Year Honours on 30 December. The list includes a knighthood for Nicholas Wulstan Park, the filmmaker and animator behind Wallace & Gromit, for his contribution to animation, the creative sector and charity."
      ],
      [
        "An MBE for Lando Norris",
        "Formula 1 driver Lando Norris, who secured his first world championship in 2025, is among those awarded an MBE. His award recognises work in motorsport and charity. The honour is separate from any sporting title or race result."
      ],
      [
        "Beyond familiar names",
        "The Wales Office said 1,171 recipients were recognised in this year's list, with community work, campaigning and fundraising among the contributions celebrated. The official list also records people working across public service, education and other fields."
      ],
      [
        "Read the full list",
        "The official government publication includes the names and award details. The Gazette also publishes honours notices. These announcements confirm the awards; they do not mean that every investiture ceremony has already taken place."
      ]
    ],
    "sources": [
      [
        "Office for the Prime Minister and Cabinet: complete New Year Honours List 2027",
        "https://www.gov.uk/government/publications/new-year-honours-list-2027"
      ],
      [
        "The Gazette: official honours list",
        "https://www.thegazette.co.uk/all-notices/content/new-year-honours-list-2027"
      ],
      [
        "Reuters: arts and sports recipients, 30 December",
        "https://www.reuters.com/world/uk/wallace-gromit-creator-f1-champion-star-uk-new-year-honours-2026-12-30/"
      ],
      [
        "Wales Office: national and Welsh honours totals",
        "https://www.gov.uk/government/news/uk-celebrates-recipients-from-wales-in-hm-the-kings-new-year-honours-list--2"
      ]
    ],
    "note": "Original arts-and-sport reporting based on the official national honours list and independent reporting. Separate from UK Live Brief's earlier regional police honours story."
  },
  {
    "slug": "martin-kelly-belfast-renewed-missing-person-appeal-december-2026",
    "title": "Nearly 21 years missing: police renew appeal for Martin Kelly",
    "abstract": "The Police Service of Northern Ireland has appealed again for information about Martin Kelly, who disappeared from Belfast on New Year’s Day 2006.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-31T06:50:02Z",
    "url": "https://www.psni.police.uk/latest-news/renewed-appeal-missing-martin-kelly",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle. The police-supplied photograph of Martin Kelly appears below.",
    "sections": [
      [
        "What is known",
        "Martin went to Pat’s Bar in Garmoyle Street, Belfast, with friends on 1 January 2006. Police say he stayed after the others left and was last seen leaving at around 7.10pm. His disappearance remains unresolved nearly 21 years later."
      ],
      [
        "Police description",
        "Police described Martin at the time of his disappearance as slim, around six feet one inch tall, with short dark hair. He was wearing blue jeans and a black Guinness T-shirt."
      ],
      [
        "Investigation and renewed appeal",
        "Detectives have conducted extensive enquiries, including land and water searches, interviews and examination of CCTV. The PSNI says it will continue investigating any fresh leads. Police have not announced what happened to Martin."
      ],
      [
        "How the public can help",
        "Anyone with relevant information should contact police on 101. Information can also be passed to Crimestoppers on 0800 555 111 or Missing People on 116 000. Please share information with the appropriate organisation rather than speculating publicly."
      ]
    ],
    "sources": [
      [
        "PSNI: renewed public appeal, 31 December 2026",
        "https://www.psni.police.uk/latest-news/renewed-appeal-missing-martin-kelly"
      ],
      [
        "PSNI: previous appeal, 1 January 2026",
        "https://www.psni.police.uk/latest-news/appeal-information-20th-anniversary-martin-kellys-disappearance"
      ]
    ],
    "note": "Original reporting based on the official PSNI press release supplied directly to the newsroom and the public appeal. The release embargo expired at 00:01 GMT on 31 December. The accompanying photograph was provided by the PSNI for the appeal; it is an archival image of Martin Kelly."
  },
  {
    "slug": "psni-four-officers-new-year-honours-2027",
    "title": "Four Northern Ireland police officers recognised in New Year Honours 2027",
    "abstract": "Sergeant Shane Tohill has received an MBE, with King's Police Medals awarded to Emma Neill, Damien Walsh and Gavin Harvey.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-31T06:50:01Z",
    "url": "https://www.psni.police.uk/latest-news/four-new-year-honours-awarded-officers-police-service-northern-ireland",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive PSNI vehicle photograph; it does not depict the recipients.",
    "sections": [
      [
        "Four awards",
        "The Police Service of Northern Ireland announced the four awards on 30 December as part of the 2027 New Year Honours list. The recipients have been recognised for service to policing and public safety."
      ],
      [
        "MBE for Sergeant Shane Tohill",
        "Tohill has served for more than 20 years. The police service highlighted his work supporting colleagues and his involvement with Special Olympics Ireland and the Law Enforcement Torch Run."
      ],
      [
        "Three King's Police Medals",
        "Detective Chief Superintendent Emma Neill was recognised for leadership in tackling organised crime. Sergeant Damien Walsh has worked to build community relationships in Derry/Londonderry, including initiatives addressing violence against women and girls. Detective Constable Gavin Harvey has served for over three decades, including work supporting victims of domestic abuse."
      ],
      [
        "National honours list",
        "Chief Constable Jon Boutcher congratulated the recipients and their families. The awards form part of the wider New Year Honours announced on 30 December; the full Home Office list is linked below."
      ]
    ],
    "sources": [
      [
        "PSNI: official announcement, 30 December",
        "https://www.psni.police.uk/latest-news/four-new-year-honours-awarded-officers-police-service-northern-ireland"
      ],
      [
        "Home Office: New Year Honours list 2027",
        "https://www.gov.uk/government/publications/new-year-honours-list-2027-home-office"
      ]
    ],
    "note": "Original report from the directly received PSNI media release, verified against the police service's public announcement and the Home Office honours list. This is a distinct Northern Ireland report, not a duplicate of the national list."
  },
  {
    "slug": "portadown-fatal-collision-renewed-witness-appeal-december-2026",
    "title": "Police issue renewed witness appeal after John Conn dies in Portadown collision",
    "abstract": "The PSNI is seeking information from motorists who travelled along Gilford Road on 9 December, following the death of a 77-year-old pedestrian.",
    "category": "UK News",
    "region": "Northern Ireland",
    "stamp": "2026-12-30T21:14:16Z",
    "url": "https://www.psni.police.uk/latest-news/renewed-appeal-information-fatal-portadown-collision",
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive PSNI vehicle photograph. It does not show the collision, the vehicle involved or the victim.",
    "sections": [
      [
        "New appeal received by the newsroom",
        "The Police Service of Northern Ireland contacted UK Live Brief on 30 December with a renewed appeal for witnesses to the collision on Gilford Road in Portadown on 9 December. Police identified the pedestrian who died as John Conn, aged 77, from the local area. The collision investigation remains ongoing."
      ],
      [
        "Who police want to hear from",
        "Investigators are asking road users who were near the Long Lane junction between 5.25pm and 5.35pm on 9 December to come forward. They are especially interested in occupants of two cars believed to have been travelling towards Portadown behind a bus: one dark-coloured and the other a light-coloured saloon. People with relevant dashcam recordings may also be able to assist."
      ],
      [
        "How to contact investigators",
        "Call the PSNI on 101 and quote reference 1036 09/12/26, or use the police witness appeal portal linked below. Witnesses should provide information directly to police rather than posting footage or speculation publicly."
      ],
      [
        "What remains under investigation",
        "The appeal does not establish who was responsible for the collision. Police have not announced an outcome to the investigation in this release. This is a further appeal regarding the December 9 incident, not a second collision."
      ]
    ],
    "sources": [
      [
        "PSNI: renewed public appeal, 30 December",
        "https://www.psni.police.uk/latest-news/renewed-appeal-information-fatal-portadown-collision"
      ],
      [
        "PSNI: original appeal, 10 December",
        "https://www.psni.police.uk/latest-news/appeal-information-following-fatal-portadown-collision"
      ],
      [
        "PSNI: witness appeal portal",
        "https://reporting.psni.police.uk/appeals"
      ]
    ],
    "note": "Original UK Live Brief report from the public PSNI media release received directly on 30 December and cross-checked with the police website. No finding of fault is reported."
  },
  {
    "slug": "north-east-national-forest-7-5-million-december-2026",
    "title": "North East chosen for new national forest with up to £7.5 million in funding",
    "abstract": "Newcastle City Council will lead plans for a new forest landscape potentially covering up to 600 square miles, with an official launch planned for May 2027.",
    "category": "UK News",
    "region": "North East England",
    "stamp": "2026-12-30T21:14:15Z",
    "url": "https://www.gov.uk/government/news/government-confirms-75m-for-new-national-forest-in-north-east",
    "photo": "Path_in_Jesmond_Dene_-_geograph.org.uk_-_4483699.jpg",
    "caption": "An existing woodland path in Jesmond Dene, Newcastle upon Tyne, photographed in May 2015. This is an archive illustration, not a photograph or boundary of the proposed forest.",
    "sections": [
      [
        "Funding and scale",
        "Defra announced on 30 December that the North East will host England’s third new national forest programme, backed by a government commitment of up to £7.5 million. Its proposed landscape spans as much as 600 square miles, including communities around Durham, Newcastle, Gateshead and Sunderland. The figure is a projected geographical area, not 600 square miles of newly planted woodland."
      ],
      [
        "Who will deliver the project",
        "Newcastle City Council was selected to lead the work alongside regional forest partnerships, local councils, the North East Mayoral Strategic Authority and national bodies. Government and local partners intend to develop the scheme together, expanding and linking existing woodlands as well as creating new planting."
      ],
      [
        "Why the North East",
        "Defra says seven in ten of the 1.8 million residents in the area live in neighbourhoods with tree canopy cover below the average. The stated aims include improving access to nature, strengthening habitats and improving environmental resilience. The benefits will depend on delivery and long-term management."
      ],
      [
        "When work is expected",
        "The official launch is scheduled for May 2027, with the first tree planned for planting in November 2027. Work on detailed design and delivery precedes that milestone. This is a funding announcement and a plan, not the opening of a completed forest or confirmation of access to individual parcels of land."
      ]
    ],
    "sources": [
      [
        "Defra: national forest announcement, 30 December",
        "https://www.gov.uk/government/news/government-confirms-75m-for-new-national-forest-in-north-east"
      ],
      [
        "Newcastle City Council: regional delivery announcement",
        "https://new.newcastle.gov.uk/news/2026/north-east-receives-ps75-million-third-national-forest"
      ]
    ],
    "note": "Original UK Live Brief report based on the 30 December government and council announcements. Proposed scale, funding ceiling and planned milestones are attributed to those sources."
  },
  {
    "slug": "london-new-years-eve-fireworks-sold-out-ticket-warning-2026",
    "title": "London New Year’s Eve fireworks sold out: police warn against fraudulent tickets",
    "abstract": "The official London fireworks were sold out before midnight. This report records the ticket, travel and park restrictions announced for the event.",
    "category": "UK News",
    "region": "London",
    "stamp": "2026-12-30T21:14:14Z",
    "url": "https://news.met.police.uk/news/policing-across-london-on-new-years-eve-516565",
    "photo": "London_Eye_-_New_Year_2020_Fireworks.jpg",
    "caption": "London Eye fireworks from the 2019–2020 celebrations. Archive photo, not the 2026–2027 display.",
    "sections": [
      [
        "Event has now taken place",
        "London welcomed 2027 with its planned midnight display, as reported by Sky News. The advice and times below reflect arrangements announced for the 31 December event and are retained as a record; check TfL for current services."
      ],
      [
        "What has sold out",
        "The Metropolitan Police confirmed on 30 December that the main London New Year’s Eve fireworks event organised by the Greater London Authority is sold out. City Hall says entry to the ticketed viewing areas requires a valid ticket. A limited number may become available through the official resale platform; this is not a guarantee of availability."
      ],
      [
        "Avoid unofficial ticket offers",
        "The Met says fraudulent tickets have been sold through unofficial sites in previous years. Anyone seeking resale tickets should follow the event organiser’s official links and check the conditions before paying. Those without tickets can choose another celebration."
      ],
      [
        "Plan before travelling",
        "City Hall lists the event as taking place from 8pm on 31 December to 12.30am on 1 January. Police expect central London to be busy and encourage visitors to arrange their return journeys beforehand. Check current TfL information, last trains and any station or route changes before leaving."
      ],
      [
        "Overnight trains and airport journeys",
        "National Rail says extra South Western Railway services will leave Waterloo between 1am and 4.45am on New Year's Day, with queues at the station. Southeastern plans extra trains from Charing Cross, Cannon Street and Victoria until around 2.30am; Waterloo East will be closed. Selected London Overground routes will operate all night. The Elizabeth line's overnight trains cover only part of the network: no overnight Elizabeth line trains serve Heathrow, Reading beyond West Drayton or Shenfield beyond Stratford. Normal TfL fares apply; check the journey planner before setting out."
      ],
      [
        "Ambulance planning for the celebrations",
        "London Ambulance Service says it is deploying almost 120 extra staff for the Thames-side celebrations. It advises visitors to celebrate responsibly and plan ahead for a busy night. The service's announcement is a staffing plan, not an incident report."
      ],
      [
        "Royal Parks closures tonight",
        "The Royal Parks confirms that Primrose Hill remains closed until 6am on 1 January. Greenwich Park's gates were scheduled to close around 6pm on New Year's Eve, and access to St James’s Park is restricted. No Royal Park is an official viewing area for the Mayor's fireworks. Visitors should avoid closed sites, check current transport information and choose organised events rather than travel into central London without a ticket."
      ],
      [
        "Celebrate safely",
        "Follow the event organiser’s directions, allow additional time in crowded areas and let others know your travel plans. Contact emergency services on 999 if there is an immediate danger. This report does not imply that non-ticketed celebrations elsewhere in London are closed."
      ]
    ],
    "sources": [
      [
        "Metropolitan Police: New Year’s Eve announcement, 30 December",
        "https://news.met.police.uk/news/policing-across-london-on-new-years-eve-516565"
      ],
      [
        "City Hall: official event and ticket information",
        "https://www.london.gov.uk/events/londons-new-years-eve-2026?source=vanityurl"
      ],
      [
        "TfL: check current travel status",
        "https://tfl.gov.uk/status-updates/"
      ],
      [
        "National Rail: overnight trains from London, 31 December–1 January",
        "https://www.nationalrail.co.uk/travel-information/new-years-eve-overnight-trains-from-london/"
      ],
      [
        "London Ambulance Service: New Year's Eve preparations",
        "https://www.londonambulance.nhs.uk/2026/12/29/london-ambulance-service-braces-for-one-of-the-busiest-nights-of-the-year-on-new-years-eve/"
      ],
      [
        "The Royal Parks: New Year's Eve closures and access restrictions",
        "https://www.royalparks.org.uk/get-in-touch/media-centre/news-press-releases/royal-parks-closing-times-over-new-years-eve-2026"
      ],
      [
        "Sky News: UK welcomed 2027",
        "https://news.sky.com/story/new-years-eve-latest-first-country-to-enter-2027-at-10am-as-thousands-queue-for-record-breaking-fireworks-13610194?postid=13133646"
      ]
    ],
    "note": "Original UK Live Brief report based on the Metropolitan Police release and the event organiser’s official ticket page. Resale availability and travel services can change. Updated 31 December with National Rail's overnight timetable and London Ambulance Service's preparations. Updated again on 31 December at 22:35 GMT with the Royal Parks closure information. Keep checking live travel status. January 1 update: the event has taken place; the preceding operational advice is historical.",
    "updated": "2027-01-01T06:09:00Z"
  },
  {
    "slug": "keighley-county-lines-drug-offences-50-sentenced-december-2026",
    "title": "50 people sentenced after three-year Keighley drug investigation, police say",
    "abstract": "West Yorkshire Police says courts handed down a combined 173 years of sentences after an investigation into organised drug supply across Keighley and Skipton.",
    "category": "UK News",
    "region": "West Yorkshire",
    "stamp": "2026-12-30T21:14:13Z",
    "url": "https://www.westyorkshire.police.uk/news-appeals/three-year-drug-operation-keighley-sees-50-people-sentenced",
    "photo": "Keighley_Town_Centre_-_geograph.org.uk_-_2913803.jpg",
    "caption": "Keighley town centre photographed in April 2012. Archive location photograph, not evidence of offending or an image of defendants.",
    "sections": [
      [
        "Police report sentencing outcomes",
        "West Yorkshire Police published an update on 30 December on an investigation into organised drug supply that began in 2023. The force reports that 50 people have been sentenced over the last two years, with combined sentences totalling 173 years, of which it says more than 150 years were prison terms. These are aggregate figures, not the sentence of any individual."
      ],
      [
        "Scale of the investigation",
        "Police say they disrupted 33 county lines networks between Keighley and Skipton. Officers also seized £102,000 in cash as part of the investigation. The force reports that some proceeds-of-crime proceedings are still being pursued. That figure is a reported seizure, not necessarily a final confiscation order."
      ],
      [
        "What residents can do",
        "West Yorkshire Police says its neighbourhood and organised-crime teams continue investigations into suspected drug supply. Residents can report relevant concerns through its official reporting website. UK Live Brief has not named individuals who were arrested but whose cases have not been confirmed as concluded."
      ],
      [
        "Understanding the figures",
        "The force has described outcomes across a three-year operation. The 173 years are summed court sentences, not the period over which the operation took place or an estimate of the length of time each individual will spend in custody."
      ]
    ],
    "sources": [
      [
        "West Yorkshire Police: investigation and sentencing update, 30 December",
        "https://www.westyorkshire.police.uk/news-appeals/three-year-drug-operation-keighley-sees-50-people-sentenced"
      ],
      [
        "West Yorkshire Police: reporting page",
        "https://www.westyorkshire.police.uk/report-it"
      ]
    ],
    "note": "Original report from the official police announcement. Sentencing figures and investigation outcomes are attributed to West Yorkshire Police. No inference of guilt is made regarding anyone without a confirmed conviction."
  },
  {
    "slug": "england-bus-fares-disabled-pass-2027-transport-plan",
    "title": "£2 bus fares begin today in England: check which routes are included",
    "abstract": "The £2 single-fare cap applies to eligible participating routes outside London until 31 December 2027. The government has now published a route-by-route list.",
    "category": "UK News",
    "region": "England",
    "stamp": "2026-12-30T15:26:32Z",
    "url": "https://www.gov.uk/government/publications/department-for-transport-equality-objectives-2026-to-2030",
    "photo": "Redhill_bus_station_-_geograph.org.uk_-_1799270.jpg",
    "caption": "Archive photograph of buses at Redhill bus station in Surrey, April 2010. It is not a photograph of the 2027 scheme or proof of a particular operator’s participation.",
    "sections": [
      [
        "The £2 cap starts today",
        "The Department for Transport’s new route guide confirms that the £2 bus fare cap runs from 1 January through 31 December 2027. Eligible single journeys on participating services in England outside London are capped at £2. The department has also set out plans for eligible disabled bus pass holders to use their concession at any time of day from 1 April."
      ],
      [
        "Why access matters",
        "The report cites the 2024 National Travel Survey: disabled adults in England averaged 712 trips a year compared with 999 for non-disabled adults. The department says its 2025 rail research also found that disabled users more commonly experienced travel difficulties. It intends to publish an Accessible Travel Charter and work with operators and passenger groups to improve consistency and assistance."
      ],
      [
        "How to find an eligible route",
        "The new GOV.UK guide, published today, lists operators, included routes and routes that are excluded, organised by region. Some route information is still awaited. Check the official table and your operator’s website before travel. The scheme is not a blanket £2 fare for every bus and does not include London. The April all-day disabled bus-pass measure is distinct and does not automatically cover all older-person passes."
      ],
      [
        "What the plan does not promise",
        "The department says the fare and concession measures address cost and time restrictions, not every problem with service frequency, reliability or physical accessibility. The charter is a planned measure and is not a substitute for existing duties."
      ]
    ],
    "sources": [
      [
        "Department for Transport: official £2 fare cap operator and route list, published 1 January",
        "https://www.gov.uk/guidance/2-national-bus-fare-cap"
      ],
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
    "note": "Originally published on 30 December on the DfT equality objectives; updated on 1 January with the official operator and route list, received via the newsroom's government email.",
    "updated": "2027-01-01T06:09:00Z"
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
    "title": "Channel crossings: eight consecutive days with no recorded small-boat arrivals",
    "abstract": "Home Office provisional figures released on 2 January show zero detected arrivals, arriving boats or uncontrolled landings from 25 December to New Year's Day. This does not establish that no crossings were attempted.",
    "category": "UK News",
    "region": "United Kingdom",
    "stamp": "2026-12-27T00:00:00Z",
    "updated": "2027-01-02T09:03:12Z",
    "url": "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats",
    "photo": "Home_Office,_2_Marsham_Street.jpg",
    "caption": "Archive photograph of the Home Office building in London. It does not depict Channel crossing activity or French police operations.",
    "sections": [
      [
        "31 December update: six-year low",
        "New Home Office figures covering 1 January to 30 December 2026 show a 38% reduction in people arriving in the UK by small boat compared with the same stretch of 2025, equivalent to more than 15,000 fewer arrivals. The department describes this as the lowest level in six years. The figures were released before the end of the calendar year and are provisional."
      ],
      [
        "Weather and enforcement",
        "The department says average arrivals on days deemed favourable for crossings were 36% lower than in 2025, using data from January through November. It attributes the fall partly to joint enforcement against people-smuggling networks and has confirmed plans for a Normandy-based French maritime unit. The government's attribution is its assessment; the figures alone cannot isolate the impact of each policy."
      ],
      [
        "30 December update: new French unit",
        "A dedicated police unit is being established in Normandy with the aim of disrupting human-smuggling activity on the French coast, according to reports by the Press Association and The Guardian citing the Home Office. The new deployment forms part of wider cooperation between Britain and France. Details such as exact personnel numbers have not been confirmed in the reports, and the announcement does not itself establish the unit’s effectiveness."
      ],
      [
        "2 January update: eight days without recorded arrivals",
        "The Home Office and Border Security Command's 2 January daily release now includes New Year's Day. It records zero detected small-boat arrivals, arriving boats and uncontrolled landings for each of the eight days from 25 December 2026 through 1 January 2027. The operational figures remain provisional; they do not demonstrate an absence of attempted crossings or other forms of irregular migration. The next weekly summary is due on 4 January following the bank holiday."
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
        "Home Office: year-end announcement, 31 December",
        "https://www.gov.uk/government/news/2026-wraps-with-the-lowest-small-boat-arrivals-in-6-years"
      ],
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
        "Home Office: daily figures updated 2 January 2027",
        "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/migrants-detected-crossing-the-english-channel-in-small-boats-last-7-days"
      ],
      [
        "Home Office: weekly summary and revised holiday publication schedule",
        "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/weekly-summary-of-small-boat-arrivals-and-preventions"
      ]
    ],
    "note": "Original article address retained. Updated on 2 January using the official Home Office daily release and weekly publication schedule. Year-end announcement relates to figures up to 30 December; operational daily figures are provisional."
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
    "title": "UK house prices fall to £270,693 as flats hit hardest",
    "abstract": "Nationwide reports a 0.1% annual decline in December. Flats lost 1.2% over the year, while terraced homes gained 0.7%.",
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
        "Flats lag behind terraced homes",
        "Flats recorded the weakest annual performance of the property types tracked by Nationwide, losing 1.2% in value, while terraced houses gained 0.7%. A representative flat now costs about 83% as much as a representative terraced home, the lowest relative level in the lender’s data going back to the early 1990s. The two types cost broadly the same in late 2015. Nationwide suggests that regional trends, changing buyer preferences and concerns about service charges and upkeep may help explain the gap."
      ],
      [
        "Regional differences",
        "Nationwide’s fourth-quarter figures compared with the same quarter a year earlier show annual growth of 5.4% in its North region, while East Midlands prices declined by 2.3%. These regional figures cover the quarter, rather than December alone."
      ],
      [
        "Mortgage activity weakens",
        "The lender links the slowdown to higher energy costs and renewed inflation concerns, which have put upward pressure on the interest rates underlying fixed-rate mortgages. Monthly mortgage approvals fell from approximately 65,000 in April to 54,500 in October, putting October activity about 16% below the equivalent month in 2025."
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
    "note": "Original source-linked reporting from Nationwide's 30 December release. The lender's measures and forecasts are attributed; this article is not personalised financial guidance.",
    "updated": "2026-12-31T10:43:13Z"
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
MARTIN_PHOTO_B64 = '/9j/4AAQSkZJRgABAgD////+AAD//gAQTGF2YzYxLjE5LjEwMQD/2wBDAAgSEhUSFRgYGBgYGB0bHR4eHh0dHR0eHh4gICAmJiYgICAeHiAgJCQmJikqKScnJicqKi0tLTY2MzM/P0FNTV3/xACPAAACAwEBAQAAAAAAAAAAAAADAgUBBAAGBwEAAwEBAQAAAAAAAAAAAAAAAAECAwQFEAACAQIEBAQGAgIBAwQDAQEAARHwAgNBITFxYVESBIGhkdHB4bHxEzIiBRQjQmJSU0MzcoKiFWOTEQEBAQEAAwABBAIDAQEAAAAAARECIRIxQVGBA2HwIuETcdGx/8AAEQgCXAHCAwEiAAIRAAMRAP/aAAwDAQACEQMRAD8A+f5BK9zOlX0Cz5mz0TszS+tfULIk19wSR88vI7Isp7FGzzIe3+S3rmC4D2v+yEaeeXArl9Tshs1NexKivOq0FlV6bDvM7YDCKaaeo79PbgLnsMFF3yQ8TXzLiuPPYkBwNUjOvIGMxNy9667lHV78BEXPr6+nAdbne1abFrQDUdvWg21aF7ySCxWx2taDRmV7jJ3ThkdWn1G3gqOP3KJefMp15+mg0DPjXARgvgXXtyHqkVEZbeRJLflXoDgdpdPkXGnT05gZGd6HRy+W48QIw0ylwriFVfkSFVQVAPZ5VzA4y0NFoDFrMpKNRZZQyN7fjceqQlfEcRButfYw4j6Kmbq+Bju3Ayq1vTqJcnY+38BVd237jXvuuElttxcRWQk465E34K/FV02YfcDwlZ+i9N6x8j13+LhYd2myM6i2R4zFx8RYn8e18j2nhvE+Ki21Yc6b8o4kLgYK8T4m55Jn0/Bw+xpaQitv4Y30/LzmNj+K7Lv+P8HlP9rFWD2diiJmKR9O8W/+JxHzPmPjP+PCsszaT1UPUNqefV5GzHabuWu6gj7v7S2G7W30roH/AFK27X4FurEZrX4Ol1+DdFnUqLOpKv3JrA2ZcVt6jFk4HH1DAsgAOWxUTuPq+FSMpjqUAglpfuFt+Ygl8kMltrTGiYHiOX1zJWQVobrJdewAKAUamiq4iRL8hmSqyKCtSLAEG9Bdq6BStq9xGVc6zyLyrPmXE1A62rPYRhvTMvzriO6/PEpW1+QCkq+pw0bnOuoEqK3OSrcetfoNAydE7lx1dcEc1tS5balxT+moBXL8fEpqdq+Y5UOftW4gHXT6nJBI21muu5S41nqIyaqviXr8qkbry+W4ur55ddfwIFr34ldPz9C2+H332Lrr6CNZUV9C6pFIoh7OFcDPi7Gq0BjbDSja6A0PsKUZq6DZUjtOQs1XIQXw9/qY2t/Q118OWxlv/AEAl33fL6hWu1/2+IGe25b/AJN6/wCTFtTWkiSpYkKE99sz0+B4tYeE7dm/PcP/AKtjuiMvugfhsDDeHi9ynt2nixb/AEyvMv5G8D4mzAvfc96nQ9yvHYL/AOtRw+R5XwHg7Ll33W79T1v+hgvL0LnX9OXvjn9aDieLwbtO9Rn5Hzbx+N+3EhOVbonyJP8AyWDh4DSsma16yeLXWfM3Rzz+d1owbXiYitXLl9TV4xfrvS1035QZsK/svV3NFY2I8W+4ws8u+Mnaju1B9TtScaM6cBGBH1+P0Q0n2E3GmCpr6DClaXBWrK15DUeIga0Gp4Dpv1QiT6Wi4DRJS+RyrPgIw+Ouo8VwB17jSCnOvITMtyc3r5ACs6Xw5VqJ7l6xX3GCTValzX3Or6jKvmAcpquh0zXXYtFR+N+BJrk5FSdOdewGJ1RecS/sJv51XqWBO2zH20OiuASGNJJzkd1+SoK32r6gbtuJefX6HedbHN6xXIRFdZnTr1LEzgQPr+fX0K9q4CvI7KkBur4HVUHRpSHypfURlU1UnIbKvuKlXHmKEPbXmAxdq4B7AWNsUlFZVkLXHMd1nsLVeZZur33Or4l8a/BwG6vbkZrtHXkaDLfoCQNPybrL+2+1+mxHrcb+OsNiJ9M8PirFd12zjbPbY8/33K/EtTju8s/UiMDxH6sTuUww9+Ja8VX86kHNmV9M8G+yyy1uNJ9YJzFx1hWtt6LyPGeHuV+P/RzG31If/I4ruv7J4l8c7XF39ed8TjPGxbrnqsiNiehbj+KKbO//AK7VzuQr1519imu3mElFpqdTj659a7ub7Rmi+oOi+oN/ZWh3ZWhg0ZoriPuUEn8DNewn4CzXASOHuMBl7ilaVqMhGd0Ek7RiUn7dlqO+XkCs0Q/JaVoI117i9S9pOAyusti4hnZyVn00y+owoSGGOr2EQW+RelcwnvWv3F33qdwNWQzS4laczktM/sBF0nQaB3AoGrIuvcsuOnEDMqe40uBKZU/ngCRNep2k70+QlfAoDPM15fkHLW1QEL1kArlNIuPIqI2yOJJXErIbPidkuojc9K+YsL6jVxLAF0g7McXh9vYCFtU5CYuw9scOnnsDxttRkiK9hYgf5fIoo1FDF1TGZdDHiacDbpuY79XAJoaUtWxqehwrrcGe9JvSOTPOztdmjVdd3vfUEX4mlar1barP74m3/jr0NmN/jf12/wDldnaslkavDXNdk26r+qZ6HAxFbddO6nuubyyXTQz86x98eFVuP4OLoju2ZXdM3Yj1cuWbfHeKWNfp/G3ps1yPNK9XaP1PQ4zn6w6nv5kwl0TktRbkkdpPAtw2ejP5Z+rmv8NW7YWZfbOw1z2jUfCueG5g4P5btdv8cvME/RdzO/RdzPQ/7Tf/AE17F/7T/wDGvY4vLp/Z5WC6pi18BwNZceZwojDewKR0ikuewwo5bIfgV2sDTdj/AK7hlVbgcL+OwadSTcd9ha68AjrMA6AedMbepKzAibl61r6Fs7ZTXxA3PpXsV5UxWdsILguun3F9hxgzqmLI71jqXrWoAOoHQk5DSANVZFVUCu6NwSxASIOZnfWwjxNOIBs7my2/tSMH7RXigSQlVyFkjv2jrEXKvQAkq9ypM3eETJUJMl11BhE6/AjNIiHE1EbRb5VyExti0DxdhpRWxyK8/mKaKOd5CHABPIw3tZmuuHkY72s9gSEplZqINmJh9lylNdTDa7U008pPU+K8YsWyz+qUeuQi1HYfiLrHapnpqdiYzuuf9oTgwu1btFYWH3veCoyvMr0nh/D4F2uJfp0JV+G8Jc9L6RFYfhcO7R3R5g/ErCwbYsubOj/W/WO9T5/+LxfC4VibV2sG3wuDg32a269evmeatV9+nIl8KzxFlrVvb58iP9W2942YuHh4acWriZMDAWK0+7yM2NgY0d911sdJM+BdDnI08fhlvU+von6beXt9C/020voeY/2HyO/2HyDIz9+nkkVoU+R1vM5HceV1LFeg86DAZSLi7pHMXYZuGRWvQ7oIJfC2+hqe/UyYWxrJMOvwOzjmBFLegs1sVNbDMzFfv8+p0zkKBKdfk6qZzFACJONvmVXURPQRuECmhsH3My3YnMwXXsEJN3xXw1AO8jO9igG3vfMXuYGZXAFMZAkV3NZg+59RZ5IrToAaExpAoJDkA5sHIxTQG0K/maFiEbAuWYB6HvNKrI8wroJCzEfUAmcs0dVMBbdIczXp7K+RWNscisWYHCQx240qvgLO5otwx0MeIEYZlv02U8mbjJf8RoCtt/tDhWtcD1+N4bw1tilxoeXwFa77F16/U+q+Kw8PHtsw7IbSfTIxv0bj5ng2WXN73XLZnrPA+EwsVXTht3Z11MPhnfg4jSwpa06nrvA+Idrutvs7busfMi0tv4Qb8Ha8f9dlt9vsb/8A+dgvE7bu62F8hPGeIu/ba8Na7Ska8DxcXf8APbDvWnA5utvyql6nnEX/AKnh8NRNzc6fYgb7P04il3O3pwJ3x1+Fb/8AHdLb0jIgsDDvuvV2IrnaoqC5byvz3HrLsHB/TP6rnpvz3PF4eFbN7/Xf28D6F4nx+HhYfbbDTUHi1jY9lr/p/Vv7s3lv5YS39Ki+z/7e31O7P/t7fU9Kr7Y/jXsN32/+Jpta68CWUjtcy2Ygs7TpJ1qtnW6OcSdoMCu1dfIHXUGhhgQUadBeIjSmEuZtqkY8J+ZrEZapHFFMCK6jQUfQX1A1lTloU9upQE7bc5aV8hH0MLujT0A2l3RojLc3EmZ3Am3Ea+w0q7pyKkSY5DLigJTGFG0EFPiKK6Q6ECQy48zYreojQzxaRbQTQTMCDGCAhhUSMl1FLWuoGu6BB/UHAiFtv5kzZeee2QW292iJ6q1yxcX+Jkwrpg1Yuwlog5jQLDKU7Is6qkLkM3GDEJAjcTmSzdu46Zn0rw3hYwniW3N3O3RzsfMpeR9L8G8Z4WJZC2WfJjRdB8JjYmF3uJc77npPC3W+K/a7lDUHh7fGX+H78O9J9xo8B4m63E7u1tPdL6HH1NG2fHv1gq1S4011zPOYlq8XjRd/FdORfi/FvFu7HbdYlx1B4kYWBMrueymtxc8VN7v/AMDv8Dhz34Lns080TdmKsXBdnapggP8AHY0N2Ym9zz5krjWrAuV+DrdOtu8ld8W+Z8E/kzxfF/RE2+Atvwr7rpVyn7EDjX+Iw7bbHtUHoPFf5O5pq2ztecnkX4rFuf8AFXTkHMsjX2t/DP3XdS+67qSf+vjPIv8A1sY00/2eTHV3dvoIWboNohSmcMGlFFDIaneg4rOmvqI0thM2zX1MGC9DdoxGUotwDAH0rUV1SK9eRT0AOfGvIV6A3dBH34iAhb70n/Ijb77TPdrrAKW1UjIaU62Hb03+YFDb7gHRIVSC9zRGgzMtcx4k5W8w0EkTtCK2AqRoVoKwVWyjI7a2JW1adDrsPQS8Q8AmtTY7Rf1jZs0CRX1NfbqAdpQBO1CJSx2tK+QgBHUtqvwD2DgQXbJmdrk37GeNRAWx9sQSjvm0hdirWxBJZDRX1MshNxqaK6+o1dQI6Axo0r7EdetSRMF3sCS4dsPzPt/g8JrDfO3Q+IWr+yaekn2zw/i0sBf0e28EVn08FieHuxfEO25S5cHtv8dgLB7099PseOWK8THvuTiJS02PZ+F8Hcl33XavmLEW+GT/ACU3wofkeHtbuxFbc24fXmfQ/wDIWNdv9oWehD4eFgO1KNW/M65J61wddeZrFFmFj9ZSg3YLuu8TNuqjiQPi/DW24sWzaoT3bJ7/ABVrt7lrc50CyejL71ol+D+y/GuvtWZCYXhbcS1tNKGezuwu+/Etlp3L7s8Lbh4mDdfbL/q9TjyPV56uPZW4DhavYf8AS+rI23GuhaPboP8Auv6P2MsVt/p8dCoDuGyOpbpQsroWUMiyMoKz6lrQZr9hyokWCTSuCSCtU5kbgkgxGXc6ChstmAJ7iua0HroZb2Mma6vyR1yUbB7mZbtV5gQaVIrt6hFbrmHW+wAO23TqGdsbB1oLAKZ0tTV2hO00q0BJrOloFVks2frJXDwZ+9Mz10eqNswdd/YlLcGuBOYeEuhKWYTeRjemmPKrDg0vD7kel/TpsV+vZE+xPn+Jg60y1hs9dfhSZ1gZGnsWPG3WGbsPWXeH4kZdhJaGs6R6vO9sdNwb228yVuUGN2OJ1RprPEeoNFbHKxhoGzwEBBoANdCUlexXaPAojLooCJg7gVsDNK8R9K+hiTrY1p1sNTQYr+ZrroY74EkifI+qeExMZ4aSw9Guep8olKOJ9M8H/lcPCtVtyFZrHq4gb3fbjO25KzXU9/g4tkWpYicHzbx/irMbFV1iUD4XjMGxRXuZ3YjNj3GPHir3a74SBWeFwE//AJ3Ky0PM4fjcGy+fqSdvjfCK3WZM71f0oz/MTmN4Wy9992K+UxkavD4P+vbd2Yjue542/wAfgXaa8szRh/5LDs7dP+lj25mF8n/D2uDa5/Zfc5eRE4+Dbi4l137XbJlf+VwGlozzuP8A5HCxZhGXkSpdYUafsWmhf6//APRHiP8AZrU7/ZrUMv8Abbf/ABBDSxRUdixS9q+ZRZQJzOTLZS2ACrXM46qg4Sm/BJHYj8FEhmSZIgY57V9yhkVtowXOZN8Ee1qwJjity3YoNcOB42KJijYZLoae1IRKGCioL2mnt5G+2zbQiqxlVsktZg8q8zVh4WtM9Hh4ek1zOe11Twg7cDkTVmEkyUVqjnXyN6tWkGDS9RH2WSSVq0CpbhUtBxheiNAu3U2do8alsNRLwkxf0roTUHdo8P2QN2DCIPE8OukHuWlmZL8NMMVOnzW/A5GN4DWR9EuwdTC8GoDa3ljwTwksjPdh8j22JgkddgOSp0M14Z2tGZo9XdhwRd9htrC8oV8QDZov0I96Zls/Wmb4oQvUTWdxpxoT4GtPSvmYYNCA26TBivmjQnW5kxYYJZ03vKfLMeeQqt0OhgWHnTQHpol6i9rH7Y5iAu3Qb+rnu1M3aaO2FsBg2vrHIvL+W2kDKx7i9lfUA5XqFE8+B3cnOQTsB9uozdKr8lyq/JcHQAKxhWy9ddwISWOJI/mAIci4jeQirIYVXQYuBcxKbcAkyOwNWSYjDLqshssgbcACsw5vM13dTEUQqY3cswSrIeugJdKY6R0RXzNFuoKabLK+pO4dsxkYcPgTeHUGHTWJPDw1ME1bbuYLCVt2cHNWqktEbFutgS2RozBlRFmWlod1CFMVDHQOWzduXAyHRcRoMFQamC2ZSdBgF2Gs4zsaTpGvDTyMd2CuhOAmjLHROq8ld4eXsQd/hl0PobQD9agn4293yt+BnIjr/AwfYf1WkdfhIPat51Hxq7wrtI66xa7n1XFwlyPJYuCjfnouuZXlXbqNBputhgt6+B0a48IFdqBVyCiXjoRZfoNuSFQh4RRaAsL2iQHKgRhQdASuu5QGWBIC17F67SMBxWh0VoEjkXHKvYCxDQGl7Ag2nM0c7hpQvuKlX1ANSgAkkUcp4jUJb1LQy1WvUrPMRt2BuSTW5GYP8iRyJN1Ui5KFljDLc2ZOpoumTI8xkeqkNa55mUJOg0pCQ9hEq4kbGo1EpM2sncPVr7kFZBPWXbbVuY1UTtiJGzMjrHrVbEtYtzJY2SDiZIchAqHFQw2Zhjhi2RhoOGNGa9dBWhvcrYtBBQhQlEEYUVmTWAFjbHVxJWC1BjuRuZneZFbRA4lumx5XGtPc3nn8W0y12SvmuPb2uCK1g9P4myKg861B2z4zpBtq+Z0aFtFM1jSJBxIFmTpKWoQFFk7zLZ0CBdzjkhvIFFTyOHKzAndtQzu3l6MvtVSd2oQQ8llHHQ5D+pcVWggTMCPHIRBff7ioFnRz3LXt6CbCNtwXruSpF4K13+RK9umfzEQb2E5ygrar4g31r3AMF7MHd5mu8wMpA06lO4UeJ2EHKSTsM6tCoGqZtuSRM2XSeXtJ/CTcV6mVaTl6zDcvqTtmzIDDUMncPY512N62GzKWyCZjcxkxkKpHGkQZbiFmjMY4Q4pmNJwhRbMwohwlGFGEMllbFKbKZDRwJouRSWsZL1oefxEeku2ITEt4GVdnLw/iFrKy6kLjYHZh2Ylt9t3e9V00yPSY6c/c8bektk4nrJ08p6Yta1LGlHd9ucm+M/Yg6Ed9pavtJP2aQkV9ASuWRrVyJHsEVD2D91p3ehK0GPIvt1peobut6OuJfdbzENB7UVEBu60vuXmA1k7Duw1yuZcrmPyXs88d5B4KXkdDlC8joNKSzFhDBRt6gYQFKO1ZaG06CA2CtSW1h5kVhP8AsS7kkg9xS4LA0VfuR+bJDEbRg2ljQtSzXaozKtNaSr6gZOARV+SjXYKtY1YNu3wPbYOHt5EJ4eyYPaWWw0cdrs+GssU8iRtFSH2XQTHqtE6IJmAyQ+klOcVMedAKCSUg5YpZogQYVDIEGOKLBCxSzoGFCsICZBlBBYFghpAgYRgWQ2gNz0IrE0JC5kbiPQzrq5eXxtzxOK/7M9jjuNjwmI/7M6eT6DcsR2sImaG62N9YeqP7XX2CpdQ46ROq9VK3NZ+htttke1ciQtSM9GMPYX2aEpCKdtbhpIrsG/XW5KRypF9oalFfrRf69SVhdCu1OdBw0X2HdhKdvIqORoXh5B1+BfOvIsWC2YgsQXBWzGBNWhDjp4DMy1LaXVFHCDRhfzJYisH+f5JbqSCQ/Y7yZf3KSAIrERGxvoS99MwJb5jLGi3TIPtkwGpcsYaUpr1NFtrnQwWt9SYwbdSK15ew8OnFI9QlEELhW/1RPLyORpRM9B8jM3DMl2MknI0pKdFqX3JdDyd/io0Rg/2W9pr0A/WvcftSzE/aup4f9l9071qN+x8y0ele9WJPQ0K7U8B+95zWhIWeJ2muJpGFlj2qukNoeat8Rat2GXiLetcdzXI5/L0fQ4hV4i3qb7b0yVY1nFJhCElBtSGf2BuvwIFEewUonFxlfEytG1kbiXJSZ43lZ3sRGIzRfikZfiL8meOvl5/xJ4PEzPYeJfP0PHXKWdPMHR7VoaJiGnAJBHI6IadejLTjoIt6f3C275Em22m+xmTs7c05NdjglFaVq/qFquANTyHYM1neZYtdNgIReRgxrrlsbPYy37oR4hf+U6MU9BW5elMvTyPFe5YkxqMnPP6HSxE0K0Yjiq9xvUaVFp9H8ywQKN5hkD9hhG1YP8tyVIvCX9yW+IiI9dfoHsw7ntXmLy6nrPDYKSMrXRzPy8zd4S69kbieFuw9/qfWFapPNeKwu5adPcmVpZr53AyW1fYLdY0xY1N3PldEHovD26Ihnbr0PQ+GTUE1XL2diiCQbMli0NdxxNKjr7tXwIp2u4llhS9n8SStw/69RtfEeVt8M6meZJLw6UaL2J7tSXQ7PaPIafdGrw8ZaDPAXb1rSszc749jJ+5RuPE+1R9/hyJfh7lUE/djW9fmA/YpXOty/MLXlbliW+phV1/OvuezhOa2MTwU/f2zF7NvWVAWYty+nPfU9FgY7kzvw1cfQe3Bi6Q9h6R73Cv7kb0eewW0iaT0HK8/rlpKYkme69I1Y+p24r5GK7HtR5/H8RCer+B5K/xNze71J1vOK9zieKtR5/E8WmtzzN2JfdO5HvBxXO78hNp/HUzd4jn5kdfjrrVbGV+FxY2ZHX4V63TFMbep8TFnqR61EcpjrRG7GyjCtnZHTTM20hiyhiSaFxJOxkbaSdhKK2ILXwBIfcTISBZrMtPKC4AEM71u+ho6RUGdfyYE0adDtOg0FQQp4Rlda2KQ9VB3MRIpnZwcis+gAwMIJ7gpwdV+QSCZgptwv5fDXgSi5ERh/wA9yXrqSlswl3XI94re21RueN8N/NH0Jf2S0Oa/XZPjHh9zu5BsSzuRqsWrNkaElbj5vjeE8vmebuwu2vifXr0szxPjMNasuK2WPHLc9L4a3bOuZAJf2PV+FWiL6rOR6uxRabo1AWpwpNySk5kVVtsGiNCkEyNEWs7RiuaRK9sma7DngGLljz7vlma6xu3OtvYnP9fWQjsbtiBNdjx1lruuh6FJTclzJW7CuUm7AwF3SytJywdKyM3ZGR6zQwXWpkWHz0jrVNdTS8OajiGVmsmy20kWs+HZBrgZII0aY5rQHcQ2Lib6khiP3PPtd7Yq6OYg77XfJnXhtVMeR6G+12p5EfNyQnTrrcG1am2yxIx2d170+uoS5Ozeeok6mFh2xX2I3F8PbcHwr1XzJC63QlD5L4rC7X0IRHsvGLU8hGp0wK2VIuNoF6llGbYItpkDVMdakk1WkrZXzI+xElaSxrRVeQeuoJHCZHhVXUosYA5mWxf2bNGTA4eYG0QVB0M6GSMeBkaa4AxkdzEaRsykWk5EHVsdGddNy+FSdVZAqKqsglc/gIPmhG2YMO7claqCLwtyX1VVIktuA4uX2/B9JscpcD5ZY4afPgfSMG+bbTn6dM+Jay2TdAK0NInP0jr0eU8VY9T3TUo894myVsNpy+aq3+2X3PW+HUJM8/2f3g9LgRCI6dT0lq5mpbmFZG9bmbEW0IhLQyNGVMgkFIeDZzhpHQoHOGTLdYmC7e2IJBoC0TYuVibBK3j5GuEVBk6NVAZIsZ+YM7VDgZLLTjDi6ojcFLuJLE1Iex9txk7JPCXxcNXWnmr8JwlmeoV0oHdZOw2fxH+GwFZuxse1Q63JJSnoiIxLbrp0BM815lXvDue8EysR3IX9HubFgtfUzddx5DxSlvoeRxEke88XbB4C/fzN4hkFguup01uaG5LQIlSBGtEk1W6khYtjKiQt4iY0SDjvMcSHdDo11O8yhBT2etZi2HXTGQS3YZavTl7ne3uXHNlxx9wLXz0tSWMdqDKR86ZXkOSZS17lFrOq1AzIfiCTHQBuwv5UiVlxvXmROD/Ml430pCI2uh7Twd0wjxBO+Eu/sl9TKrlfSUx7XJls1OTakjVY2NwRviNgve2Z8cSJ9fP2v7efDcnMCIXPyIi9JTubsG77GVdr1czBsW5D2vYmLdyGbWg62AoIaOatCGA7jmrAxQmpw9GHKOGGQMFwGSFJqtC2Eku4ztkNZDScIMxNALoIF6XE7cQt9ur+pDq5SOG9CRRFYexJSOMuoOI7eByHKrnA7V0EuRqyBXcycDyPikuZ8yxf5PjXI+p+KzPleN/J8a9So6IjinoUPVI0aFqoNVpmNVgkpC0kLeZgRIJCY0SBoFjiVG4iELgpTXxOAma+Oe5mxcS6y3Q1XOWlz4mTxGtjLh4jP9nEqPgd/s4lR8CF7nyK7nyNkZBkFRmTr6BzRIslg+4ru5ABIKRau5aVA3OG1yrQRq4jZiTsVn1AN2E/7Ewn1IbB/lqSugiEqka8K+Llx+/AxVyCqtSTj6jgXyt8iSS0PDeFxdD2tl2hmGntI7FUsktzDiLkZ1UeJxrYy9jPhuNq9yYxFM7+xB6Lr9zF3R6Oy4nrGeYwmeiw2SmpK1hkZ0H+xo46LIwMMjRjXQOchimZBtixZKJTaBNriCbMrYq2nIl1yRk7pAXOWWkc7unORqRbbHttC9o2Wxl1IrEzJ7tMGItBWNOemXCJfcisGCYQQu66BdgsASnOttQBu4oZvQFcyTec8Tsz5fjbvbetD6X4l7nzPGia+25UdERtfHQ6Yfx0L9K1Oz+HxZst3kbLa+Rk3yrizbYq/JNKpG2uZuRjVUzWo+JDGiVmE0BS55nNroCBDtBapFgGVtu5EfjNu1m5KbjNjL+lI0aR5GH1R0Pqi5fL1Kl8vU0PHbBNy4GWhq5jRCEmK9BnrXUUZuW2RVum2j6pj7Ts+PIpbb8gMeZ3OkEMpEG/DeuxJzlUfUicLekSnECNoHz9wHEJq2Imuy/telSepwfFaanjdHsWroID6pbj2tI33NNHySzGdrUTXD0WR7bCxe5IyrXBr9fuRN9nb9STTjWpRzSisjmdURmHo4PSYb1PPO2NCXw5mtRCp+00KY+JlsNS21LjkogRQDLRowo4wMIUxrhS4KLJmdpG36EuzFepIrr46Ri3zNqSRk7WnsGUnK7L5ae6OQTuWhj7X0Bw18DVl6xJSROJfMoHfe0YeuorWnPLTgvV/An0QWGtfkTyCM+zRAJhxCnNGZ7bGO9/Y2XexG4kSS3ea8Vcktz51iOXX3PZ+Mv3PCvX4mkawGPycxvpzKetfAtSta1N9iMKN1u9ZckSKkltvSrY1QYbcjesyWFNXXcuK+hZ29UxEU7atxttgF96S1GQduYDG/g50B2Y1qUrcjMTFd5eKlRPmcH/AK9Ed/Xoi2mhVTLUHDVO5u5VrUtC711GGZa9hdvl+BtjogQLXuOmVXQsA24X8iW60iIwtyV6gR4qC1kUN6+ogdV8itzlWfApbsRQNfyR7XA28jxTf9keywHpsY9OvlJeesGnTtVVyMuZttWm5ztAbrNUGshOapGqHKkP2qdiS1qw35epsMmGoNmy6FOWmCF9BzVhVliHSNngoJuCpBtlnI6QDCJlR9yW0B0ktILCkbQnF6FkK0EYJiERuJbLI2OsE7ciL7Gsm+BnXXzR7NtyRtIKYU1xNlt60F8KzUwNoBtYU0cuBuCBxmiYvZ5jHe+5LSPEeLcumeaepK+Ium7ch1OxvG8WU9c6ZQT5/P4Aatq+Bts517GM2WaE1CQt2NqroY7a8jfbPOuZDKmSqugzKqeh23OQSXV1X1MuKu5UzbNbmTEl8wN5fFw+3afuQ2snvHarkp103/BE3eGnbn6msrXJXl+5ndzJr/W4lf6/H0L2I9WbQYULkzVgoUbzKdVuMF2qCzoLQjV0Ozr7jwKI2jC/kS+lakRh/wAiYzYEfR19i4+nx0OzObAjJV9hNFVZlbV7HbIRFe6PV+Gc1XmeSuPSeFu9zn6dfL0DquJvsgiWzXZfMGDSphbmxW6kd0NqbTf3GxbrUaY0M1t0o0zoW56N0O8xBp1GyKJWoUGylBSBmQd6AbC1riRWw+WxgVzg7+zgNLG8H1MvbdO5fZcPTz+xhTNFyQKbklMi1rjazLckBdzMV2I1zM61kFahGSY2E/bOhe/L6kNcb8O5z9SVnQhLLHLriSDu0By0LEeh4/xN8TDPQYjaR898ViS39zSQ4gsS6bq8zLLrkdOpVexu2Nqqp7F17i+o2dZiC+ZJYargR61JCxOeHyJRW+1a5/hakhbrXn9jHab11gllXRX2F6DvTWtRa+QJLzkRqdK9gyy/GwueoGC18hO3P8GuCxHqP7VyO7Ubu07tA9eAH1itxRztYlGK0fMafMYdtkKkXOlMtVmIOGVfLQQdEgbC/kSz511IvC/kSzAFzKHRfoCS+QMLmxa9hAK6vuTXhnqiGu2JLwj1MOvjo5eu7dBbdDdYpUfn2Lvsivkc7Zqseq+xsmciKty1JJMpjWqzMkFsRtvsbVsWxrV0LzF3OkbM8jZAlrswhRKgBdbJqBsFSoyHaalci2pM7T0JdH1IppmrQg0mjQr2upcrG8f2lO1Cu1EZ+7qU8YLZUzjoW9LY85jqE4DYmI31z9CJd0yjnr0uOKjEm7or0PV4duhDW2xr6Hoba8iWnfhoSiTDfcbLrlaeexLomty3D9RXisSLT51iPubPQeLxX1cHmHDmK9zaNpAzq9i4LjOae5qpY8aoGEhzvkQB7bSQs1qszBZXyJXDRDOtKVff6G7YAlyrM0x0rITGlOZ0Vw2G1AlpVXMG1rX3NCgb2EbPHwCKB4nmX5oCVpX4O0r8F1Wp1VqBY+ajVsUWdqRJK3Z1fA4ZrlbFZa/TXc6uh1dNxBdV5DqvkJI1UxBow9yWdfki8JaqvUlnPEQcvgVpWoSJj8iP5AkmYtdduQQFtXQDCu6El4NruRCXuWTXhd56/Mx6+Ojh9GsS9Df2pqszDg7G9aHJDqOutayzDW77s3dquMrw2noWQlj03NiehEpwbVdoGs7Eoug3tyMyeqCyWzOnKCmaRpAY0sTMo7QtJh4BSMmAO7TO0GkG9RnGF2g3abJRzjQVdM6Rjskzfq0JvSTNdmZVtO6i4hKqZpmIAszXPUzPdNdfLPMY+JCZsxL9HXqeM8RiS6ZrGcR+I23TMFdeAZ1mCrrwOha661qVnv8APic96ZdUgDk6rkFW+irLQDVI1rfoQQ9qJaxVXMzWokrUQztEt511NUcq/ABVlUBUJk6vgFEquJTAjqvnI1MWchgBo4lleUlyIKnh7fU6eHt9Re7n9zu7/u+5QfNtyzsq8yztZmLLzK8gNUFRXE4Jv9OYCOivQZLWsjuha36/QRtGH/JEu9yJw/5KvQm3Ukgte/AVpMMI21kCSPQwXv7G2fL0MOIpU1zKSwnofDXKTzlUzVh3Oxp1yM7NbS4+s4L89Cay2muZ4fw3iJ3Pa2OUpZw41+jJQzToyoWg63NWFRl2HClGGYPTwjHiYUoWKnTFbem0a+7cwu3texau3klTdkGTRhT0DJjLGqTlAMstOClgztxpEkRiTTBSNcjsjumqBMUzbYOIJ3ai96JMC6Ejz+LdrqSGJiKDyuNi60xmyY2KlmeVuu7ma8W93Mj3pXyNoanpXwFYzrIV6VBZujyrkdA6rLmXvUAFQb7bdZr4gktq9SUsVfUzqNGsVcDWreoO1Rr03+eprVZ8yGQde4Yrd099hrdancRK4DV7HKswtewERKcq4DRuWkprjsVVIAZIpLVll17AatDtDofL0Oh9F6DJ80Q6RyrzGR3MhCmMWMBQNXvyLHEqKRyryLrUZCMTD/kq+pOR8iGw/wCSkmxJVsDbOemXt6AG63HIlTEmUX6eoholH3oFJKO3u8yLa7bviRVxuwsV4b5H0Xw3ildGZ8rUV8DdhYnY5qpMbNavvFrngakeF8J4pXRqextunZmHlNbUEyAoLoWxButkh7sJqWtSezEhGdazp5nugOr9CQvw7XkRzw4WZk6fFb7bpH4kSpT1N0laMadghlnQOnBqiwaBGtAsoRtF4x2ssFQlARwU8ica6xPQj2+JIX3RJA4l6SdcTFujMfE09+bPF34k3R6fQk8fF57VSPNt/wBq/JtIk7ZcuqkFrVSMiw5uvyLw9+Bf5FXuNa9eXxzzG6VuUqzNFq1p5+wENbvWehLWsyWwo+ZKWqs9vj7GLMROK6Bm6dQJxreYHjrFchMzbxt+Tq+GwnSuHoEjp5ZcAM21fAJtXQuqfEbSvX6EkWtaktQ6plxtXPc7eY9/qBEgdR1pCc8qivYfdUyg4usjo4HQuQE+anCbjHayNI+gg+25Qd5mpGQOtVSEs5yRytYdLUQHsw3M9DbcHS0muZlepeMbQtzty86gY0xjobQFoKJrXMZlzB32z0G41I6JOVD9rQVczXfbvGv0MEQyMb6kLMR4cNSe+8H47u0uf0Pnlu4ZN26pkWKlfd8O9XLc2yfLPB+M7dG/dn0jDxbb7UYFY0PcstrUTYkjFQxggYNY3YjI8PcmBBeq52hIuW5X7Iygl+1ZmS7CTyM8sa+0oP7EB/ZuVfhtbETfa0Gr9dS37V1B3Yyg8niX3IjL8W5Jt7dOklfS9cekxPEKN6/J5nGx5nWvI87fjt/XQxO5ufx65muJHvvmumvEywpL1y88tuYLWvcpqLVMo6Zrr8CiQd67ib7/ABO1Kt8wWMl1qkSFq615cjPYiUtr8CTR7Uvx6B+5J6xX1AXOFp+a/BH93tXzDHNqa77afud3rhWpDaV67jhiUt32qNfkF77cq6bkBdGm81mWnavoLA9F+ywf9th5tNVUbhP616jwk+sWzqV+y2svkeeaXUpVPwWgsHl6D9trG/bbG5BwnUBVauVcB4aX/ZbUHfst5ehg7Lep3Zb1ZOG8V7yULoPGh0s1qOodqvucrDasMsAK1mlWwgkcSk9CsT7RSXmXJbf08jO2aYxt1NWw1qCfmZcO7Lrlx3Nb4jSQRls6pGAyoCVyEyryAy17lIueP5F/PyGky36/QHdZXqF2dZBMo6fkybxFZ1mbFDFdtfcBLtzgShNvc9P4Xxl2Ho3oeZmVoC1RFjWPt+D4m3EW8EtM9D4hgeIdl29fg+neF8Sr1E+5zKr0ikKpAJ6BMwZUaNSjjpKZuOaGkG2AZ7kQmNoiYvug8tjYkyYV38agcT+z8+CITGcImmq+R53xLjTOtxxv086xqpsEmO2qqNzqcK/idrXIFNfcIoquglyrctrYueVMty1X2EIaqzNFtrmvMRaskrFEfLRkKFsRIqUDt9uZpr1BjaV291pG3Wdr1JXu2nKvX8mTFXT6jiUfox1DqQLG51zNkDdtb/g7ttB7xSCOummxIW7bRu21ZmeuVSVXxANHbbT68hlalUVoCy6VqJlVbATTCXTy9B1Czj08zGNoBj6dfudp1+4HtO7QDzltpJ2Yf5+oytjXoaJ0r8G2MdwVJKvmPddLr7mJuGDb1134msjG2iud9/USW0LMiyymZprgUPO1bC+0e1dBLLa4rqSqfcproQrrzJLCukYaWK3yrqM68gQgptClnZDBPU6eNaHCPQCPNcOXMdRwyAus+PuNrXIhZ+VLmAuSaCi5V+RmxL+ps/kjPdyFV3aS110QTGB4i/DI/wDl8wOpOLlfXPC+LV6Sle565OY1PgtmLdZEaVofRfCeN7oTMPVFe7R0fgHbertgoYzcAuNAG6kRVxE4ucHm77ZPTXqdtCDuW5zPT5ROJbC4bcjw/iXrTPeYsq1nzrxDls24LqooYCGhHW43ZCrmFEgRDTVchor7GeTVaZVtK02W1XM32WxtXWBLUtTbb28/uZKOlmEO4FwNkYZ9CjnOsdBBEvDhtQM0Jdc1qJ3Vx+BuzX2o0dsAe7auVIZ3AanbXqWra4id1cOYnelu63EB4mBe3nVe4HvTXT6/ApXzXkMNDsa1nz4FKznOQvdzG8+XtqBm7V1O7V1O8y/MZI1sVRXLkLl8jltB0xy1emZ2laehQ3p6DJTiuYtdC/QTSBiG2dZHbcvsdPSuordb/ckYXKs+YycMWvcHmI0+n3Lp9BIWy9q6mLCxIepKOH1BLNodWv20LdeZWtV0KCvLh8hIVZ0xttq6DuKrqBAbb/Djr0O1r48C+Pv9yvePt5gapb6fXIY5V5nNgounL7g7lp8Rdq+A/dKhjNlV0adQzWlMZ20zPbdBDTV7Gyy/thqTNCrkJbdDriQ1fRPCeOcw/U+hYeJbetz4HLmU6zPTeE8a7NGyLGNj7BoDaIfBx1fbKglJn6GVggF6Ip2rUk3BHYuiOWx3815bxNyVvpXyPmuLdqz23isT06nhr+p08l0xxuE2EZUczdhWhMJBmQRXT0/JKXP2rqOtK9harIqqyFVJO27n8/UlbbufzPOEhZdFfAysaJ9OQm/MwK6vwa0/VEELVdC9WwZ0xXuIMl9tVuZVXnsEeIrpgFXubRmeVlp8tYH0rkRt+Ikw9l8lAZqMiLuU3RXUk+e8fIj2pv3rcDW7dtaYWzrXQG10z+ZosQw0TpWRRyTTitDBfiduiliNu9vY6tvoRn7VTL/aqY8B3IyryLr5F17HU4ghaqQjU7g66gHVUiTpTLrrwE0rUZn4/Eqnnrw4DaN5c/wJOpJur4aFOvwdVZg9MupANMa/QmcK6dJ+VcyE2r4kjg718xlUg1MgY/H5NlyZl2GgrVcCqrmW68hIr12BbuNfIvavlsV9PUuvcEkB1VcA33E2qBgKK2KgIlWx0V+RmWa2AXW5/QOwSc7iWBI7XSvP5CXW61+C0xLXa8vqEjNAXUB+616LznnwDD3Er4fxN+Fu9D6RgeJtvS/t9T4++qRIYGJdhtenkZWH9fa5TnMgsa+E9QOBiu5akX4m/wA/qcd+uvl5nGbubPMXaSenhtyq9yCxkbRXSH1rkWM54nGrnDTr5jd0ec89+RbSjYEqnmCWma35Dy1NLTkCXl1rmF0rlyBKtq+RoTh0gL0VLYtEVpKl7buH2JK17a/I87bdXHiSdl9fkxa5qZVfHnAr1lbenl8DNa59TVLfOtZESEtw7rG9q5juq+5IXOXX4MtVkjVmgMWzva4mvCtaJB2roESjZfUoyPYxL+fxJL509iO17/mIltV8TRbVcQVy1pcA1qGQ0xutCHxMKX3ImYE7dMxGg/1Hfq5k32ndpRsI1ewPUbI6nCI4z+IMsXmBka1r5CcZCVUHLYYVHlVblV8eY+nuLG+X15kmGCa6V0Dx9hGokkwJWXxCpw6YNnVUAM1L2YiuNF1RqQG1fAlbLpSkEZgrrpoUq+4XnoAiK8xkd156jV7+oCfl8Rpl1mBiV5iedc5FbKyrIZCxpXzBnTxfqVOnX1A1RW4G5Tyr2NAr966Apmn8cPiBdsch3oPugU5N7bcfggLnh9SnoXDe3wGGpapfgG325UglraCq1OvmJSb8PjxbG2XIJiX9/wBDzcO2qRswr9a/Bz3l0c1PK3OK4kH4m16nobLl86yI3xKtin9jCfXVfjxgMJOrLnh7HQ5AJyYbSvQ6ugCunASTvqsy5rgLAwENOipHJ8K4gGarV9q9AOGXH5hbXrTK3qeAtdTOxtKl7HNT9CQT1rPkQFt1fQ291fQxVW9qXX2F7a+hkV/4+g/easGjovb8He32M7u5v7HK5Zpr0KIbtrbiR0RfvrXyNKu8prMzXtefURme9LhqbLbXp9/t6kdamt6+RttuXUdDa7Pz9/UuOdZmR31WhfeyQ2w6g6HUGPudQd3MoIkearr6lwPB2OIvQUJnVaCDIOug+ValRwOGah966/AUrumupIP+QXr9Ni5K1rkI2e5C1UGhoHXuC5SeRybtLjTcFP2EKl7L06rc0tL2IFaZm79kMEYP8R35bv1BrWqyHesR5eewECxZ0L1K2roUbsgidfgFOi3rgOBCV8C96rMFlX5GEHO1RXnzMuxr3rLiDakFM+5rw7Vd9Blai7VGcgtO2eAvvUrkEt8HdbuqzPofgGngqSRxcO1zoKM+unxzFwu1kbHbXyJ3xqdl8ELbdJpYfPSTwcT8ZewPxCm17/afIzYb10+BI4tv9dMzzr9ezPjwzeua9C1r840HxFD6ALdDdx0R8pAa862DRX5AdGCGxarSqYFb5l2+9ex2Yga4LaBeuYW2RpHO1r6DZfH6ClpEWmfy+oVXROlfczzEDyjGxrKJ3cq47mu1mLbavMLAibZ86kpPy+WZh7oroE75GQycunvWhiulsOktDr+YlC3XOF6eRSeVexmnSsg2yh6cvtoBD9yr4FtvpXAxLMdXVxGbT3Okzu50mJ3VqV3VqMCtKuQrXwNTVdYE1Op57NGtZnGiCo9CjZGulRkBN3AA0CgoK6D6iiBEVrzCJb719R4r7iNm1eh0bh4hl75+gKZ40AtGlooRsjWhrss6hLLJNytayBIKzh9C3rXsEeoNzlXQElhVXUGwleX5H86zGbKOkEyL32Agoz0RcDxM1sX2gYe4avcqvqHjh58yTZtUwyu32kqvlBjbdaAb3fgfFrA0uenU9df4/A3V1dWj5Fbc866BLta6lYwvOpbxOJbjXNo8+0x1K5h9WkPr46OefJMNPu2Jm7W37hMHCXy5mvFw49eZ5lvl7cnh88xv5U8zK6zJzHt1pkNDOmOLt0SBfA1PYC1X0Kc8Z3pW4S1zkxuuQXtiqYlBvVh0P2yWl9hxJ66AkGERaHdC+tbjDbiBZa2DyAYyHg07TyOi5hJ138gk6meNGZquPApTcM9+PkarLYJURW6bV9zPcmq6epK8/oCutUbEpYUoVffcW27OtQsJadQluHz+e4LC7qpHd1UjT2W9PU7st6eoG3RXAv8AASuvEuqXA7HmgjLYJoWlX0KAHb5AHa4JCK+gsaAaM7eP1B9pJwZ3aI2NIJEV0Hiq5lpKa8xmDDkJFQGiapBIA0fH0Og2xvUiPZADYcddzZFcSMhmyy6ttxJU7QDt4km03rw29vsZ2ucVzAI+K3CwP2wNAGSB4kIloPkBAR9vsD7ft9TXFcORUTXQDZlbXEMlO9SPFcQte/wEGd26VwMbtjKkSr39fkAuW9bErYNtjXbqY7gtt0blnjVCey+nyJPB8O74caGDBXfdB9UwMJKxP2yOTuu/nx5qHtwYWxnxMPX4/Q9o7FBguw5uk4nROtfKfE4UaHlYPqnjMOUfO7rXXM6+fjDtggpeRqivTcFBs5gY9B4g12pVyK7ZrzGQMVxHgJDrmduIBO0pLfSfU0VWR0FoCjqXASOZcEGC0iu00QcMBQFSGQZIQC7NTWormNGk1XoNXwENXC3qpEar78i4+3p+R+OW/lvXsQpBXp92oVPnP1Hx1DMFic6OmCklKr8nSqj4mOVU/A6VU/AA9E2vamMkFVyWVuvVe4S6N7Up9l6azB0OBl0WdZHdy+taitPkvP21Q39I1tTjNfHMoHV611R2nVHTY4XZZpmpn357hP8Aievb61mMB+f0MrfSPwbE8Nf+2rveekT8xf2LKyz21kRovuU9Sv5c/qbHcuiekarTThAv7bH/ANCU6Ssp32GoJTLDz5A7MWy3/wBu27/7T6hLcSxN/wBJ6LLh12AiyUoe0Blfhr/onz09QndY97V5evP7iNk0qtQWlczZOC9O2P8AuUT9UZmsK7RJ2/8AdLz6zokAHw8TKvU3QuX4If8AqnKXd0lzD2lRnxNdl1ukfHVeWYJwRrkClGjutWUrnnHT4Gd3WuZt5bxr1hQClov2KfZ/4u15Rd/XhAmmSujpc1txWfkAO+teY3lSB9r3UPqpSlZ6sRTt2zxcPn6AGhnSB78s/dVA/cpcarLLgI2jfUTfpoN+21/9Ni4S9Hlq8mN+y3onWogxXWGK5pPz+5O99ueGnxn5AG8B6PCTb2m675MVb8pb/H4cuT6hbCR5DweFgpTarreSfxPWW9nGOPmcX5dXXwV3TsW7G8jQr7VsoLd/BjxzyvJ+Ism1ny/GStZ9jxYac1J8y8Xbhp62t85L5dF8x5iVyAyjZOAp/rO8dF0b11Bq7Bhrth9f5RkzZhQU64bhrdXG4tv6U/7ftjXS3tmec6R1NM4DucK6NIhRxbTdzT84GgO+OtMzzvwNk4Wifa1nNrd2vOddNsh3/rRd/wAdz27f7O3Tnv8AMtGo+VyCJx6Gvu8N/wChfGk9t8S0t/7K579NOQdXeCW+Di7aPv17uu2qXTqSesE+Q2nDyDfswrX/AFtuS5wn56v0CftwU/8A4U3n/a6I4P38iFsos1Bu7sB/+zd7trb/AKln10jUF/wf2SWJt/S1/wBtf+56JW+RSWVXcwkoOsS3uUWq3d/2jz1Q1ty/8sNdZn7RqhBSuTCTDrI54tt+t1traUZqI0W0Tpsdd+ndW3L/APLTTyAFuYFYi+mgdvwzSt7L1/5Pv/kt9NIX1Itvw8/xxEp1/vOmeS1glZce9GO2+TRdieGbX/Fif/lfNvokdbd4V/8At3J/9t3q3dPOESC91pXdabp8Jlh4kc8RT9ip8J/6eJ//ANPoCv8APjfn9OvMLPl8eIHL0CrXz/B0uARrOtOZmiA6/imIMAVTHTcUxbn8viLlJYGmfkUdPz9NQq1jy9RExvP29gDNy19PUzNfP7ktGfXetSpamvqdmy+vmMlJ6fUJIB6T5+gWMucAYq8wVb1AWNHySfyL7UvX0EGavl5DT218DR2LX/7Nf/rIu4lNa/t8RHbvo+Mmaxkw8/L7ASJjQedMwj19PUExk6OYvqFkt15iMGq8hi7tPX7pHbKshAlcQyRSXoWvh9pED616iy1cmOvh6uGdGnk37NW/ZkVpzXufC3Skeqtlrc+YeFvfq/8A9dj6JguVHl6SYY6da22tWUri3qmYm4JTJ5divQ8F4y3uPa366HnfEL+kkO2R8yvUCokMbPgYFX3Opy9K1YzTRss6c/uDv1849dDRy6zKQju51kdb8fQV7tVoCnJyE16+f3BLc1258QMCS55hmJXoStaO9Rll5DPZVnBSKDI/EWvVBK9AJycGtuVWRkVewb+S9vuSAmYL11Na+X2YO9SyauIdg1ubWlrxM2fuSY2nM739zigD/9k='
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
    martin_photo=site/'assets/news-photos/martin-kelly-psni-appeal.jpg'
    martin_photo.parent.mkdir(parents=True,exist_ok=True)
    martin_photo.write_bytes(base64.b64decode(MARTIN_PHOTO_B64,validate=True))
    if site==SITE:
        try: from .feature_news_20261226 import cache_edition_photos
        except ImportError: from feature_news_20261226 import cache_edition_photos
        cache_edition_photos(rows)
    targets={r['url'].rstrip('/'):r['article_path'] for r in rows}
    targets.update({"https://www.cornwall-insight.com/press-releases/energy-bills-forecast-to-fall-by-just-1-in-april-as-grid-costs-offset-wholesale-drop":"stories/energy-bills-january-2027-100-payment-council-tax-bands.html","https://www.ofgem.gov.uk/your-energy-supply/your-energy-bill/energy-price-cap-unit-rates-and-standing-charges":"stories/energy-bills-january-2027-100-payment-council-tax-bands.html","https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027":"stories/energy-bills-january-2027-100-payment-council-tax-bands.html"})
    targets.update({"https://www.gov.uk/government/news/2026-wraps-with-the-lowest-small-boat-arrivals-in-6-years":"stories/small-boat-activity-in-the-english-channel-bf8eae9816.html","https://www.gov.uk/government/publications/response-to-a-report-on-an-inspection-of-administrative-reviews":"stories/improvements-to-administrative-review-processing-times-8a1c4ffb07.html","https://www.psni.police.uk/latest-news/man-arrested-lurgan-following-dangerous-driving":"stories/lurgan-man-charged-driving-offences-december-2026.html","https://www.cambsfire.gov.uk/news-and-incidents/incidents/2026-12-30-road-traffic-collision-a1101":"stories/cambridgeshire-fire-service-waterbeach-outwell-incidents-december-2026.html"})
    targets["https://www.psni.police.uk/latest-news/police-continue-investigation-north-belfast-assault"]='stories/north-belfast-carlisle-parade-attempted-murder-arrest-december-2026.html'
    targets["https://www.gov.uk/guidance/2-national-bus-fare-cap"]='stories/england-bus-fares-disabled-pass-2027-transport-plan.html'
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
        if ('portadown' in old_title and 'collision' in old_title and ('fatal' in old_title or 'john conn' in old_title) and old_date in ('2026-12-09','2026-12-10','2026-12-30')) or str(old.get('url','')).rstrip('/')=='https://www.psni.police.uk/latest-news/appeal-information-following-fatal-portadown-collision':
            target='stories/portadown-fatal-collision-renewed-witness-appeal-december-2026.html'
        elif old_date=='2026-12-30' and 'national forest' in old_title and 'north east' in old_title:
            target='stories/north-east-national-forest-7-5-million-december-2026.html'
        elif old_date=='2026-12-30' and 'new year' in old_title and ('fireworks' in old_title or 'policing across london' in old_title) and 'london' in old_title:
            target='stories/london-new-years-eve-fireworks-sold-out-ticket-warning-2026.html'
        elif old_date=='2026-12-30' and 'keighley' in old_title and 'sentenced' in old_title:
            target='stories/keighley-county-lines-drug-offences-50-sentenced-december-2026.html'
        if target and path and path!=target:
            redirect(site,path,target)
            redundant.add(path)
    for s,r in zip(STORIES,rows):
        dest=site/r['article_path'];dest.parent.mkdir(parents=True,exist_ok=True)
        h=morning.article(s,r).replace('29 DECEMBER 2026</span>','30 DECEMBER 2026</span>').replace('editorial desk · 29 December 2026','editorial desk · 30 December 2026')
        if s['category'] in ('Entertainment','Business','Immigration','Politics'):
            h=h.replace('› <a href="../categories/uk-news.html">', '› <a href="../categories/'+s['category'].lower()+'.html">', 1).replace('Official sources and verification','Sources and verification')
        if r['article_path']==channel_path:
            h=h.replace('30 DECEMBER 2026</span>','31 DECEMBER 2026</span>')
            h=h.replace('Published 29 December 2026 · Updated 30 December 2026','Originally published 27 December 2026 · Updated 31 December 2026')
        if s['stamp'].startswith('2026-12-31'):
            h=h.replace('30 DECEMBER 2026</span>','31 DECEMBER 2026</span>').replace('editorial desk · 30 December 2026','editorial desk · 31 December 2026')
        if s['slug'] in ('london-new-years-eve-fireworks-sold-out-ticket-warning-2026','uk-house-prices-fall-nationwide-december-2026'):
            h=h.replace('Published 29 December 2026 · Updated 30 December 2026','Published 30 December 2026 · Updated 31 December 2026')
        if s['slug']=='energy-bills-january-2027-100-payment-council-tax-bands':
            h=h.replace('30 DECEMBER 2026</span>','31 DECEMBER 2026</span>').replace('Published 29 December 2026 · Updated 30 December 2026','Published 21 December 2026 · Updated 31 December 2026')
        if r['article_path']==WEATHER_PATH:
            h=h.replace('30 DECEMBER 2026</span>','31 DECEMBER 2026</span>').replace('Published 29 December 2026 · Updated 30 December 2026','Published 29 December 2026 · Updated 31 December 2026')
        if s.get('updated','').startswith('2027-01-02'):
            original={'2027-01-01':'1 January 2027','2026-12-31':'31 December 2026','2026-12-30':'30 December 2026','2026-12-29':'29 December 2026','2026-12-27':'27 December 2026','2026-12-15':'15 December 2026'}.get(s['stamp'][:10],s['stamp'][:10])
            h=re.sub(r'<span>(?:29|30|31) DECEMBER 2026</span>', '<span>2 JANUARY 2027</span>', h)
            h=re.sub(r'UK Live Brief editorial desk · [^<]+', 'UK Live Brief editorial desk · Published '+original+' · Updated 2 January 2027', h, count=1)
        elif s['stamp'].startswith('2027-01-02'):
            h=h.replace('30 DECEMBER 2026</span>','2 JANUARY 2027</span>').replace('editorial desk · 30 December 2026','editorial desk · 2 January 2027')
        elif s.get('updated','').startswith('2027-01-01'):
            original={'2027-01-01':'1 January 2027','2026-12-31':'31 December 2026','2026-12-30':'30 December 2026','2026-12-29':'29 December 2026'}.get(s['stamp'][:10],s['stamp'][:10])
            h=re.sub(r'<span>(?:29|30|31) DECEMBER 2026</span>', '<span>1 JANUARY 2027</span>', h)
            h=re.sub(r'UK Live Brief editorial desk · [^<]+', 'UK Live Brief editorial desk · Published '+original+' · Updated 1 January 2027', h, count=1)
        elif s['stamp'].startswith('2027-01-01'):
            h=h.replace('30 DECEMBER 2026</span>','1 JANUARY 2027</span>').replace('editorial desk · 30 December 2026','editorial desk · 1 January 2027')
        if s['slug']=='martin-kelly-belfast-renewed-missing-person-appeal-december-2026':
            photo_html='<figure class="article-photo"><img src="../assets/news-photos/martin-kelly-psni-appeal.jpg" alt="Martin Kelly in an archive photograph supplied by PSNI" style="max-width:450px;width:100%;height:auto;display:block;margin:auto"><figcaption>Martin Kelly. Photograph supplied by the PSNI for the renewed 31 December appeal; resized.</figcaption></figure>'
            h=h.replace('<div class="article-layout">',photo_html+'<div class="article-layout">',1)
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
    january2=[r for r in rows if r['published_at'].startswith('2027-01-02') or r.get('updated_at','').startswith('2027-01-02')]
    january=[r for r in rows if r not in january2 and ( r['published_at'].startswith('2027-01-01') or r.get('updated_at','').startswith('2027-01-01'))]
    latest=[r for r in rows if r not in january2 and r not in january and ( r['published_at'].startswith('2026-12-31') or r['article_path'] in (WEATHER_PATH,channel_path,'stories/energy-bills-january-2027-100-payment-council-tax-bands.html','stories/london-new-years-eve-fireworks-sold-out-ticket-warning-2026.html'))]
    previous=[r for r in rows if r not in latest and r not in january and r not in january2]
    panels=[
        ('index.html','','<section class="container morning-edition newspaper-desks" id="news-desk-30-dec"','news-desk-1-jan','1 January news desk',january),
        ('categories/uk-news.html','../','<section class="container morning-edition newspaper-desks" id="uk-news-30-dec"','uk-news-1-jan','UK news · 1 January',[r for r in january if r['category']=='UK News']),
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','news-desk-1-jan','1 January news desk',january),
        ('categories/uk-news.html','../','<section class="container category-results"','uk-news-1-jan','UK news · 1 January',[r for r in january if r['category']=='UK News']),
        ('categories/entertainment.html','../','<section class="container category-results"','entertainment-1-jan','Entertainment · 1 January',[r for r in january if r['category']=='Entertainment']),
        ('categories/immigration.html','../','<section class="container category-results"','immigration-1-jan','Immigration · 1 January',[r for r in january if r['category']=='Immigration']),
        ('index.html','','<section class="container morning-edition newspaper-desks" id="news-desk-30-dec"','news-desk-31-dec','31 December news desk',latest),
        ('categories/uk-news.html','../','<section class="container morning-edition newspaper-desks" id="uk-news-30-dec"','uk-news-31-dec','UK news · 31 December',[r for r in latest if r['category']=='UK News']),
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','news-desk-31-dec','31 December news desk',latest),
        ('categories/uk-news.html','../','<section class="container category-results"','uk-news-31-dec','UK news · 31 December',[r for r in latest if r['category']=='UK News']),
        ('categories/immigration.html','../','<section class="container category-results"','immigration-31-dec','Immigration · 31 December',[r for r in latest if r['category']=='Immigration']),
        ('categories/business.html','../','<section class="container category-results"','business-31-dec','Business · 31 December',[r for r in latest if r['category']=='Business']),
        ('categories/entertainment.html','../','<section class="container category-results"','entertainment-31-dec','Entertainment · 31 December',[r for r in latest if r['category']=='Entertainment']),
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','news-desk-30-dec','30 December news desk',previous),
        ('categories/business.html','../','<section class="container category-results"','business-30-dec','Business · 30 December',[r for r in previous if r['category']=='Business']),
        ('categories/entertainment.html','../','<section class="container category-results"','entertainment-30-dec','Entertainment · 30 December',[r for r in previous if r['category']=='Entertainment']),
        ('categories/uk-news.html','../','<section class="container category-results"','uk-news-30-dec','UK news · 30 December',[r for r in previous if r['category']=='UK News'])]
    panels.extend([
        ('categories/politics.html','../','<section class="container category-results"','politics-2-jan','Politics · 2 January',[r for r in january2 if r['category']=='Politics']),
        ('categories/immigration.html','../','<section class="container category-results"','immigration-2-jan','Immigration · 2 January',[r for r in january2 if r['category']=='Immigration']),
        ('categories/traffic.html','../','<section class="container category-results"','traffic-2-jan','Travel · 2 January',[r for r in january2 if r['category']=='Traffic']),
        ('index.html','','<section class="container morning-edition newspaper-desks" id="news-desk-1-jan"','news-desk-2-jan','2 January news desk',january2),
        ('categories/uk-news.html','../','<section class="container morning-edition newspaper-desks" id="uk-news-1-jan"','uk-news-2-jan','UK news · 2 January',[r for r in january2 if r['category']=='UK News']),
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','news-desk-2-jan','2 January news desk',january2),
        ('categories/uk-news.html','../','<section class="container category-results"','uk-news-2-jan','UK news · 2 January',[r for r in january2 if r['category']=='UK News'])
    ])
    for filename,prefix,marker,ident,title,selected in panels:
        p=site/filename
        if not p.exists():continue
        h=p.read_text(encoding='utf-8')
        h=h.replace('Cold-health alert across England from 8pm as New Year weather turns colder', "New Year weather warnings: snow, ice and strong winds could disrupt UK journeys")
        if redundant:
            h=re.sub(r'<article class="category-row[^"]*">.*?</article>',lambda m:'' if any(prefix+path in m.group(0) for path in redundant) else m.group(0),h,flags=re.S)
        if marker in h and 'id="'+ident+'"' not in h:
            panel=morning.panel(selected,prefix,ident,title).replace('object-fit:cover;','object-fit:contain;background:#10161f;')
            h=h.replace(marker,panel+'\n'+marker,1)
        p.write_text(h,encoding='utf-8')
    print('Published updated news desk and consolidated duplicate official listings.')
if __name__=='__main__':publish()

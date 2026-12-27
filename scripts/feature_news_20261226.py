"""Original source-checked reporting published 26 December 2026.
Permanent update to the existing Carrickfergus story; no third-party photos
unless they are in the reviewed photo register. All facts are attributed.
"""
import json
import re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from html import escape
from hashlib import sha256
try:
    from . import build_articles as news
    from .photo_rights import registered_photo
except ImportError:
    import build_articles as news
    from photo_rights import registered_photo

SITE = Path(__file__).resolve().parents[1] / "site"
STAMP = "2026-12-26T06:50:10Z"
DATE = "26 December 2026"
MODIFIED = "2026-12-26"
STORIES = json.loads(r'''[
  {
    "slug": "carrickfergus-fatal-road-collision-december-2026",
    "title": "James McDowell named after fatal Carrickfergus collision",
    "abstract": "Police have named James McDowell, 63, from Ballycarry, who died after a single-vehicle collision outside Carrickfergus.",
    "url": "https://www.psni.police.uk/latest-news/police-confirm-name-man-who-died-carrickfergus-collision",
    "publisher": "Police Service of Northern Ireland",
    "released": "24 December 2026",
    "region": "Northern Ireland",
    "published": "2026-12-23T20:29:00Z",
    "paragraphs": [
      "James McDowell, a 63-year-old man from the Ballycarry area, has been identified by the Police Service of Northern Ireland as the person who died following a road collision outside Carrickfergus two days before Christmas.",
      "Police said they received a report of a single-vehicle collision in the Killyglass Road area at approximately 2.50pm on Tuesday, 22 December. Mr McDowell, who was travelling as a rear-seat passenger, was taken to hospital after emergency services responded. He subsequently died from his injuries.",
      "The PSNI initially announced the death on 23 December without naming the man. On Christmas Eve the force confirmed his identity. The Collision Investigation Unit is continuing its enquiries; the police statements do not establish what caused the collision.",
      "Investigators want to hear from people who witnessed the collision or were travelling in the area and may have recordings that could help establish what happened. Drivers with relevant dashcam footage are being asked to make it available to officers.",
      "Anyone with information can contact police on 101, quoting reference 1002 22/12/26, or submit material through the PSNI's online witness appeal form. Information can also be passed anonymously to Crimestoppers on 0800 555 111."
    ],
    "links": [
      [
        "PSNI witness appeal form",
        "https://reporting.psni.police.uk/appeals"
      ],
      [
        "Initial police statement, 23 December",
        "https://www.psni.police.uk/latest-news/man-aged-60s-sadly-dies-following-carrickfergus-collision"
      ]
    ],
    "photo": "Liberty_Road,_Carrickfergus_-_geograph.org.uk_-_1730059.jpg",
    "caption": "Archive view of Liberty Road, Carrickfergus, taken in 2010. This is a different road, not the collision scene.",
    "subheads": {
      "2": "Police update and continuing enquiry",
      "3": "How witnesses can assist"
    }
  },
  {
    "slug": "met-kidnap-gang-sentencing-december-2026",
    "title": "Five men jailed for more than 30 years in kidnapping case",
    "abstract": "Five men received a combined 31 years in prison after a Metropolitan Police investigation into a kidnapping in 2024.",
    "url": "https://news.met.police.uk/news/kidnap-gang-jailed-for-more-than-30-years-516530",
    "publisher": "Metropolitan Police",
    "released": "23 December 2026",
    "region": "London and East Midlands",
    "paragraphs": [
      "Five men have been jailed for a combined 31 years following a Metropolitan Police investigation into the kidnapping and false imprisonment of a man in 2024. Sentences were handed down at Inner London Crown Court on 22 December 2026.",
      "The Met said the victim was taken near Waterloo on 29 May 2024 and held against his will in Derby for three days. Investigators said the men believed he was connected to a drug-related dispute and a £57,000 ransom was demanded from his family. Police rescued him on 1 June.",
      "The Flying Squad's investigation drew on evidence including CCTV footage, telephone records and forensic work, alongside assistance from other police forces. Four defendants were convicted on 14 December of conspiracy to kidnap and conspiracy to commit false imprisonment. The fifth had previously admitted the offences.",
      "Przemyslaw Wojcik was sentenced to six years and four months. Photis Ioannou, Elindijon Bokciu and Andrezej Mnich were each sentenced to six years. Rilian Pashkaj received six years and eight months.",
      "Detective Chief Inspector Laura Hillier, who spoke on behalf of the Met following the sentencing, acknowledged the severe impact on the victim and his family and the work of the officers involved. The 23 December police statement confirmed the outcome of the prosecution."
    ],
    "photo": "Inner_London_Crown_Court_-_geograph.org.uk_-_3117455.jpg",
    "caption": "Archive photograph of Inner London Crown Court, where the sentences were handed down. Taken in 2012; not a photograph of the hearing.",
    "subheads": {
      "1": "The investigation",
      "3": "Sentences handed down"
    }
  },
  {
    "slug": "croydon-fatal-collision-shakera-donegan-december-2026",
    "title": "Shakera Donegan named in fatal Croydon collision appeal",
    "abstract": "Detectives have renewed an appeal after a 32-year-old woman died following a collision in Croydon on 21 December.",
    "url": "https://news.met.police.uk/news/victim-named-in-croydon-fatal-collision-as-detectives-renew-appeal-516536",
    "publisher": "Metropolitan Police",
    "released": "24 December 2026",
    "region": "London",
    "paragraphs": [
      "Detectives investigating a fatal road collision in Croydon have named the woman who died as 32-year-old Shakera Donegan. The Metropolitan Police renewed its appeal for witnesses and information on Christmas Eve.",
      "Officers were called at approximately 7.08pm on Monday, 21 December, following a report of a collision involving a car and a pedestrian at the junction of Clyde Road and Lower Addiscombe Road. London Ambulance Service attended and Ms Donegan was taken to hospital, where she died later that evening.",
      "According to the Met, the driver of the car did not stop at the scene. Detective Inspector Glen Mera said enquiries were continuing, including examination of CCTV and information supplied by witnesses. The force identified a man whom detectives wish to speak with; an appeal of this kind is not a determination that a person committed an offence.",
      "Ms Donegan was from Croydon. Her family paid tribute to her in the police release and asked anyone who knew anything about the collision to come forward. Specialist officers are providing support to the family.",
      "Police want to hear from witnesses and anyone with relevant footage or information. People who can assist should call 101 and quote CAD 5690/21DEC26. The official Metropolitan Police appeal, linked below, contains the latest details published by the force at the time of its 24 December update."
    ],
    "subheads": {
      "2": "Detectives renew appeal",
      "3": "Family tribute and witness information"
    },
    "photo": "Lower_Addiscombe_Road,_Croydon_-_geograph.org.uk_-_1347219.jpg",
    "caption": "Lower Addiscombe Road, Croydon, photographed in 2009 near the tram crossing. Archive location illustration, not the collision scene."
  },
  {
    "slug": "psni-christmas-home-security-december-2026",
    "title": "PSNI Christmas security warning: more than one in four illegally entered properties were unsecured",
    "abstract": "Police in Northern Ireland are urging households to check locks, conceal valuables and look out for older relatives and neighbours during the festive period.",
    "url": "https://www.psni.police.uk/latest-news/reminder-keep-your-home-protected-christmas",
    "publisher": "Police Service of Northern Ireland",
    "released": "24 December 2026",
    "region": "Northern Ireland",
    "paragraphs": [
      "The Police Service of Northern Ireland has urged households to review their home security over Christmas after highlighting a preventable weakness in properties that have been entered illegally. The force says more than a quarter of those properties had been left unsecured.",
      "In its Christmas Eve warning, the PSNI did not give the number of incidents underlying the statistic or specify the period it covered. The figure therefore should not be read as a measure of how common burglary is across all households in Northern Ireland.",
      "Before going out or going to bed, police recommend checking that windows and external doors are properly locked, including those belonging to garages and other outbuildings. Ladders and equipment that could be used to gain access should be secured. Keep presents, valuables and cash away from sight and avoid leaving keys where they are easily visible or accessible from outside.",
      "Lighting can help a property appear occupied when residents are away. The PSNI suggests using timer switches and marking valuable possessions with identifying details. Its wider security guidance also advises residents to use an alarm where fitted and to maintain a safe means of escape in case of fire.",
      "Superintendent Yvonne McManus, the PSNI's champion for older people, encouraged households to share the advice with relatives and neighbours. People can help by checking that someone who may need support is able to secure their home and by encouraging residents to establish who is at the door before allowing an unfamiliar caller inside.",
      "Report suspicious activity to the police on 101. If there is an immediate threat to life or a crime is in progress, dial 999. The force's home security guidance, linked below, contains additional recommendations."
    ],
    "links": [
      [
        "PSNI home security guidance",
        "https://www.psni.police.uk/safety-and-support/keeping-safe/protecting-your-home"
      ]
    ],
    "subheads": {
      "2": "Practical steps to secure your home",
      "4": "Look out for relatives and neighbours"
    },
    "photo": "Close-up_of_the_key_with_house_keychain.jpg",
    "photo_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/74/Close-up_of_the_key_with_house_keychain.jpg/1280px-Close-up_of_the_key_with_house_keychain.jpg",
    "caption": "An illustrative photograph of a house key and lock. It does not depict a burglary or a specific affected property."
  },
  {
    "slug": "bromley-beckenham-police-car-fatal-collision-december-2026",
    "title": "IOPC investigation begins after fatal Beckenham collision involving police car",
    "abstract": "An 18-year-old pedestrian died following a collision involving a police vehicle on Hayes Lane in Beckenham, the Met said.",
    "url": "https://news.met.police.uk/news/independent-investigation-launched-following-fatal-collision-516537",
    "publisher": "Metropolitan Police",
    "released": "24 December 2026",
    "region": "London",
    "paragraphs": [
      "The Independent Office for Police Conduct (IOPC) has launched an investigation after an 18-year-old pedestrian died in a collision involving a marked Metropolitan Police vehicle on Hayes Lane in Beckenham on 23 December.",
      "The Met said the incident occurred at approximately 6.06pm while two marked police vehicles were responding to an emergency. One of the vehicles was involved in a collision with the pedestrian. Officers gave first aid and London Ambulance Service attended, but the man died at the scene. His next of kin have been informed.",
      "The officer driving the vehicle was taken to hospital. According to the force's Christmas Eve statement, that officer did not sustain serious injuries.",
      "The Metropolitan Police's Directorate of Professional Standards referred the incident to the independent watchdog. Superintendent Barrie Capper said the force would co-operate fully with the investigation.",
      "The inquiry concerns the circumstances of a fatal incident involving police. The Met's statement did not announce the cause of the collision or a finding of fault. This report reflects the information released on 24 December; the independent investigation remains ongoing at the time of that statement."
    ],
    "subheads": {
      "3": "Independent police investigation"
    },
    "photo": "Hayes_Lane,_Beckenham,_Kent_-_geograph.org.uk_-_1234568.jpg",
    "caption": "Archive view of Hayes Lane in Beckenham, photographed in 2009. This is not a photograph of the collision or the police vehicles involved."
  },
  {
    "slug": "greenwich-archie-cruxton-murder-investigation-december-2026",
    "title": "19-year-old charged with murder after teenager’s death in Eltham",
    "abstract": "The Metropolitan Police says a 19-year-old has been charged with murder following the death of 17-year-old Archie Cruxton. He is due before Bromley Magistrates’ Court on Monday.",
    "url": "https://news.met.police.uk/news/teenager-charged-following-eltham-murder-516540",
    "publisher": "Metropolitan Police",
    "released": "27 December 2026",
    "region": "London",
    "paragraphs": [
      "A 19-year-old man has been charged with murder following the death of a teenager in Eltham, south-east London, the Metropolitan Police confirmed on Sunday, 27 December.",
      "The charge follows an investigation into the death of 17-year-old Archie Cruxton. Police had previously announced on Christmas Eve that a man had been arrested in connection with the investigation.",
      "The force said the accused is due to appear in custody at Bromley Magistrates’ Court on Monday, 28 December. The court appearance is the next announced stage in the proceedings; no determination of guilt has been made.",
      "Specialist officers are supporting Archie’s family, police said. As criminal proceedings are active, UK Live Brief is reporting the confirmed procedural developments without speculation about the evidence or the accused."
    ],
    "subheads": {
      "2": "Next stage of court proceedings"
    },
    "photo": "Traffic_on_Romney_Road_in_Greenwich,_London.jpg",
    "caption": "Archive street scene on Romney Road, Greenwich. It is a different location from Eltham Road and does not show the reported incident or anyone connected to it.",
    "links": [
      [
        "Metropolitan Police: earlier arrest announcement, 24 December",
        "https://news.met.police.uk/news/arrest-made-in-greenwich-murder-investigation-516538"
      ]
    ],
    "stamp": "2026-12-27T21:44:25Z",
    "original_published": "2026-12-26T06:50:10Z",
    "update_date": "27 December 2026",
    "date_modified": "2026-12-27"
  },
  {
    "slug": "dunmurry-house-fire-december-2026",
    "title": "Man dies after Christmas Eve house fire in Dunmurry",
    "abstract": "Police have confirmed that a man in his 30s has died in hospital following a fire in the Glasvey Crescent area on Christmas Eve. The cause remains under investigation.",
    "url": "https://www.psni.police.uk/latest-news/man-dies-following-house-fire-dunmurry",
    "publisher": "Police Service of Northern Ireland",
    "released": "27 December 2026",
    "region": "Northern Ireland",
    "paragraphs": [
      "A man in his 30s has died in hospital after a house fire in Dunmurry on Christmas Eve, the Police Service of Northern Ireland confirmed in a public statement issued on Sunday, 27 December.",
      "The fire occurred at a home in the Glasvey Crescent area on Thursday, 24 December. Detective Inspector Michelle Griffin said police received a report shortly after 3.55pm that Northern Ireland Fire & Rescue Service crews were at the scene.",
      "The man was taken to hospital for treatment but has since died. No other person was in the home when the fire occurred. Police have not released his name in the latest statement.",
      "Police and fire service investigators are working together to establish how the fire started. Enquiries remain ongoing and a post-mortem examination is expected to take place in due course. No cause has been established in the police release.",
      "The PSNI expressed its sympathy to those affected by the fire. The force's new statement updates its initial announcement on Christmas Eve, when it reported that one person had been taken to hospital."
    ],
    "subheads": {
      "3": "Investigation into the cause continues"
    },
    "links": [
      [
        "PSNI initial statement, 24 December",
        "https://www.psni.police.uk/latest-news/police-scene-dunmurry-house-fire"
      ],
      [
        "Northern Ireland Fire & Rescue Service: home fire safety",
        "https://www.nifrs.org/home/staying-safe/community-safety/home-fire-safety/"
      ]
    ],
    "photo": "FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_(50615352046).jpg",
    "photo_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/29/FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_%2850615352046%29.jpg/1280px-FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_%2850615352046%29.jpg",
    "caption": "A Northern Ireland Fire & Rescue Service appliance in Belfast in May 2015. Archive photograph of a different call-out, unrelated to the Dunmurry fire.",
    "stamp": "2026-12-27T12:24:27Z",
    "original_published": "2026-12-26T06:50:10Z",
    "update_date": "27 December 2026",
    "date_modified": "2026-12-27",
    "source_description": "Police Service of Northern Ireland · public update issued on 27 December 2026, also received directly by UK Live Brief. Independently written by UK Live Brief.",
    "source_link_label": "PSNI fatality confirmation, 27 December 2026"
  },
  {
    "slug": "clint-eastwood-dies-aged-96-december-2026",
    "title": "Clint Eastwood, Hollywood actor and director, dies aged 96",
    "abstract": "The Oscar-winning filmmaker and actor died on 22 December in California, his family spokesperson confirmed to news agencies.",
    "url": "https://www.reuters.com/business/media-telecom/clint-eastwood-famed-tough-guy-actor-oscar-winning-director-dies-96-2026-12-23/",
    "publisher": "Reuters and Associated Press",
    "released": "23 December 2026",
    "region": "Entertainment",
    "category": "Entertainment",
    "paragraphs": [
      "Clint Eastwood, the Hollywood actor and filmmaker whose career stretched from television Westerns to Oscar-winning films, has died at the age of 96. Reuters and the Associated Press reported that a family spokesperson confirmed he died of natural causes at his ranch in Carmel, California, on 22 December.",
      "Born in San Francisco in 1930, Eastwood became internationally recognised in the 1960s through the Westerns of Italian director Sergio Leone. His role as Harry Callahan in Dirty Harry made him closely associated with the crime films of the following decade.",
      "Eastwood subsequently developed a second career as a director and producer, often working both in front of and behind the camera. Unforgiven and Million Dollar Baby were among his most celebrated projects, each winning Academy Awards for both best picture and directing.",
      "His directing career continued long after the period in which he became a star of Westerns and police dramas. In 2024 he directed Juror No. 2, a courtroom film, while in his nineties.",
      "Eastwood's body of work spans different eras of American filmmaking, from Hollywood's post-war television industry to the international Western and contemporary drama. His career as both an actor and a director made him a distinctive figure in the history of film."
    ],
    "links": [
      [
        "Associated Press obituary",
        "https://apnews.com/article/71c7109f48464406a64c1347ecdfbb63"
      ]
    ],
    "photo": "Clint_Eastwood_at_2010_New_York_Film_Festival.jpg",
    "caption": "Archive portrait of Clint Eastwood at the New York Film Festival, as identified by Wikimedia Commons. An archive portrait, as identified by the original file page.",
    "subheads": {
      "1": "From Westerns to Hollywood stardom",
      "2": "Academy Award-winning filmmaking"
    }
  },
  {
    "slug": "hilltown-fatal-collision-christmas-day-december-2026",
    "title": "Motocross rider dies in Christmas Day collision near Hilltown",
    "abstract": "Police have confirmed that a man died following a single-vehicle collision on the Sandbank Road in County Down. Investigators are appealing for witnesses.",
    "url": "https://reporting.psni.police.uk/appeals",
    "publisher": "Police Service of Northern Ireland",
    "released": "26 December 2026",
    "region": "Northern Ireland",
    "stamp": "2026-12-26T10:44:19Z",
    "source_description": "Police Service of Northern Ireland · official public media statement issued at 10.39am on 26 December 2026 and received directly by UK Live Brief. The link below is the police witness appeal form, not a separate online account of the collision.",
    "source_link_label": "PSNI witness appeal form",
    "paragraphs": [
      "A man died following a road traffic collision in the Sandbank Road area of Hilltown, County Down, on Christmas Day, the Police Service of Northern Ireland confirmed on Boxing Day.",
      "Police received a report of a single-vehicle collision at approximately 2.35pm on Friday, 25 December. Police officers attended with Northern Ireland Ambulance Service personnel. The man, who was riding a motocross bike, died at the scene.",
      "The road was temporarily closed following the collision. In its public media statement issued on the morning of 26 December, the force confirmed that the road had fully reopened. The Collision Investigation Unit continues to investigate the circumstances.",
      "The police statement did not name the man or give his age, and no cause of the collision has been established in the information released. Detectives are seeking evidence from witnesses or anyone with recordings that could assist their enquiries.",
      "Anyone who witnessed the collision, or holds dashcam or other relevant footage, can submit information through the PSNI witness appeal form or telephone police on 101, quoting reference 561 25/12/26."
    ],
    "subheads": {
      "2": "Police confirm road has reopened",
      "4": "Witnesses and footage sought"
    },
    "photo": "View_North_along_Sandbank_Road_towards_Leitrim_Lodge_Wood_-_geograph.org.uk_-_3377018.jpg",
    "caption": "Sandbank Road, County Down, photographed in March 2013 looking towards Leitrim Lodge Wood. Archive location photograph; it does not show the collision or its exact scene."
  },
  {
    "slug": "northern-ireland-boxing-day-wet-roads-december-2026",
    "title": "Boxing Day travel warning as heavy rain leaves standing water on Northern Ireland roads",
    "abstract": "The PSNI advised motorists to slow down and leave more space between vehicles following overnight rain. TrafficWatchNI also reported difficult driving conditions.",
    "url": "https://trafficwatchni.com/twni/traffic-news",
    "publisher": "Police Service of Northern Ireland and TrafficWatchNI",
    "released": "26 December 2026",
    "region": "Northern Ireland",
    "stamp": "2026-12-26T08:40:32Z",
    "source_description": "Police Service of Northern Ireland · public media advisory issued at 8.37am on 26 December 2026 and received directly by UK Live Brief; corroborated by TrafficWatchNI's 8.43am traffic bulletin. TrafficWatchNI is a rolling update and may show newer information.",
    "source_link_label": "TrafficWatchNI — latest traffic reports",
    "paragraphs": [
      "Drivers in Northern Ireland were urged to take particular care on Boxing Day morning after heavy rain overnight left water collecting on roads across the region. The Police Service of Northern Ireland issued advice to travellers on Saturday, 26 December.",
      "The force asked people on the move to reduce their speed and allow a larger gap behind vehicles ahead. Standing water can reduce tyre grip, while rain and spray can make it harder to see other vehicles and obstacles.",
      "TrafficWatchNI, the public travel information service managed by the Department for Infrastructure, also reported the wet-road conditions in its morning bulletin. The advisory did not specify every affected road or indicate how long the difficult conditions would persist.",
      "The Northern Ireland Highway Code advises that wet roads can require at least twice the stopping distance needed in dry conditions. Drivers should leave sufficient space, adjust speed to conditions and use headlights when visibility is seriously reduced. These are general road-safety recommendations, not a forecast of conditions on individual routes.",
      "Motorists planning journeys should consult the current TrafficWatchNI reports before setting off. The morning warning reflects conditions reported at that time; road conditions can change throughout the day."
    ],
    "subheads": {
      "2": "Travelling in wet weather",
      "4": "Check current traffic conditions"
    },
    "links": [
      [
        "Northern Ireland Highway Code: adverse weather conditions",
        "https://www.nidirect.gov.uk/articles/driving-adverse-weather-conditions-226-237"
      ],
      [
        "About TrafficWatchNI",
        "https://trafficwatchni.com/twni/about-twni"
      ]
    ],
    "photo": "Wet_along_Drumbarley_Road_-_geograph.org.uk_-_8419237.jpg",
    "caption": "Wet conditions on Drumbarley Road in Fermanagh and Omagh, photographed on 1 October 2026. Archive illustration, not a photograph taken on Boxing Day."
  },
  {
    "released": "27 December 2026",
    "update_date": "27 December 2026",
    "date_modified": "2026-12-27",
    "stamp": "2026-12-27T21:44:25Z",
    "slug": "mallusk-robbery-arrest-december-2026",
    "title": "Man arrested after reported robbery at Mallusk business",
    "abstract": "A man in his 40s has been arrested following a reported robbery in the Mallusk Road area on Boxing Day. Police are appealing for information.",
    "url": "https://www.psni.police.uk/latest-news/police-make-arrest-following-robbery-mallusk",
    "publisher": "Police Service of Northern Ireland",
    "region": "Northern Ireland",
    "paragraphs": [
      "Police have arrested a man in his 40s following a report of a robbery at a business in the Mallusk Road area of County Antrim. The Police Service of Northern Ireland announced the arrest on Sunday, 27 December.",
      "Officers received the report on the evening of Boxing Day. Police said cash and other items were reported stolen, and that no injuries were reported.",
      "The force said the man had been arrested on suspicion of robbery, aggravated burglary and non-fatal strangulation. He remained in custody when the police update was released. No charge was announced, and an arrest is not a finding of guilt.",
      "Detectives are asking witnesses and anyone with relevant information to contact police on 101, quoting reference 1037 of 26/12/26. Information can also be submitted through the PSNI appeals portal or anonymously through Crimestoppers on 0800 555 111."
    ],
    "subheads": {
      "2": "Police investigation continues",
      "3": "How to provide information"
    },
    "links": [
      [
        "PSNI online appeals portal",
        "https://reporting.psni.police.uk/appeals"
      ]
    ],
    "photo": "PSNI_Skoda_Octavia.jpg",
    "caption": "Archive photograph of a PSNI vehicle, taken in November 2023. It does not depict the Mallusk incident."
  },
  {
    "released": "27 December 2026",
    "update_date": "27 December 2026",
    "date_modified": "2026-12-27",
    "stamp": "2026-12-27T21:44:25Z",
    "slug": "south-belfast-burglary-appeal-december-2026",
    "title": "Police appeal after Christmas burglary in south Belfast",
    "abstract": "Police say cash, jewellery and a laptop were reported stolen from a home in the Old Coach Avenue area between Christmas Day and Boxing Day.",
    "url": "https://www.psni.police.uk/latest-news/appeal-witnesses-following-burglary-south-belfast",
    "publisher": "Police Service of Northern Ireland",
    "region": "Northern Ireland",
    "paragraphs": [
      "Detectives are appealing for information after a burglary was reported at a house in the Old Coach Avenue area of south Belfast over the Christmas period.",
      "The Police Service of Northern Ireland said it received the report shortly after 11am on Saturday, 26 December. Investigators believe the burglary occurred between 9am on Christmas Day and 10am on Boxing Day.",
      "Police said entry had been forced and the property had been ransacked. Cash, jewellery and a laptop were reported stolen. Enquiries remain ongoing.",
      "Anyone who witnessed suspicious activity in the area or has information that could assist the investigation is asked to contact police on 101, quoting reference 402 of 26/12/26. Information can also be submitted anonymously to Crimestoppers on 0800 555 111."
    ],
    "subheads": {
      "2": "Items reported stolen",
      "3": "Police appeal for witnesses"
    },
    "links": [
      [
        "PSNI online appeals portal",
        "https://reporting.psni.police.uk/appeals"
      ]
    ],
    "photo": "Close-up_of_the_key_with_house_keychain.jpg",
    "caption": "Illustrative photograph of a house key. It does not show the property or evidence connected with the investigation."
  },
  {
    "released": "27 December 2026",
    "update_date": "27 December 2026",
    "date_modified": "2026-12-27",
    "stamp": "2026-12-27T21:44:25Z",
    "slug": "small-boat-activity-in-the-english-channel-bf8eae9816",
    "title": "Home Office records no small-boat arrivals in seven days to Boxing Day",
    "abstract": "Provisional Home Office figures record no people arriving in the UK by small boat from 20 to 26 December. The Christmas timetable delays the next weekly summary.",
    "url": "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/migrants-detected-crossing-the-english-channel-in-small-boats-last-7-days",
    "publisher": "Home Office",
    "category": "Immigration",
    "region": "United Kingdom",
    "original_published": "2026-12-27T08:26:18Z",
    "original_date": "27 December 2026",
    "paragraphs": [
      "No people were recorded arriving in the UK after crossing the English Channel in small boats between 20 and 26 December 2026, according to the latest provisional daily figures published by the Home Office on 27 December.",
      "The figures cover detected arrivals and may be revised. They do not establish that no crossing attempts took place, nor do they measure every form of irregular migration.",
      "The most recent published weekly summary recorded 27,079 arrivals in the rolling 365 days ending 13 December 2026, 35% lower than the corresponding period a year earlier. The daily and rolling-year series cover different periods, so they should not be directly compared as if they were equivalent.",
      "The Home Office has announced a revised publication timetable over Christmas and New Year. The next weekly summary is scheduled for 29 December, with a further scheduled release on 4 January 2027. Readers should consult the official statistics for subsequent changes."
    ],
    "subheads": {
      "2": "How the figures compare",
      "3": "Next statistics release"
    },
    "links": [
      [
        "Home Office weekly summary of small-boat arrivals and preventions",
        "https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/weekly-summary-of-small-boat-arrivals-and-preventions"
      ]
    ],
    "photo": "Home_Office,_2_Marsham_Street.jpg",
    "caption": "Archive photograph of the Home Office building at 2 Marsham Street, London. It does not depict Channel crossing activity."
  }
]''')
OLD_CARRICK = "https://www.psni.police.uk/latest-news/man-aged-60s-sadly-dies-following-carrickfergus-collision"
CARRICK_PHOTO = "assets/editorial/james-mcdowell-psni.jpg"
CARRICK_PHOTO_SHA256 = "0d6e013e3572b1dd1e4167d9f8b65ab68de338c729ca96e27f3d76ae714eda73"
# Each official media photograph is confined to its own original report.
MET_PRESS_PHOTOS = {
    "croydon-fatal-collision-shakera-donegan-december-2026": ("assets/editorial/shakera-donegan-met.png", "93e28d31870d2441ab5a4e281ab9b467bdc966d23b2130835bb5f7da851befa8", "Shakera Donegan", 513, 513, "https://news.met.police.uk/images/shakera-donegan-dot-png-3603281"),
    "greenwich-archie-cruxton-murder-investigation-december-2026": ("assets/editorial/archie-cruxton-met.jpeg", "9e33703d459530a56d4c8f13592789eb48091cc2506c358baad5d69cb28a25be", "Archie Cruxton", 1079, 2334, "https://news.met.police.uk/images/archie-cruxton-dot-jpeg-3603284"),
}

def verify_met_press_photos(site):
    for path, digest, _, _, _, _ in MET_PRESS_PHOTOS.values():
        photo = site / path
        if not photo.is_file() or sha256(photo.read_bytes()).hexdigest() != digest:
            raise RuntimeError("Original Met photo missing or altered: "+path)


def verify_carrick_photo(site):
    photo = site / CARRICK_PHOTO
    if not photo.is_file() or sha256(photo.read_bytes()).hexdigest() != CARRICK_PHOTO_SHA256:
        raise RuntimeError("The specific PSNI-supplied McDowell photograph is missing or has changed")

def row_for(s):
    row = dict(title=s["title"], category=s.get("category","UK News"), source="UK Live Brief",
               url=s["url"], article_path="stories/"+s["slug"]+".html",
               published_at=s.get("published",s.get("stamp",STAMP)), date_modified=s.get("date_modified", MODIFIED),
               abstract=s["abstract"], brief=s["abstract"], editorial_ready=True,
               kind="Original source-checked news", region=s["region"])
    if "photo" in s:
        row.update(registered_photo(s["photo"], s.get("photo_url")))
        row["editorial_photo_caption"] = s["caption"]
    return row

def article(s,row):
    e=escape
    canonical=news.BASE+row["article_path"]
    cat=row["category"]
    category_path={"Entertainment":"entertainment","Immigration":"immigration"}.get(cat,"uk-news")
    image=news.photo_html(row) if row.get('image_url') else ''
    if s["slug"] == "carrickfergus-fatal-road-collision-december-2026":
        # PSNI supplied this photograph directly with its public, story-specific
        # 24 Dec media release. Use only in this matching article; no syndication.
        image=('<figure class="article-figure"><img src="../'+CARRICK_PHOTO+'" alt="James McDowell, photograph supplied by PSNI" width="503" height="1283" style="display:block;width:auto;max-width:100%;height:auto;max-height:600px;object-fit:contain;margin-inline:auto" loading="lazy"><figcaption>James McDowell. Photograph supplied by the Police Service of Northern Ireland with its 24 December 2026 media release.</figcaption></figure>')
    elif s["slug"] in MET_PRESS_PHOTOS and not s["slug"].startswith("greenwich-"):
        path, _, name, width, height, source = MET_PRESS_PHOTOS[s["slug"]]
        image=('<figure class="article-figure"><img src="../'+e(path,quote=True)+'" alt="'+e(name+" — photograph supplied by Metropolitan Police",quote=True)+'" width="'+str(width)+'" height="'+str(height)+'" style="display:block;width:auto;max-width:100%;height:auto;max-height:600px;object-fit:contain;margin-inline:auto" loading="lazy"><figcaption>'+e(name)+'. Photograph supplied by Metropolitan Police · <a href="'+e(source,quote=True)+'" rel="noopener noreferrer">Media Use licence and source</a>. Original file, displayed without cropping.</figcaption></figure>')
    elif image:
        image=image.replace("<figcaption>","<figcaption>"+e(s["caption"])+" ",1)
        image=re.sub(r' alt="[^"]*"', ' alt="'+e(s["caption"],quote=True)+'"', image, count=1)
    story_date=s.get("update_date",DATE)
    publication=("Originally published "+s.get("original_date","26 December 2026")+" · Updated "+story_date if s.get("original_published") else ("Originally published 23 December 2026 · Updated "+story_date if s.get("published") else "Published "+story_date))
    body=('<div class="article-shell container"><nav class="story-breadcrumb"><a href="../">Home</a> › '
          '<a href="../categories/'+category_path+'.html">'+e(cat)+'</a> › '+e(s["region"])+'</nav>'
          '<header class="article-header"><div class="article-meta"><span>'+e(s["region"].upper())+
          '</span><span>'+e(story_date.upper())+'</span></div><h1>'+e(row["title"])+'</h1><p class="article-deck">'+e(row["abstract"])+
          '</p><p class="article-byline">UK Live Brief editorial desk · '+publication+'</p></header>'+image+
          '<div class="article-layout"><div class="article-body">'+''.join(('<h2>'+e(s['subheads'][str(i)])+'</h2>' if str(i) in s.get('subheads',{}) else '')+'<p>'+e(p)+'</p>' for i,p in enumerate(s['paragraphs']))+
          '<section class="article-source-citation"><h2>Sources</h2><p>'+e(s.get("source_description",s["publisher"]+" · published "+s["released"]+". Independently written by UK Live Brief."))+'</p><p><a href="'+e(row["url"],quote=True)+
          '" rel="noopener noreferrer">'+e(s.get("source_link_label","Read the source report"))+' ↗</a></p>'+
          ''.join('<p><a href="'+e(url,quote=True)+'" rel="noopener noreferrer">'+e(label)+' ↗</a></p>' for label,url in s.get("links",[]))+
          '</section><p>For corrections, please <a href="../contact.html">contact the newsroom</a>.</p></div></div></div>')
    schema={"@context":"https://schema.org","@type":"NewsArticle","headline":row["title"],"description":row["abstract"],
            "datePublished":s.get("original_published",row["published_at"]),"dateModified":s.get("date_modified",MODIFIED),"mainEntityOfPage":canonical,"isBasedOn":row["url"],
            "author":{"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"}}
    if s.get("source_description") and s["slug"].startswith("hilltown-"):
        # The witness form is not the original emailed statement.
        schema.pop("isBasedOn", None)
    if row.get("image_url"):
        schema["image"]=row["image_url"]
    return news.template(row["title"],row["abstract"],body,canonical=canonical,social_image=row.get("image_url"),article_schema=schema)

def panel(rows,prefix,ident,label):
    return ('<section class="container holiday-edition newspaper-desks" id="'+ident+'" aria-label="'+escape(label)+'">'
            '<div class="newspaper-desks__heading"><div><span class="section-kicker">LATEST REPORTS / REPORTING DESK</span>'
            '<h2>'+escape(label)+'<em>.</em></h2></div></div><div class="newspaper-desks__grid">'+
            ''.join('<article class="newspaper-desks__card"><a href="'+prefix+escape(row["article_path"])+'" aria-label="'+escape(row["title"],quote=True)+'"><img src="'+escape(news.photo_src(row,prefix),quote=True)+'" alt="'+escape(row.get("editorial_photo_caption","Archive photograph"),quote=True)+'" loading="lazy" style="width:100%;aspect-ratio:16/9;object-fit:cover;display:block;margin-bottom:0.55rem"></a><p style="font-size:0.72rem;line-height:1.35">'+escape(row["image_credit"])+' · <a href="'+escape(row["image_license_url"],quote=True)+'">'+escape(row["image_license"])+'</a> · <a href="'+escape(row["image_source"],quote=True)+'">Archive image – not event evidence</a></p><h3><a href="'+prefix+escape(row["article_path"])+
                    '">'+escape(row["title"])+'</a></h3><p>'+escape(row["abstract"])+'</p><p><a href="'+
                    prefix+escape(row["article_path"])+'">READ REPORT ↗</a></p></article>' for row in rows)+
            '</div></section>')

def cache_edition_photos(rows):
    """Use the site's licence-checked local photo cache; retain the verified Commons URL on failure."""
    try:
        from .cache_news_photos import download_photo, OUT
    except ImportError:
        from cache_news_photos import download_photo, OUT
    OUT.mkdir(parents=True, exist_ok=True)
    def cache_one(row):
        try:
            _, local = download_photo(row["image_url"])
            row["image_local"] = local
        except Exception as exc:
            print("Edition photo cache unavailable; retain verified source:", row["article_path"], str(exc)[:140])
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(cache_one, rows))

def publish(site=SITE):
    verify_carrick_photo(site)
    verify_met_press_photos(site)
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    rows=[row_for(s) for s in STORIES]
    if site == SITE:
        cache_edition_photos(rows)
    paths={r["article_path"] for r in rows}
    urls={r["url"].rstrip("/") for r in rows}|{OLD_CARRICK,"https://news.met.police.uk/news/arrest-made-in-greenwich-murder-investigation-516538","https://www.psni.police.uk/latest-news/police-scene-dunmurry-house-fire","https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats"}
    data["items"]=sorted(rows,key=lambda r:r["published_at"],reverse=True)+[r for r in data.get("items",[]) if r.get("article_path") not in paths and
                       str(r.get("url","")).rstrip("/") not in urls]
    for s,row in zip(STORIES,rows):
        dest=site/row["article_path"]
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(article(s,row),encoding="utf-8")
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sitemap=site/"sitemap.xml"
    xml=sitemap.read_text(encoding="utf-8")
    for row in rows:
        url=news.BASE+row["article_path"]
        if url not in xml:
            xml=xml.replace("</urlset>","<url><loc>"+escape(url)+"</loc></url>\n</urlset>",1)
    sitemap.write_text(xml,encoding="utf-8")
    for path,prefix,marker,selected,ident,label in (
        (site/"index.html","","<section class=\"container newspaper-desks\" id=\"news-desks\"",sorted(rows[1:],key=lambda r:r["published_at"],reverse=True),"dec26-news-desk","Latest reports"),
        (site/"categories/uk-news.html","../","<section class=\"container category-results\"",sorted([r for r in rows[1:] if r["category"]=="UK News"],key=lambda r:r["published_at"],reverse=True),"dec26-uk-news-desk","UK news reports"),
        (site/"categories/entertainment.html","../","<section class=\"container category-results\"",[r for r in rows if r["category"]=="Entertainment"],"dec26-entertainment-desk","Entertainment reports"),
    ):
        html=path.read_text(encoding="utf-8")
        # The earlier panel still links to the same stable Carrickfergus article;
        # update its on-page headline/deck, instead of adding a duplicate card.
        html=html.replace("Man dies after collision near Carrickfergus",escape(rows[0]["title"]))
        html=html.replace("Police in Northern Ireland are appealing for witnesses after a passenger in his 60s died following a single-vehicle collision.",escape(rows[0]["abstract"]))
        if 'id="'+ident+'"' not in html:
            if marker not in html:
                raise RuntimeError("Could not find edition marker in "+str(path))
            html=html.replace(marker,panel(selected,prefix,ident,label)+"\n"+marker,1)
        path.write_text(html,encoding="utf-8")
    print("Published original reports and current updates with verified photo attribution.")

if __name__ == "__main__":
    publish()

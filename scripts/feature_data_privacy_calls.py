#!/usr/bin/env python3
"""Source-checked, independently authored public-interest report.

Runs after generated stories and the settlement investigation, so routine news
refreshes do not delete the report or its homepage/category placements.
Editorial review: public ICO records only; no invented interview or allegation.
"""
import datetime as dt
from html import escape
import json
import re
from pathlib import Path

try:
    from . import build_articles as news
except ImportError:
    import build_articles as news

SITE = Path(__file__).resolve().parents[1] / "site"
PATH = "stories/who-gave-them-my-number-uk-nuisance-calls-data-brokers.html"
URL = "https://www.uklivebrief.co.uk/" + PATH
DATE = "2026-12-13"
UPDATED = "2026-12-14"
AUTHOR = "Adarsh Reni John"
TITLE = "Who Is Behind Britain's Mystery Calls? Unverified SIM Cards, Personal Data Trading and Questions for the Government"
DESCRIPTION = ("Two reported caller IDs raise questions about UK prepaid SIM verification, "
               "personal data trading, nuisance calls and Government safeguards.")
SOURCES = {
 "bluon": ("https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/11/solar-firm-made-almost-500-nuisance-calls-every-day-for-a-year/",
           "ICO, 4 November 2026 — Bluon Energy enforcement announcement"),
 "penalty": ("https://ico.org.uk/action-weve-taken/enforcement/2026/11/bluon-energy-ltd-mpn/",
             "ICO monetary penalty decision — Bluon Energy Ltd"),
 "complaints": ("https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/10/complaints-about-automated-nuisance-calls-hit-five-year-high/",
                "ICO, 9 October 2026 — complaints about automated nuisance calls"),
 "july": ("https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/07/two-home-improvement-companies-fined-370-000-for-nuisance-calls-targeting-vulnerable-people/",
          "ICO, 8 July 2026 — penalties against two home-improvement firms"),
 "brokers": ("https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/organisations-using-marketing-services-of-data-brokers/",
             "ICO guidance — organisations using data brokers"),
 "leads": ("https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/direct-marketing-guidance/collect-information-and-generate-leads/",
           "ICO guidance — collecting data and generating leads"),
 "pecr": ("https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/electronic-and-telephone-marketing/",
          "ICO guidance — electronic and telephone marketing"),
 "rights": ("https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-object/",
            "ICO guidance — absolute right to object to direct marketing"),
 "complain": ("https://ico.org.uk/make-a-complaint/nuisance-calls-and-messages/",
              "Report nuisance calls to the ICO"),
 "tps": ("https://www.tpsonline.org.uk/", "Telephone Preference Service"),
 "sim": ("https://www.ofcom.org.uk/siteassets/resources/documents/consultations/category-1-10-weeks/call-for-input-reducing-mobile-messaging-scams/main-documents/cfi-reducing-mobile-messaging-scams.pdf",
         "Ofcom — Reducing mobile messaging scams, section 5.11, page 26"),
 "spoof": ("https://www.ofcom.org.uk/phones-and-broadband/scam-calls-and-messages/types-of-scam-calls-texts-and-messages",
           "Ofcom, 15 July 2026 — caller ID spoofing"),
 "rules2026": ("https://www.ofcom.org.uk/phones-and-broadband/scam-calls-and-messages/new-rules-to-thwart-text-message-scammers-and-protect-consumers-and-businesses",
               "Ofcom, 15 July 2026 — mobile anti-scam rules and calling-line guidance"),
 "parliament2026": ("https://questions-statements.parliament.uk/written-questions/detail/2026-01-14/105890/",
                    "UK Parliament — answer on nuisance calls, 23 January 2026"),
}
PHOTO = {
    # Object-only illustrative photo: no identifiable person or model release needed.
    # Wikimedia Commons file page confirms original creator's CC BY-SA 4.0 grant.
    "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/82/The_phone_lying_on_the_desk.jpg/960px-The_phone_lying_on_the_desk.jpg?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail&_=20230303051935",
    "image_source": "https://commons.wikimedia.org/wiki/File:The_phone_lying_on_the_desk.jpg",
    "image_credit": "Ibrohim Toxirov",
    "image_license": "CC BY-SA 4.0",
    "image_license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
    "image_alt": "Illustrative photograph of a mobile phone resting on a desk, with no identifiable person",
    "image_label": "Illustrative device photograph; resized for web and cropped on front page",
}

def link(key, title=None):
    url, label = SOURCES[key]
    return ('<a href="' + escape(url, quote=True) +
            '" target="_blank" rel="noopener noreferrer">' +
            escape(title or label) + '</a>')

def report_html():
    return (
      '<div class="container ilr-report privacy-report">'
      '<nav class="story-breadcrumb" aria-label="Breadcrumb">'
      '<a href="../">Home</a><span>›</span><a href="../categories/uk-news.html">UK News</a>'
      '<span>›</span>Special investigation</nav>'
      '<header class="article-header">'
      '<div class="article-meta"><span>PUBLIC-INTEREST INVESTIGATION</span>'
      '<span>13 DECEMBER 2026 · UPDATED 14 DECEMBER 2026</span><span>DATA PRIVACY</span></div>'
      '<p class="story-format">UK LIVE BRIEF / SPECIAL INVESTIGATION</p>'
      '<h1>WHO IS BEHIND BRITAIN’S MYSTERY CALLS? Unverified SIM cards, '
      'personal data trading and questions for the Government</h1>'
      '<p class="article-deck"><strong>Two reader-reported caller IDs, no blanket UK identity-registration requirement for prepaid SIMs, and questions over data brokers. Who is accountable?</strong></p>'
      '<div class="article-byline"><strong>Investigated and written by '
      + escape(AUTHOR) + '</strong> · UK Live Brief · Published 13 December 2026</div>'
      '</header>'
      + news.photo_html(PHOTO) +
      '<div class="ilr-report__body">'
      '<p>It begins with an unfamiliar telephone number. A stranger introduces themselves '
      'as a representative of a marketing business, energy company, recruitment agency '
      'or another service. They may already know your name — and sometimes other details '
      'you cannot recall giving them. You ask one question: <strong>“Where did you get '
      'my number?”</strong> The answer may be unclear.</p>'
      '<p>UK Live Brief examined public Information Commissioner’s Office (ICO) '
      'enforcement decisions, complaints data and official direct-marketing guidance. '
      'Those records show that companies can obtain names and telephone numbers through '
      'commercial leads and intermediaries, and that some businesses have broken the '
      'rules governing the resulting calls. They do <strong>not</strong> prove that '
      'every unexpected call is illegal or that every agency uses unlawfully obtained data.</p>'
      '<h2>Two reported caller IDs — what can be verified?</h2>'
      '<p>The writer, Adarsh Reni John, reports receiving calls with two '
      'UK mobile numbers displayed: <strong>07519 ***117</strong> and '
      '<strong>07546 ***850</strong>. Their middle digits are deliberately '
      'masked because the actual callers have not been identified.</p>'
      '<p>The reported caller IDs are not independently verified '
      'call-routing evidence. UK Live Brief has not established '
      'who placed either call, who owns either number or whether '
      'the calls were unlawful. A displayed number can be '
      'spoofed and may belong to an uninvolved subscriber. '
      'No person or company associated with either number is '
      'accused of wrongdoing. Readers should not contact '
      'or target these numbers. See '
      + link("spoof", "Ofcom’s caller-ID warning") + '.</p>'
      '<h2>Why does Britain not require ID checks for all prepaid SIMs?</h2>'
      '<p>There is <strong>no blanket UK requirement for mobile '
      'networks to obtain identity-registration information '
      'when issuing SIM cards</strong>, as Ofcom explains in '
      + link("sim", "section 5.11 of its official report") +
      '. Pay-monthly operators normally gather billing '
      'details and carry out credit checks; prepaid '
      'services typically do not require credit checks. '
      'The policy creates questions about tracing abuse.</p>'
      '<p>Neither reported caller ID has been shown to come '
      'from an unregistered prepaid SIM. Ofcom also warns '
      'of possible privacy, access and black-market '
      'drawbacks to universal registration. Policymakers '
      'should explain the evidence for the present balance '
      'and what alternative anti-scam measures can trace '
      'misuse without unnecessarily collecting personal data.</p>'
      '<h2>Nearly 200,000 calls — and a £105,000 fine</h2>'
      '<p>On <strong>4 November 2026</strong>, the ICO announced a '
      '<strong>£105,000 fine</strong> against <strong>Bluon Energy Ltd</strong>, '
      'a London solar-panel business, for instigating <strong>194,379 unsolicited '
      'live direct-marketing calls</strong> between April 2024 and April 2025 '
      'to telephone numbers registered with the Telephone Preference Service (TPS) '
      'for more than 28 days. The ICO and TPS received 61 complaints about the calls.</p>'
      '<p>The company had purchased leads from third-party suppliers without '
      'sufficiently verifying whether calls were permitted. The case highlights '
      'the importance of checks when contact lists are bought — and that buying a '
      'marketing lead does not free the purchaser from legal responsibilities. '
      'The detailed records are in the ' + link("bluon", "ICO announcement") +
      ' and ' + link("penalty", "formal monetary penalty decision") + '.</p>'
      '<h2>Complaints continued to climb in 2026</h2>'
      '<p>According to the ICO, complaints about <em>automated</em> nuisance calls '
      'rose from <strong>1,374 in July</strong> to <strong>2,178 in August</strong>, '
      'then <strong>3,684 in September</strong>. The ICO later reported '
      '<strong>4,734 complaints in October 2026</strong>. The October total was '
      'nearly 250% above the July figure. These are complaint counts, not a census '
      'of calls or a measure of how many people are affected across the whole country. '
      'See the ' + link("complaints", "ICO’s October warning") +
      ' and ' + link("bluon", "November update") + '.</p>'
      '<p>In July, two home-improvement companies had also been fined a combined '
      '<strong>£370,000</strong> for nuisance calls targeting vulnerable people, '
      'according to a separate ' + link("july", "ICO enforcement announcement") + '.</p>'
      '<h2>How do unknown companies get a telephone number?</h2>'
      '<p>There is no single route. An individual might submit a job application, '
      'request an online quotation, use a price-comparison service, or enter details '
      'into a contact form. Businesses can collect the information for that purpose '
      'and in some circumstances share it further. A separate intermediary may sell '
      'or rent marketing lists, add information to an existing profile, or match '
      'an address to a phone number.</p>'
      '<p>The ICO expressly describes these activities in its '
      + link("brokers", "guidance on the marketing services of data brokers") +
      '. Some sharing is lawful if the requirements are met. Other calls can arise '
      'from fraud, breaches, scraping or misuse. Without examining the original '
      'collection and disclosure records, nobody can honestly identify the source '
      'of an individual’s telephone number.</p>'
      '<h2>Does a stranger automatically need your permission to call?</h2>'
      '<p>Not every unsolicited live marketing call is automatically illegal. '
      'UK data-protection law generally requires fair, transparent processing and '
      'a lawful basis. The Privacy and Electronic Communications Regulations '
      '(PECR) restrict calls to TPS-registered numbers and to people who have '
      'objected to marketing from the caller, subject to applicable conditions '
      'and exceptions. Automated recorded marketing calls are subject to stricter '
      'consent requirements. Some sectors also have their own rules.</p>'
      '<p>The ' + link("pecr", "ICO’s telephone-marketing rules") +
      ' explain these distinctions. Someone whose number was acquired from a '
      'commercial list is entitled to ask how the organisation uses their data; '
      'the business still needs to comply with the law.</p>'
      '<h2>Who is accountable in a chain of data brokers?</h2>'
      '<p>Data brokers are subject to the law, and so are their customers. '
      'The ICO says organisations using brokers should carry out due diligence, '
      'provide appropriate privacy information and establish a lawful basis '
      'for their own use of the information. A claim that a supplier obtained '
      'permission does not automatically settle the legal question. '
      'See ' + link("leads", "the ICO’s lead-generation guidance") + '.</p>'
      '<h2>Who sets the UK rules — and why do unwanted calls continue?</h2>'
      '<p>The Government and Parliament determine the legal framework '
      'for telecommunications; Ofcom regulates mobile providers and '
      'the allocation and use of telephone numbers, while the ICO '
      'enforces marketing privacy rules. The lack of mandatory '
      'prepaid-SIM identity registration is a policy position, not '
      'evidence that any individual retailer has broken the law.</p>'
      '<p>It would be inaccurate to say the Government has done nothing. '
      'A ' + link("parliament2026", "23 January 2026 parliamentary answer") +
      ' describes measures against scam and nuisance calls. On 15 July 2026, '
      + link("rules2026", "Ofcom announced a further package of protections") +
      ', including stronger rules for scam messages, volume limits '
      'on pay-as-you-go messaging, business-sender due diligence '
      'and guidance aimed at international calls that spoof UK '
      'mobile numbers. These actions do not prove every call is '
      'prevented or that enforcement is sufficiently effective.</p>'
      '<p>These challenges do not remove the need for scrutiny. '
      'How many complaints result in investigations? Are lead suppliers '
      'adequately checked? Can a member of the public realistically find '
      'the original source of their contact details? Are penalties and '
      'enforcement resources sufficient? These are reasonable questions '
      'for the regulator, ministers and Parliament.</p>'
      '<h2>Questions ministers, Ofcom and mobile networks must answer</h2>'
      '<ol>'
      '<li>Why is compulsory prepaid-SIM identity registration not '
      'required, and what evidence underpins that decision?</li>'
      '<li>How often are nuisance-call reports traced to the real '
      'originator rather than a spoofed caller ID?</li>'
      '<li>What measurable outcomes have followed the July 2026 '
      'Ofcom anti-scam changes?</li>'
      '<li>How are marketing firms held accountable for the '
      'sources of the telephone numbers they buy?</li>'
      '<li>Can consumers realistically identify who passed '
      'their personal information through a supply chain?</li>'
      '</ol>'
      '<h2>Is there evidence of a secret government agenda?</h2>'
      '<p><strong>This investigation found no verified evidence that the UK '
      'Government secretly directs marketing agencies to obtain or distribute '
      'personal telephone numbers unlawfully.</strong> Public decisions show '
      'real problems with commercial lead handling and regulatory compliance, '
      'but they do not establish a covert government programme. Claims of '
      'intentional government wrongdoing require specific, independently '
      'verifiable evidence, not the fact that unwanted calls continue.</p>'
      '<h2>Your rights: what to ask an unknown caller</h2>'
      '<p>A person can ask a company to explain where it obtained their '
      'personal information, request access to information held about them, '
      'and object to direct marketing. The right to object to using personal '
      'information for direct marketing is <strong>absolute</strong>, subject '
      'to the applicable processing rules. See the '
      + link("rights", "ICO’s right-to-object guidance") + '.</p>'
      '<ol>'
      '<li>Note the date, time, displayed number and company name, if provided.</li>'
      '<li>Ask who originally supplied the contact information and on what basis '
      'the business is using it.</li>'
      '<li>Object clearly to any further use of your data for direct marketing.</li>'
      '<li>Consider a subject access request for relevant personal data and '
      'available source and recipient information.</li>'
      '<li>Report suspected unlawful marketing to the ICO. '
      'Register with the TPS if appropriate.</li>'
      '<li>If the call involves impersonation, urgent payment demands or fraud, '
      'report it to the appropriate fraud or police service. '
      'Never give a surprise caller a password or one-time code.</li>'
      '</ol>'
      '<p>Caller ID can be falsified. Preserve complete screenshots, '
      'call logs, timestamps and the unmasked displayed numbers '
      'for your phone provider and the relevant regulator, not '
      'for public accusations against unknown subscribers. '
      'Where supported, suspected scam calls can also be reported '
      'to your network using <strong>7726</strong>. See '
      + link("rules2026", "Ofcom’s reporting guidance") + '.</p>'
      '<h2>Where to report it</h2>'
      '<p>' + link("complain", "The ICO has an online nuisance-call complaint service") +
      '. The ' + link("tps", "Telephone Preference Service") +
      ' provides a free registration and complaint route for unwanted live marketing calls. '
      'Silent or abandoned calls can be reported to Ofcom, while '
      'fraud should be reported to the appropriate police/fraud service.</p>'
      '<h2>Questions that still demand answers</h2>'
      '<p><strong>Who collected the information? Who sold or shared it? '
      'What checks were made? Why was the person called? And what happens '
      'when those rules are ignored?</strong></p>'
      '<p>The law does not require members of the public to accept marketing '
      'without limit. Enforcement decisions demonstrate both the existence '
      'of unlawful practices and the regulator’s capacity to penalise them. '
      'Yet continuing complaints show why the effectiveness of the overall '
      'system remains a matter of public interest.</p>'
      '<p><strong>A telephone number is not an open invitation for anyone to call.</strong></p>'
      '<h2>Have you experienced something similar?</h2>'
      '<p>Readers can use the ' + link("complain", "ICO reporting service") +
      ' for suspected unlawful marketing and contact our '
      '<a href="../contact.html">UK Live Brief newsroom</a> '
      'with a factual account. Do not submit passwords, bank details '
      'or identity documents. Unverified allegations about named '
      'individuals or agencies will not be published as facts.</p>'
      '<h2>Sources and how this investigation was conducted</h2>'
      '<p>This original report was researched by reviewing publicly available '
      'regulatory enforcement decisions, ICO complaint statistics and '
      'direct-marketing guidance. It does <strong>not</strong> claim '
      'confidential documents, interviews with complainants or a new '
      'regulatory finding. The ICO’s official position has not yet '
      'been obtained through a direct press enquiry.</p>'
      '<ul>' + ''.join('<li>' + link(k) + '</li>' for k in (
         "bluon", "penalty", "complaints", "july", "brokers",
         "leads", "pecr", "rights", "complain", "sim", "spoof",
          "rules2026", "parliament2026"
      )) + '</ul>'
      '<p class="ilr-report__licence">Photo: '
      '<a href="' + escape(PHOTO["image_source"], quote=True) +
      '" target="_blank" rel="noopener noreferrer">' + escape(PHOTO["image_credit"]) + ' / Wikimedia Commons</a>, '
      '<a href="' + escape(PHOTO["image_license_url"], quote=True) +
      '" target="_blank" rel="noopener noreferrer">' + escape(PHOTO["image_license"]) + '</a>. '
      'Photo resized for web and cropped in the homepage preview. '
      'Illustrative image, not a photograph of an investigated caller or agency.</p>'
      '<p class="ilr-report__correction">Investigated and written by '
      '<strong>' + escape(AUTHOR) + '</strong> · UK Live Brief, '
      'published 13 December 2026 · updated 14 December 2026. '
      'For corrections, contact the <a href="../contact.html">newsroom</a>.</p>'
      '</div></div>'
    )

def story():
    schema = {
       "@context": "https://schema.org",
       "@type": "NewsArticle",
       "headline": TITLE,
       "description": DESCRIPTION,
       "datePublished": DATE,
       "dateModified": UPDATED,
       "inLanguage": "en-GB",
       "mainEntityOfPage": URL,
       "author": {"@type": "Person", "name": AUTHOR},
       "publisher": {"@type": "Organization", "name": "UK Live Brief",
                     "url": "https://www.uklivebrief.co.uk/"},
       "isBasedOn": [u for u, _ in SOURCES.values() if u.startswith("https://ico.org.uk/")],
    }
    return news.template(TITLE, DESCRIPTION, report_html(), canonical=URL,
                         social_image=PHOTO["image_url"], article_schema=schema)

def feature_html(prefix):
    href=prefix + PATH
    pic=PHOTO
    return (
       '<section class="container ilr-feature privacy-feature" aria-labelledby="privacy-feature-heading">'
       '<a class="ilr-feature__photo" href="' + href + '">'
       '<img src="' + escape((("../" if prefix else "") + pic["image_local"]) if pic.get("image_local") else pic["image_url"], quote=True) +
       '" alt="' + escape(pic["image_alt"], quote=True) +
       '" loading="lazy" decoding="async"></a>'
       '<div class="ilr-feature__copy">'
       '<span class="ilr-feature__kicker">SPECIAL INVESTIGATION / UK LIVE BRIEF · UPDATED 14 DECEMBER 2026</span>'
       '<h2 id="privacy-feature-heading"><a href="' + href + '">'
       'WHO IS BEHIND BRITAIN’S MYSTERY CALLS? SIM verification and data trading'
       '</a></h2>'
       '<p>Two reported caller IDs raise bigger questions about '
        'prepaid-SIM verification, number spoofing, data brokers '
        'and Government safeguards. Read our sourced investigation.</p>'r/bin/env python3
"""Source-checked, independently authored public-interest report.

Runs after generated stories and the settlement investigation, so routine news
refreshes do not delete the report or its homepage/category placements.
Editorial review: public ICO records only; no invented interview or allegation.
"""
import datetime as dt
from html import escape
import json
import re
from pathlib import Path

try:
    from . import build_articles as news
except ImportError:
    import build_articles as news

SITE = Path(__file__).resolve().parents[1] / "site"
PATH = "stories/who-gave-them-my-number-uk-nuisance-calls-data-brokers.html"
URL = "https://www.uklivebrief.co.uk/" + PATH
DATE = "2026-12-13"
UPDATED = "2026-12-14"
AUTHOR = "Adarsh Reni John"
TITLE = "Who Is Behind Britain's Mystery Calls? Unverified SIM Cards, Personal Data Trading and Questions for the Government"
DESCRIPTION = ("Two reported caller IDs raise questions about UK prepaid SIM verification, "
               "personal data trading, nuisance calls and Government safeguards.")
SOURCES = {
 "bluon": ("https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/11/solar-firm-made-almost-500-nuisance-calls-every-day-for-a-year/",
           "ICO, 4 November 2026 — Bluon Energy enforcement announcement"),
 "penalty": ("https://ico.org.uk/action-weve-taken/enforcement/2026/11/bluon-energy-ltd-mpn/",
             "ICO monetary penalty decision — Bluon Energy Ltd"),
 "complaints": ("https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/10/complaints-about-automated-nuisance-calls-hit-five-year-high/",
                "ICO, 9 October 2026 — complaints about automated nuisance calls"),
 "july": ("https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/07/two-home-improvement-companies-fined-370-000-for-nuisance-calls-targeting-vulnerable-people/",
          "ICO, 8 July 2026 — penalties against two home-improvement firms"),
 "brokers": ("https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/organisations-using-marketing-services-of-data-brokers/",
             "ICO guidance — organisations using data brokers"),
 "leads": ("https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/direct-marketing-guidance/collect-information-and-generate-leads/",
           "ICO guidance — collecting data and generating leads"),
 "pecr": ("https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/electronic-and-telephone-marketing/",
          "ICO guidance — electronic and telephone marketing"),
 "rights": ("https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-object/",
            "ICO guidance — absolute right to object to direct marketing"),
 "complain": ("https://ico.org.uk/make-a-complaint/nuisance-calls-and-messages/",
              "Report nuisance calls to the ICO"),
 "tps": ("https://www.tpsonline.org.uk/", "Telephone Preference Service"),
 "sim": ("https://www.ofcom.org.uk/siteassets/resources/documents/consultations/category-1-10-weeks/call-for-input-reducing-mobile-messaging-scams/main-documents/cfi-reducing-mobile-messaging-scams.pdf",
         "Ofcom — Reducing mobile messaging scams, section 5.11, page 26"),
 "spoof": ("https://www.ofcom.org.uk/phones-and-broadband/scam-calls-and-messages/types-of-scam-calls-texts-and-messages",
           "Ofcom, 15 July 2026 — caller ID spoofing"),
 "rules2026": ("https://www.ofcom.org.uk/phones-and-broadband/scam-calls-and-messages/new-rules-to-thwart-text-message-scammers-and-protect-consumers-and-businesses",
               "Ofcom, 15 July 2026 — mobile anti-scam rules and calling-line guidance"),
 "parliament2026": ("https://questions-statements.parliament.uk/written-questions/detail/2026-01-14/105890/",
                    "UK Parliament — answer on nuisance calls, 23 January 2026"),
}
PHOTO = {
    # Object-only illustrative photo: no identifiable person or model release needed.
    # Wikimedia Commons file page confirms original creator's CC BY-SA 4.0 grant.
    "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/82/The_phone_lying_on_the_desk.jpg/960px-The_phone_lying_on_the_desk.jpg?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail&_=20230303051935",
    "image_source": "https://commons.wikimedia.org/wiki/File:The_phone_lying_on_the_desk.jpg",
    "image_credit": "Ibrohim Toxirov",
    "image_license": "CC BY-SA 4.0",
    "image_license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
    "image_alt": "Illustrative photograph of a mobile phone resting on a desk, with no identifiable person",
    "image_label": "Illustrative device photograph; resized for web and cropped on front page",
}

def link(key, title=None):
    url, label = SOURCES[key]
    return ('<a href="' + escape(url, quote=True) +
            '" target="_blank" rel="noopener noreferrer">' +
            escape(title or label) + '</a>')

def report_html():
    return (
      '<div class="container ilr-report privacy-report">'
      '<nav class="story-breadcrumb" aria-label="Breadcrumb">'
      '<a href="../">Home</a><span>›</span><a href="../categories/uk-news.html">UK News</a>'
      '<span>›</span>Special investigation</nav>'
      '<header class="article-header">'
      '<div class="article-meta"><span>PUBLIC-INTEREST INVESTIGATION</span>'
      '<span>13 DECEMBER 2026 · UPDATED 14 DECEMBER 2026</span><span>DATA PRIVACY</span></div>'
      '<p class="story-format">UK LIVE BRIEF / SPECIAL INVESTIGATION</p>'
      '<h1>WHO IS BEHIND BRITAIN’S MYSTERY CALLS? Unverified SIM cards, '
      'personal data trading and questions for the Government</h1>'
      '<p class="article-deck"><strong>Two reader-reported caller IDs, no blanket UK identity-registration requirement for prepaid SIMs, and questions over data brokers. Who is accountable?</strong></p>'
      '<div class="article-byline"><strong>Investigated and written by '
      + escape(AUTHOR) + '</strong> · UK Live Brief · Published 13 December 2026</div>'
      '</header>'
      + news.photo_html(PHOTO) +
      '<div class="ilr-report__body">'
      '<p>It begins with an unfamiliar telephone number. A stranger introduces themselves '
      'as a representative of a marketing business, energy company, recruitment agency '
      'or another service. They may already know your name — and sometimes other details '
      'you cannot recall giving them. You ask one question: <strong>“Where did you get '
      'my number?”</strong> The answer may be unclear.</p>'
      '<p>UK Live Brief examined public Information Commissioner’s Office (ICO) '
      'enforcement decisions, complaints data and official direct-marketing guidance. '
      'Those records show that companies can obtain names and telephone numbers through '
      'commercial leads and intermediaries, and that some businesses have broken the '
      'rules governing the resulting calls. They do <strong>not</strong> prove that '
      'every unexpected call is illegal or that every agency uses unlawfully obtained data.</p>'
      '<h2>Two reported caller IDs — what can be verified?</h2>'
      '<p>The writer, Adarsh Reni John, reports receiving calls with two '
      'UK mobile numbers displayed: <strong>07519 ***117</strong> and '
      '<strong>07546 ***850</strong>. Their middle digits are deliberately '
      'masked because the actual callers have not been identified.</p>'
      '<p>The reported caller IDs are not independently verified '
      'call-routing evidence. UK Live Brief has not established '
      'who placed either call, who owns either number or whether '
      'the calls were unlawful. A displayed number can be '
      'spoofed and may belong to an uninvolved subscriber. '
      'No person or company associated with either number is '
      'accused of wrongdoing. Readers should not contact '
      'or target these numbers. See '
      + link("spoof", "Ofcom’s caller-ID warning") + '.</p>'
      '<h2>Why does Britain not require ID checks for all prepaid SIMs?</h2>'
      '<p>There is <strong>no blanket UK requirement for mobile '
      'networks to obtain identity-registration information '
      'when issuing SIM cards</strong>, as Ofcom explains in '
      + link("sim", "section 5.11 of its official report") +
      '. Pay-monthly operators normally gather billing '
      'details and carry out credit checks; prepaid '
      'services typically do not require credit checks. '
      'The policy creates questions about tracing abuse.</p>'
      '<p>Neither reported caller ID has been shown to come '
      'from an unregistered prepaid SIM. Ofcom also warns '
      'of possible privacy, access and black-market '
      'drawbacks to universal registration. Policymakers '
      'should explain the evidence for the present balance '
      'and what alternative anti-scam measures can trace '
      'misuse without unnecessarily collecting personal data.</p>'
      '<h2>Nearly 200,000 calls — and a £105,000 fine</h2>'
      '<p>On <strong>4 November 2026</strong>, the ICO announced a '
      '<strong>£105,000 fine</strong> against <strong>Bluon Energy Ltd</strong>, '
      'a London solar-panel business, for instigating <strong>194,379 unsolicited '
      'live direct-marketing calls</strong> between April 2024 and April 2025 '
      'to telephone numbers registered with the Telephone Preference Service (TPS) '
      'for more than 28 days. The ICO and TPS received 61 complaints about the calls.</p>'
      '<p>The company had purchased leads from third-party suppliers without '
      'sufficiently verifying whether calls were permitted. The case highlights '
      'the importance of checks when contact lists are bought — and that buying a '
      'marketing lead does not free the purchaser from legal responsibilities. '
      'The detailed records are in the ' + link("bluon", "ICO announcement") +
      ' and ' + link("penalty", "formal monetary penalty decision") + '.</p>'
      '<h2>Complaints continued to climb in 2026</h2>'
      '<p>According to the ICO, complaints about <em>automated</em> nuisance calls '
      'rose from <strong>1,374 in July</strong> to <strong>2,178 in August</strong>, '
      'then <strong>3,684 in September</strong>. The ICO later reported '
      '<strong>4,734 complaints in October 2026</strong>. The October total was '
      'nearly 250% above the July figure. These are complaint counts, not a census '
      'of calls or a measure of how many people are affected across the whole country. '
      'See the ' + link("complaints", "ICO’s October warning") +
      ' and ' + link("bluon", "November update") + '.</p>'
      '<p>In July, two home-improvement companies had also been fined a combined '
      '<strong>£370,000</strong> for nuisance calls targeting vulnerable people, '
      'according to a separate ' + link("july", "ICO enforcement announcement") + '.</p>'
      '<h2>How do unknown companies get a telephone number?</h2>'
      '<p>There is no single route. An individual might submit a job application, '
      'request an online quotation, use a price-comparison service, or enter details '
      'into a contact form. Businesses can collect the information for that purpose '
      'and in some circumstances share it further. A separate intermediary may sell '
      'or rent marketing lists, add information to an existing profile, or match '
      'an address to a phone number.</p>'
      '<p>The ICO expressly describes these activities in its '
      + link("brokers", "guidance on the marketing services of data brokers") +
      '. Some sharing is lawful if the requirements are met. Other calls can arise '
      'from fraud, breaches, scraping or misuse. Without examining the original '
      'collection and disclosure records, nobody can honestly identify the source '
      'of an individual’s telephone number.</p>'
      '<h2>Does a stranger automatically need your permission to call?</h2>'
      '<p>Not every unsolicited live marketing call is automatically illegal. '
      'UK data-protection law generally requires fair, transparent processing and '
      'a lawful basis. The Privacy and Electronic Communications Regulations '
      '(PECR) restrict calls to TPS-registered numbers and to people who have '
      'objected to marketing from the caller, subject to applicable conditions '
      'and exceptions. Automated recorded marketing calls are subject to stricter '
      'consent requirements. Some sectors also have their own rules.</p>'
      '<p>The ' + link("pecr", "ICO’s telephone-marketing rules") +
      ' explain these distinctions. Someone whose number was acquired from a '
      'commercial list is entitled to ask how the organisation uses their data; '
      'the business still needs to comply with the law.</p>'
      '<h2>Who is accountable in a chain of data brokers?</h2>'
      '<p>Data brokers are subject to the law, and so are their customers. '
      'The ICO says organisations using brokers should carry out due diligence, '
      'provide appropriate privacy information and establish a lawful basis '
      'for their own use of the information. A claim that a supplier obtained '
      'permission does not automatically settle the legal question. '
      'See ' + link("leads", "the ICO’s lead-generation guidance") + '.</p>'
      '<h2>Who sets the UK rules — and why do unwanted calls continue?</h2>'
      '<p>The Government and Parliament determine the legal framework '
      'for telecommunications; Ofcom regulates mobile providers and '
      'the allocation and use of telephone numbers, while the ICO '
      'enforces marketing privacy rules. The lack of mandatory '
      'prepaid-SIM identity registration is a policy position, not '
      'evidence that any individual retailer has broken the law.</p>'
      '<p>It would be inaccurate to say the Government has done nothing. '
      'A ' + link("parliament2026", "23 January 2026 parliamentary answer") +
      ' describes measures against scam and nuisance calls. On 15 July 2026, '
      + link("rules2026", "Ofcom announced a further package of protections") +
      ', including stronger rules for scam messages, volume limits '
      'on pay-as-you-go messaging, business-sender due diligence '
      'and guidance aimed at international calls that spoof UK '
      'mobile numbers. These actions do not prove every call is '
      'prevented or that enforcement is sufficiently effective.</p>'
      '<p>These challenges do not remove the need for scrutiny. '
      'How many complaints result in investigations? Are lead suppliers '
      'adequately checked? Can a member of the public realistically find '
      'the original source of their contact details? Are penalties and '
      'enforcement resources sufficient? These are reasonable questions '
      'for the regulator, ministers and Parliament.</p>'
      '<h2>Questions ministers, Ofcom and mobile networks must answer</h2>'
      '<ol>'
      '<li>Why is compulsory prepaid-SIM identity registration not '
      'required, and what evidence underpins that decision?</li>'
      '<li>How often are nuisance-call reports traced to the real '
      'originator rather than a spoofed caller ID?</li>'
      '<li>What measurable outcomes have followed the July 2026 '
      'Ofcom anti-scam changes?</li>'
      '<li>How are marketing firms held accountable for the '
      'sources of the telephone numbers they buy?</li>'
      '<li>Can consumers realistically identify who passed '
      'their personal information through a supply chain?</li>'
      '</ol>'
      '<h2>Is there evidence of a secret government agenda?</h2>'
      '<p><strong>This investigation found no verified evidence that the UK '
      'Government secretly directs marketing agencies to obtain or distribute '
      'personal telephone numbers unlawfully.</strong> Public decisions show '
      'real problems with commercial lead handling and regulatory compliance, '
      'but they do not establish a covert government programme. Claims of '
      'intentional government wrongdoing require specific, independently '
      'verifiable evidence, not the fact that unwanted calls continue.</p>'
      '<h2>Your rights: what to ask an unknown caller</h2>'
      '<p>A person can ask a company to explain where it obtained their '
      'personal information, request access to information held about them, '
      'and object to direct marketing. The right to object to using personal '
      'information for direct marketing is <strong>absolute</strong>, subject '
      'to the applicable processing rules. See the '
      + link("rights", "ICO’s right-to-object guidance") + '.</p>'
      '<ol>'
      '<li>Note the date, time, displayed number and company name, if provided.</li>'
      '<li>Ask who originally supplied the contact information and on what basis '
      'the business is using it.</li>'
      '<li>Object clearly to any further use of your data for direct marketing.</li>'
      '<li>Consider a subject access request for relevant personal data and '
      'available source and recipient information.</li>'
      '<li>Report suspected unlawful marketing to the ICO. '
      'Register with the TPS if appropriate.</li>'
      '<li>If the call involves impersonation, urgent payment demands or fraud, '
      'report it to the appropriate fraud or police service. '
      'Never give a surprise caller a password or one-time code.</li>'
      '</ol>'
      '<p>Caller ID can be falsified. Preserve complete screenshots, '
      'call logs, timestamps and the unmasked displayed numbers '
      'for your phone provider and the relevant regulator, not '
      'for public accusations against unknown subscribers. '
      'Where supported, suspected scam calls can also be reported '
      'to your network using <strong>7726</strong>. See '
      + link("rules2026", "Ofcom’s reporting guidance") + '.</p>'
      '<h2>Where to report it</h2>'
      '<p>' + link("complain", "The ICO has an online nuisance-call complaint service") +
      '. The ' + link("tps", "Telephone Preference Service") +
      ' provides a free registration and complaint route for unwanted live marketing calls. '
      'Silent or abandoned calls can be reported to Ofcom, while '
      'fraud should be reported to the appropriate police/fraud service.</p>'
      '<h2>Questions that still demand answers</h2>'
      '<p><strong>Who collected the information? Who sold or shared it? '
      'What checks were made? Why was the person called? And what happens '
      'when those rules are ignored?</strong></p>'
      '<p>The law does not require members of the public to accept marketing '
      'without limit. Enforcement decisions demonstrate both the existence '
      'of unlawful practices and the regulator’s capacity to penalise them. '
      'Yet continuing complaints show why the effectiveness of the overall '
      'system remains a matter of public interest.</p>'
      '<p><strong>A telephone number is not an open invitation for anyone to call.</strong></p>'
      '<h2>Have you experienced something similar?</h2>'
      '<p>Readers can use the ' + link("complain", "ICO reporting service") +
      ' for suspected unlawful marketing and contact our '
      '<a href="../contact.html">UK Live Brief newsroom</a> '
      'with a factual account. Do not submit passwords, bank details '
      'or identity documents. Unverified allegations about named '
      'individuals or agencies will not be published as facts.</p>'
      '<h2>Sources and how this investigation was conducted</h2>'
      '<p>This original report was researched by reviewing publicly available '
      'regulatory enforcement decisions, ICO complaint statistics and '
      'direct-marketing guidance. It does <strong>not</strong> claim '
      'confidential documents, interviews with complainants or a new '
      'regulatory finding. The ICO’s official position has not yet '
      'been obtained through a direct press enquiry.</p>'
      '<ul>' + ''.join('<li>' + link(k) + '</li>' for k in (
         "bluon", "penalty", "complaints", "july", "brokers",
         "leads", "pecr", "rights", "complain", "sim", "spoof",
          "rules2026", "parliament2026"
      )) + '</ul>'
      '<p class="ilr-report__licence">Photo: '
      '<a href="' + escape(PHOTO["image_source"], quote=True) +
      '" target="_blank" rel="noopener noreferrer">' + escape(PHOTO["image_credit"]) + ' / Wikimedia Commons</a>, '
      '<a href="' + escape(PHOTO["image_license_url"], quote=True) +
      '" target="_blank" rel="noopener noreferrer">' + escape(PHOTO["image_license"]) + '</a>. '
      'Photo resized for web and cropped in the homepage preview. '
      'Illustrative image, not a photograph of an investigated caller or agency.</p>'
      '<p class="ilr-report__correction">Investigated and written by '
      '<strong>' + escape(AUTHOR) + '</strong> · UK Live Brief, '
      'published 13 December 2026 · updated 14 December 2026. '
      'For corrections, contact the <a href="../contact.html">newsroom</a>.</p>'
      '</div></div>'
    )

def story():
    schema = {
       "@context": "https://schema.org",
       "@type": "NewsArticle",
       "headline": TITLE,
       "description": DESCRIPTION,
       "datePublished": DATE,
       "dateModified": UPDATED,
       "inLanguage": "en-GB",
       "mainEntityOfPage": URL,
       "author": {"@type": "Person", "name": AUTHOR},
       "publisher": {"@type": "Organization", "name": "UK Live Brief",
                     "url": "https://www.uklivebrief.co.uk/"},
       "isBasedOn": [u for u, _ in SOURCES.values() if u.startswith("https://ico.org.uk/")],
    }
    return news.template(TITLE, DESCRIPTION, report_html(), canonical=URL,
                         social_image=PHOTO["image_url"], article_schema=schema)

def feature_html(prefix):
    href=prefix + PATH
    pic=PHOTO
    return (
       '<section class="container ilr-feature privacy-feature" aria-labelledby="privacy-feature-heading">'
       '<a class="ilr-feature__photo" href="' + href + '">'
       '<img src="' + escape((("../" if prefix else "") + pic["image_local"]) if pic.get("image_local") else pic["image_url"], quote=True) +
       '" alt="' + escape(pic["image_alt"], quote=True) +
       '" loading="lazy" decoding="async"></a>'
       '<div class="ilr-feature__copy">'
       '<span class="ilr-feature__kicker">SPECIAL INVESTIGATION / UK LIVE BRIEF · UPDATED 14 DECEMBER 2026</span>'
       '<h2 id="privacy-feature-heading"><a href="' + href + '">'
       'WHO IS BEHIND BRITAIN’S MYSTERY CALLS? SIM verification and data trading'
       '</a></h2>'
       '<p>They know your name. They have your number. But who passed on your '
       'details? ' + escape(AUTHOR) +
       ' examines the ICO’s nuisance-call findings and the questions regulators must answer.</p>'
       '<p class="ilr-feature__credit">Photograph: '
       + escape(pic["image_credit"]) + ' · ' + escape(pic["image_license"]) +
       ' · <a href="' + escape(pic["image_source"], quote=True) +
       '" target="_blank" rel="noopener noreferrer">Licence and credit</a></p>'
       '<a class="ilr-feature__read" href="' + href +
       '">READ THE SPECIAL INVESTIGATION ↗</a>'
       '</div></section>')

def insert(path, target, fragment):
    html=path.read_text(encoding="utf-8")
    if "privacy-feature" in html:
        raise ValueError("Privacy article feature already present: build from a fresh news edition")
    if target not in html:
        raise ValueError("Expected anchor missing in " + str(path))
    path.write_text(html.replace(target, fragment + "\n" + target, 1), encoding="utf-8")

def promote_homepage_main(home):
    """Pin the investigation to the actual masthead lead with a real credited photo.

    Runs *after* build_articles.py regenerates the headline from fresh RSS. The
    browser's live refresh pins the same canonical story (see app.js).
    """
    html=home.read_text(encoding="utf-8")
    def replace(pattern,content):
        nonlocal html
        html,count=re.subn(pattern,lambda _:content,html,count=1,flags=re.S)
        if count!=1:
            raise ValueError("Homepage main story marker missing: "+pattern[:80])

    cover=PHOTO.get("image_local") or PHOTO["image_url"]
    image=('<img src="'+escape(cover,quote=True)+'" '
           'alt="'+escape(PHOTO["image_alt"],quote=True)+'" '
           'fetchpriority="high" loading="eager" decoding="async">')
    replace(r'<h2 id="lead-title">.*?</h2>',
            '<h2 id="lead-title"><a href="'+PATH+'">'+
            escape(TITLE)+'</a></h2>')
    replace(r'<p id="lead-summary">.*?</p>',
            '<p id="lead-summary">They know your name. They have your number. '
            'Sometimes they know what you searched for. Who shared your information '
            '— and who is responsible? Read our documented investigation.</p>'
            '<p class="lead-story__byline" id="lead-story-byline">'
            'Investigated and written by <strong>'+escape(AUTHOR)+'</strong></p>')
    replace(r'<span class="lead-story__date" id="lead-date">.*?</span>',
            '<span class="lead-story__date" id="lead-date">UPDATED 14 DECEMBER 2026</span>')
    replace(r'<span class="lead-story__tag" id="lead-kind">.*?</span>',
            '<span class="lead-story__tag" id="lead-kind">SPECIAL INVESTIGATION</span>')
    replace(r'<a id="lead-link" href="[^"]*">.*?</a>',
            '<a id="lead-link" href="'+PATH+'">READ THE INVESTIGATION '
            '<span aria-hidden="true">↗</span></a>')
    replace(r'<div class="lead-story__art" id="lead-story-art" aria-hidden="true">.*?</div>',
            '<div class="lead-story__art" id="lead-story-art" aria-hidden="true">'+image+'</div>')
    replace(r'<div id="lead-photo-credit" class="lead-photo-credit">.*?</div>',
            '<div id="lead-photo-credit" class="lead-photo-credit">'
            'Illustrative photo: '+escape(PHOTO["image_credit"])+' · '+
            escape(PHOTO["image_license"])+' · '
            '<a href="'+escape(PHOTO["image_source"],quote=True)+'" '
            'target="_blank" rel="noopener noreferrer">Image source and credit ↗</a></div>')
    replace(r'<article class="lead-story(?: lead-story--photo)?" id="lead-story">',
            '<article class="lead-story lead-story--photo lead-story--investigation" id="lead-story">')
    home.write_text(html,encoding="utf-8")


def publish(site=SITE):
    story_path=site / PATH
    story_path.parent.mkdir(parents=True, exist_ok=True)
    story_path.write_text(story(),encoding="utf-8")
    # Place above the earlier ILR investigation for visible editorial prominence.
    # Use the first, largest editorial hero rather than a second repeated home card.
    promote_homepage_main(site / "index.html")
    for category in ("uk-news","rule-changes"):
        insert(site/"categories"/(category+".html"),
               '<section class="container category-results"',
               feature_html("../"))
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    entry={
       "title": TITLE, "category": "UK News", "source": "UK Live Brief",
       "url": SOURCES["bluon"][0], "article_path": PATH,
       "published_at": DATE+"T13:00:00Z", "updated_at": UPDATED+"T09:20:00Z",
       "abstract": DESCRIPTION, "brief": DESCRIPTION, "byline": AUTHOR,
       "editorial_ready": True, "kind": "Original public-records investigation", **PHOTO
    }
    data["items"]=[entry]+[e for e in data.get("items",[]) if e.get("article_path")!=PATH]
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sitemap=site/"sitemap.xml"
    xml=sitemap.read_text(encoding="utf-8")
    if URL not in xml:
        if "</urlset>" not in xml:
            raise ValueError("Cannot update sitemap")
        sitemap.write_text(xml.replace("</urlset>",
            "<url><loc>"+escape(URL)+"</loc></url>\n</urlset>",1), encoding="utf-8")
    print("Published privacy special investigation:",PATH,
          "by",AUTHOR,"| homepage, UK News, Rule Changes, RSS, sitemap")

def prepare_feature_photo():
    """Never display identifiable strangers in the report's main illustration.

    Prefer an original photographer-licensed object-only photo. If the Commons
    thumb is inaccessible, use another object-only licensed photo or a locally
    cached public-building image rather than a random human portrait.
    """
    from cache_news_photos import download_photo, OUT, identifier
    OUT.mkdir(parents=True,exist_ok=True)
    candidates=[dict(PHOTO),{
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/92/Smartphone_with_case_cover_on_table.jpg/960px-Smartphone_with_case_cover_on_table.jpg?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail&_=20170515162016",
        "image_source": "https://commons.wikimedia.org/wiki/File:Smartphone_with_case_cover_on_table.jpg",
        "image_credit": "Santeri Viinamäki",
        "image_license": "CC BY-SA 4.0",
        "image_license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "image_alt": "Illustrative photograph of a smartphone on a table, with no identifiable person",
        "image_label": "Illustrative device photograph; resized for web and cropped on front page",
    }]
    for candidate in candidates:
        try:
            _,local=download_photo(candidate["image_url"])
        except (OSError,ValueError) as exc:
            print("Object photo candidate not accessible:",type(exc).__name__)
            continue
        PHOTO.update(candidate)
        PHOTO["image_local"]=local
        print("Verified Commons object-only photo:",local,"|",PHOTO["image_credit"])
        return
    from photo_enrich import FALLBACK_PHOTOS
    for category in ("Rule Changes","UK News"):
        fallback=FALLBACK_PHOTOS[category]
        local="assets/news-photos/"+identifier(fallback["image_url"])+".webp"
        if (SITE/local).is_file():
            PHOTO.update(fallback)
            PHOTO["image_local"]=local
            PHOTO["image_license_url"]=(
                "https://creativecommons.org/licenses/by-sa/3.0/" if
                "BY-SA 3.0" in PHOTO["image_license"] else
                "https://creativecommons.org/licenses/by-sa/4.0/")
            PHOTO["image_label"]="Illustrative public-building photograph; resized for web"
            print("Reusing verified building photo with no featured person:",local)
            return
    raise RuntimeError("No verified subject-safe local image; refuse to publish a portrait")


if __name__=="__main__":
    try:
        prepare_feature_photo()
    except (OSError,ImportError,ValueError) as exc:
        raise RuntimeError("Refusing to publish with an unverified or person-identifying photo") from exc
    publish()

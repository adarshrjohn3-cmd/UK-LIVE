"""29 December evening edition, from public Met releases and original film-industry reporting."""
import json
from html import escape
from pathlib import Path
try:
    from . import feature_news_20261229 as morning
except ImportError:
    import feature_news_20261229 as morning
SITE=Path(__file__).resolve().parents[1]/'site'
CANARY='https://news.met.police.uk/news/appeal-after-multiple-women-sexually-assaulted-in-canary-wharf-516563'
DULWICH='https://news.met.police.uk/news/arrest-after-woman-found-dead-in-dulwich-village-516559'
W='https://www.wmagazine.com/culture/dune-part-three-costumes-jacqueline-west-interview-photos'
AP='https://abcnews.com/International/wireStory/china-cancels-dune-part-premiere-screenings-139057289'
REUTERS='https://www.marketscreener.com/news/dune-part-three-previews-cut-in-china-over-tibet-costume-inspiration-ce7850d3da8ef022'
CPS='https://www.cps.gov.uk/prosecution-guidance/contempt-court'
HMCTS='https://www.gov.uk/government/publications/guidance-to-staff-on-supporting-media-access-to-courts-and-tribunals/hmcts-media-guidance-accessible-version'
STORIES=[
{
  "slug": "air-fryer-recipe-rankings-boulangere-potatoes-2026",
  "title": "Potato side dish tops one air-fryer website’s UK recipe chart for 2026",
  "abstract": "Boulangère potatoes led Airfryerkogebogen.dk’s provisional UK landing-page rankings with 5.41% of visits, ahead of a brookie and côte de bœuf. The figures measure website visits, not what households cooked.",
  "category": "UK News",
  "region": "UK consumer trends",
  "stamp": "2026-12-30T07:20:00Z",
  "url": "https://airfryerkogebogen.dk/airfryer-indekset/united-kingdom.html",
  "photo": "Baked_sliced_potatoes.jpg",
  "caption": "Illustrative photograph of oven-baked sliced potatoes from 2010. This is not the recipe website’s own dish or an air-fryer photograph.",
  "sections": [
    [
      "A potato dish takes first place",
      "A Danish recipe website has disclosed its provisional 2026 rankings for UK visitors. Its recipe for boulangère potatoes, a dish built around layers of potato and onion, came first: 5.41% of recorded UK sessions began on that page. The site’s press briefing, dated 21 December and emailed to UK Live Brief on 30 December, lists a brookie (a brownie-cookie bake) at 2.82% and côte de bœuf at 2.64%. The leading recipe was just 0.05 percentage points behind the two runners-up combined."
    ],
    [
      "Autumn figures tell a similar story",
      "During September to November the potato recipe accounted for 6.47% of visits, compared with 2.81% for côte de bœuf and 2.60% for the brookie. On the longer-period chart, moussaka was fourth at 1.82%, followed by salmon en croûte at 1.64%. Welsh tea bread, bara brith, shared seventh place with chocolate courgette cake at 1.32% each."
    ],
    [
      "How the website measured interest",
      "Airfryerkogebogen.dk says it used Microsoft Clarity to identify UK visits, including Northern Ireland, between 1 January and 13 December 2026 and excluded bot traffic. It ranked English-language recipe pages by their share of all recorded UK sessions on the site across all language versions, using the first page of each visit. The same person could return several times. The report is provisional because the measurement period ends before the last days of December."
    ],
    [
      "What the ranking cannot prove",
      "The figures are specific to this website and its audience, not an independent poll of the British public or a measure of national air-fryer ownership, supermarket purchases or meals actually prepared. The briefing does not give the total number of UK visits, so the report cannot establish the number of UK households behind the percentage. The website’s recipe catalogue and traffic sources may also influence the ranking."
    ]
  ],
  "sources": [
    [
      "Airfryerkogebogen.dk: UK Air Fryer Index, full chart and methodology",
      "https://airfryerkogebogen.dk/airfryer-indekset/united-kingdom.html"
    ],
    [
      "Airfryerkogebogen.dk: English recipe website",
      "https://www.airfryerkogebogen.dk/en/"
    ]
  ],
  "note": "Original UK Live Brief reporting based on the self-reported Airfryerkogebogen.dk press briefing and its public UK Air Fryer Index. Figures credited to Airfryerkogebogen.dk, 1 January–13 December 2026 (autumn subset: 1 September–30 November). This is editorial coverage, not a paid promotion. The sender authorised free reuse of the figures and charts with attribution, period and link."
},
{
  "slug": "scotland-council-tax-debt-63-days-april-2027",
  "title": "Scotland plans 63-day breathing space for missed council tax payments",
  "abstract": "A Scottish Government proposal would extend the period before households lose instalment rights and face enforcement from 14 to 63 days, from 1 April 2027 if approved by MSPs.",
  "category": "UK News",
  "region": "Scotland",
  "stamp": "2026-12-29T21:19:00Z",
  "url": "https://www.gov.scot/news/more-time-for-households-to-manage-council-tax-debt/",
  "photo": "Edinburgh_,_Scottish_Parliament_Building_-_geograph.org.uk_-_4960135.jpg",
  "caption": "The Scottish Parliament building in Edinburgh, photographed in April 2016. Archive image; it does not depict the current proceedings.",
  "sections": [
    [
      "What would change?",
      "Scottish households that fall behind on council tax could gain another seven weeks before enforcement action can begin. The Scottish Government announced on 29 December that regulations laid before the Scottish Parliament on 14 December would extend the period following a missed instalment from 14 to 63 days, subject to approval. The intended start date is 1 April 2027."
    ],
    [
      "What the extra time means",
      "The proposal would postpone the point at which a household loses the right to pay by instalments and enforcement can start. It aims to give residents longer to speak to their council, arrange payment or seek debt advice. It does not cancel the bill, write off arrears or create an automatic 63-day payment holiday."
    ],
    [
      "Wider changes are being considered",
      "A consultation is planned for 2027 on how councils collect arrears, including more consistent repayment arrangements and notices, and safeguards for people affected by domestic abuse. These wider measures are separate proposals and have not yet become law. The Scottish Government says additional funding has been provided to Citizens Advice Scotland for debt support."
    ],
    [
      "What households can do now",
      "The announcement applies to Scotland, not automatically to England, Wales or Northern Ireland. Until any new rules take effect, people who are struggling to pay should contact their council promptly, check whether they qualify for Council Tax Reduction and seek free independent debt advice. Do not assume the proposed deadline already applies to an existing bill or enforcement action."
    ],
    [
      "What happens next",
      "The Scottish Parliament must consider the regulations. UK Live Brief will distinguish confirmed commencement from proposals and will update this report if the planned date or rules change."
    ]
  ],
  "sources": [
    [
      "Scottish Government: announcement, 29 December 2026",
      "https://www.gov.scot/news/more-time-for-households-to-manage-council-tax-debt/"
    ],
    [
      "Scottish Government: review of council tax debt and proposed reforms, 3 November 2026",
      "https://www.gov.scot/publications/joint-several-liability-review-statement-action-engagement-summary/"
    ],
    [
      "Council Tax (Administration and Enforcement) (Scotland) Amendment Regulations 2026, linked by the government",
      "https://www.legislation.gov.uk/ssi/2026/371/introduction/made"
    ]
  ],
  "note": "Original UK Live Brief report based on the Scottish Government's public announcement and its November review. The 63-day period and commencement date are conditional on parliamentary approval; the text of the legislation link was not retrievable during this check. The official announcement confirms the proposed change."
},
{
'slug':'canary-wharf-sexual-assaults-police-appeal-december-2026',
'title':'Police seek four women after reported sexual assaults in Canary Wharf',
'abstract':'The Metropolitan Police has renewed an appeal over four incidents in the Canada Place shopping area on 1 December. A man arrested in connection with the investigation has been released on bail.',
'category':'UK News','region':'London','stamp':'2026-12-29T15:53:40Z','url':CANARY,
'photo':'Canary_Wharf_-_40_Bank_Street.jpg',
'caption':'Canary Wharf near Jubilee Park in November 2011. Archive photograph of the wider district, not the site of the reported incidents or evidence of the case.',
'sections':[
('Police want to hear from four women','Detectives investigating a series of reported sexual assaults in Canary Wharf are appealing for women who may have experienced the incidents to speak with officers. The Metropolitan Police issued the appeal on Tuesday 29 December, following reports of four incidents at the Canada Place shopping mall and One Canada Square concourse on the evening of 1 December.'),
('What police have confirmed','Police said the four incidents included reported unwanted contact and an attempted sexual assault. Security staff alerted officers after reviewing CCTV. A 28-year-old man was arrested on suspicion of sexual assault and was subsequently released on bail while enquiries continue. The release does not announce a conviction or charge in relation to the reported assaults. An arrest is not a finding of guilt.'),
('Witnesses and support','Detectives are seeking anyone who was in the shopping area between 8:30pm and 8:40pm that evening and saw something that could assist. The force said specialist officers are available to support those who come forward. The appeal is about gathering information for an ongoing investigation; it is not evidence of a continuing threat in the area.'),
('How to contact police','Anyone who may have information can call 101 and quote CAD 6590/01DEC. Information can also be submitted anonymously to Crimestoppers on 0800 555 111. People who experienced an assault can contact the police directly. Please do not post names, photographs or potentially identifying details publicly. UK Live Brief has not reproduced CCTV or attempted to identify the women.')],
'sources':[('Metropolitan Police: official appeal, 29 December 2026',CANARY),('HMCTS media guidance: reporting restrictions and anonymity',HMCTS),('CPS: contempt of court guidance',CPS)],
'note':'Original reporting based on the Metropolitan Police public release received through our press email. Proceedings may be active after arrest; we report only attributed facts, do not identify potential complainants, and do not speculate about guilt or character.'},
{
'slug':'dulwich-woman-death-murder-investigation-december-2026',
'title':'Woman found dead in Dulwich: police arrest man on suspicion of murder',
'abstract':'A woman in her 60s was found dead after officers responded to a welfare concern on 28 December. Police say a 43-year-old man remains in custody and assess the incident as isolated.',
'category':'UK News','region':'London','stamp':'2026-12-29T15:53:39Z','url':DULWICH,
'photo':'Dulwich_Village_-_geograph.org.uk_-_1182802.jpg',
'caption':'Dulwich Village street scene, February 2009. Archive photograph of the wider area, not the residence or investigation.',
'sections':[
('What happened','The Metropolitan Police launched a murder investigation after a woman was found dead at a property in Dulwich on Monday 28 December. Officers attended following a concern about her welfare. The force confirmed in its Tuesday morning statement that the woman was in her 60s, her next of kin had been informed, and specialist officers were supporting them.'),
('Arrest and ongoing investigation','Police said they arrested a 43-year-old man at the scene on suspicion of murder. He remained in custody at the time of the 29 December release. Officers have not given a cause of death or a motive in that statement, and no charge was announced. The arrest must not be treated as proof of guilt.'),
('Police assessment of public safety','Detective Chief Inspector Lucie Card said investigators were continuing enquiries and currently considered the incident isolated, with no wider danger to members of the public. That assessment is attributed to police and may be updated if their enquiries develop.'),
('Appeal for information','The Met asks anyone with relevant information to call 101, quoting reference 3363/28DEC. The family has already been notified. We are not publishing personal details of the deceased or the arrested man, or images of the property, and will distinguish any future police update from speculation on social media.')],
'sources':[('Metropolitan Police: official statement, 29 December 2026',DULWICH),('CPS: contempt of court guidance',CPS)],
'note':'Original UK Live Brief reporting from the official Metropolitan Police release received by email and verified on its newsroom. The investigation is ongoing; no conclusion about the cause of death or criminal responsibility is drawn.'},
{
'slug':'dune-part-three-china-release-costume-controversy-december-2026',
'title':'Dune: Part Three faces uncertainty in China after cancelled premieres — what is confirmed',
'abstract':'A costume designer’s Dalai Lama-inspired garment became the subject of controversy after reported cancellations of preview events in China. The film’s planned 31 December release has not been confirmed as cancelled.',
'category':'Entertainment','region':'International cinema','stamp':'2026-12-29T15:53:38Z','url':AP,
'photo':'Timothée_Chalamet_2024.jpg',
'caption':'Timothée Chalamet at the Paris premiere of Dune: Part Two in February 2024. Archive portrait, not a photograph from Part Three or any of the cancelled events.',
'sections':[
('Why the release is in the spotlight','With two days remaining before the originally scheduled 31 December release in China, UK Live Brief examines a controversy surrounding Denis Villeneuve’s Dune: Part Three. Earlier in December, the film’s planned premiere and several advance screenings in China were cancelled. Associated Press reporting on 19 December and Reuters reporting on 21 December distinguished the cancelled events from the wider theatrical release.'),
('The wardrobe comment that drew attention','In an interview published by W Magazine on 10 December, costume designer Jacqueline West described how she developed a garment for Timothée Chalamet’s character. Among her references was a design she had seen the Dalai Lama wear. Her explanation concerned costume development and other visual influences, rather than announcing a political campaign by the filmmakers.'),
('What was actually cancelled','According to the Associated Press, the film’s official Chinese social media account announced changes to the premiere and screening arrangements. Some cinemas and the China National Film Museum also cancelled previews. The report did not establish a publicly confirmed reason for every cancellation, and the Chinese release date had originally been set for 31 December. Reuters subsequently reported that the full release had not at that point been called off.'),
('Why China matters to film distributors','China is a major cinema market. A cancelled promotional event can affect marketing and audience awareness, but it is not equivalent to a complete prohibition on showing the film. A box-office effect cannot be calculated from cancelled previews alone. As of this report, we have not located a newer authoritative confirmation that the nationwide release has been banned or that it will definitely proceed.'),
('What viewers should watch for','This is a dated explainer, not a report that a new cancellation was announced today. British cinema availability is separate from release arrangements in China. The relevant next development would be a new distributor or cinema announcement confirming whether the 31 December Chinese opening can proceed.')],
'sources':[('W Magazine: original interview with Jacqueline West, 10 December',W),('Associated Press via ABC News: report of cancelled events, 19 December',AP),('Reuters via MarketScreener: release status reported 21 December',REUTERS)],
'note':'Original film-industry explainer, compiled on 29 December. The exact causes of cancellations and the final China-wide release status remain unconfirmed; this is not a claim that the film is banned. Licensed archive photograph only; no movie footage or promotional artwork reproduced.'}
]
def publish(site=SITE):
    f=site/'data/news.json';data=json.loads(f.read_text(encoding='utf-8'))
    rows=[morning.row_for(s,site) for s in STORIES]
    if site==SITE:
        try: from .feature_news_20261226 import cache_edition_photos
        except ImportError: from feature_news_20261226 import cache_edition_photos
        cache_edition_photos(rows)
    paths={r['article_path'] for r in rows};urls={r['url'].rstrip('/') for r in rows}
    for s,r in zip(STORIES,rows):
        dest=site/r['article_path'];dest.parent.mkdir(parents=True,exist_ok=True)
        html=morning.article(s,r)
        if s['stamp'].startswith('2026-12-30'):
            html=html.replace('29 DECEMBER 2026</span>','30 DECEMBER 2026</span>').replace('editorial desk · 29 December 2026','editorial desk · 30 December 2026').replace('Official sources and verification','Sources and methodology')
        if s['category']=='Entertainment':
            html=html.replace('categories/uk-news.html','categories/entertainment.html').replace('Official sources and verification','Sources and verification')
        dest.write_text(html,encoding='utf-8')
    data['items']=rows+[r for r in data.get('items',[]) if r.get('article_path') not in paths and str(r.get('url','')).rstrip('/') not in urls]
    f.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    sm=site/'sitemap.xml';xml=sm.read_text(encoding='utf-8')
    for r in rows:
        u=morning.news.BASE+r['article_path']
        if u not in xml:xml=xml.replace('</urlset>','<url><loc>'+escape(u)+'</loc></url>\n</urlset>',1)
    sm.write_text(xml,encoding='utf-8')
    for file,prefix,marker,ident,title,selected in [
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','consumer-30-dec','30 December consumer news',[r for r in rows if r['published_at'].startswith('2026-12-30')]),
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','evening-edition-29-dec','29 December evening news',[r for r in rows if r['published_at'].startswith('2026-12-29')]),
        ('categories/uk-news.html','../','<section class="container category-results"','consumer-uk-30-dec','UK consumer news · 30 December',[r for r in rows if r['published_at'].startswith('2026-12-30')]),
        ('categories/uk-news.html','../','<section class="container category-results"','evening-uk-29-dec','UK news · 29 December',[r for r in rows if r['category']=='UK News' and r['published_at'].startswith('2026-12-29')]),
        ('categories/entertainment.html','../','<section class="container category-results"','evening-film-29-dec','Film desk · 29 December',[r for r in rows if r['category']=='Entertainment'])]:
        p=site/file
        if not p.exists():continue
        h=p.read_text(encoding='utf-8')
        if marker in h and 'id="'+ident+'"' not in h:
            panel=morning.panel(selected,prefix,ident,title).replace('object-fit:cover;','object-fit:contain;background:#10161f;')
            p.write_text(h.replace(marker,panel+'\n'+marker,1),encoding='utf-8')
    print('Published source-checked 29 December evening and 30 December consumer reports.')
if __name__=='__main__':publish()

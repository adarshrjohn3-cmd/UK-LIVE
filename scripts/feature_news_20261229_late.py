"""29 December afternoon edition: two police releases, film desk, and an update to the existing Channel report."""
import json
from html import escape
from pathlib import Path
try:
    from . import feature_news_20261229 as morning
except ImportError:
    import feature_news_20261229 as morning
SITE=Path(__file__).resolve().parents[1]/'site'
BBFC='https://www.bbfc.co.uk/release/werwulf-q29sbgvjdglvbjpwwc0xmte4mdy5'
BOATS='https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats'
DAILY=BOATS+'/migrants-detected-crossing-the-english-channel-in-small-boats-last-7-days'
STORIES=[
{
'slug':'werwulf-cinema-walkout-controversy-uk-release-december-2026',
'title':'Werwulf divides horror fans ahead of UK release: what the official content warnings say',
'abstract':'Reports of viewers leaving screenings of Robert Eggers’s new horror film have fuelled debate ahead of its 1 January UK release. The BBFC confirms severe content warnings; the scale of any walkouts remains unverified.',
'category':'Entertainment','region':'Film and UK cinemas','stamp':'2026-12-29T13:25:00Z','url':BBFC,
'photo':'Robert_Eggers_-_The_Witch,Fantastic_Fest_2015-1667_(28894993650)_(cropped).jpg',
'caption':'Director Robert Eggers at Fantastic Fest in September 2015. Archive portrait, not a photograph from Werwulf or a screening of the film.',
'sections':[
('The controversy before New Year’s Day','Robert Eggers’s latest period horror film, Werwulf, is attracting sharply different reactions before British audiences get their first nationwide release on Friday 1 January 2027. Hollywood actors Aaron Taylor-Johnson, Lily-Rose Depp and Willem Dafoe feature in the supernatural story. The British Board of Film Classification (BBFC) lists the film at approximately two hours and confirms Universal Pictures as its UK distributor.'),
('What has been reported about walkouts','LADbible reported on 26 December that individual viewers had described people leaving American cinema screenings, and The Sun covered similar reactions on 29 December. These reports are based in part on accounts posted by audience members online. Neither provides independently audited figures for the number or proportion of patrons who left. It would therefore be misleading to call the phenomenon a nationwide mass walkout or to imply British audiences have already reacted in the same way.'),
('What British viewers can verify','The BBFC reviewed the cinema version on 22 December. Its published advice flags graphic violence, sustained horror, sexual violence, explicit sexual content, nudity and exceptionally strong language. The detailed advice contains spoilers. Viewers who may be affected by these subjects can read the official classification in advance and decide whether the film is suitable for them; there is no need to seek out disturbing footage on social media.'),
('Why critics disagree','Entertainment coverage has split over whether the film’s unrelenting atmosphere serves its medieval horror story or undermines its storytelling. Digital Spy’s review argues that the intensity is part of its appeal, while other reviews gathered by The Independent question whether the brutality overwhelms its narrative. Reactions to a film are opinions, not proof of misconduct by the director or cast.'),
('What comes next','The UK cinema release is listed for New Year’s Day. Check the classification and local cinema listing before buying a ticket. No UK box-office verdict or reliable measure of walkouts can yet be inferred from anecdotal reactions to screenings elsewhere.')],
'sources':[('BBFC: official film details, classification and content advice',BBFC),('LADbible: reported viewer reactions, 26 December','https://www.ladbible.com/entertainment/film/werwulf-walkouts-horror-reactions-robert-eggers-922581-20261226'),('The Sun: reported audience reactions, 29 December','https://www.thesun.co.uk/tvandshowbiz/41537365/fans-flee-aaron-taylor-johnson-werwolf-evil-movie/'),('The Independent: roundup of critical reactions, 24 December','https://www.the-independent.com/bulletin/culture/robert-eggers-werwulf-review-release-date-b3108050.html'),('Digital Spy: film review','https://www.digitalspy.com/movies/a74779653/werwulf-review/')],
'note':'Original UK Live Brief entertainment reporting. Official release and content advice verified against the BBFC; accounts of walkouts are attributed to published reports, not presented as independently verified totals. No proprietary film stills, footage, posters or music reproduced.'},
{
'slug':'forest-street-west-belfast-fatal-fire-december-2026',
'title':'Man dies after house fire in west Belfast as police confirm post-mortem examination',
'abstract':'The Police Service of Northern Ireland confirmed on Tuesday that a man died following a fire at a property in the Forest Street area on Monday 28 December.',
'category':'UK News','region':'Northern Ireland','stamp':'2026-12-29T13:24:00Z','url':'https://www.psni.police.uk/latest-news',
'photo':'FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_(50615352046).jpg','caption':'Fire brigade vehicle in Belfast in May 2015. Archive photograph, not the Forest Street scene.',
'sections':[
('Police confirm the death','A man has died following a fire at a property in the Forest Street area of west Belfast on Monday 28 December. The Police Service of Northern Ireland confirmed the death in a public media statement sent to UK Live Brief on Tuesday morning, 29 December.'),
('Post-mortem examination','The force said a post-mortem examination would take place in due course. The brief statement did not provide the man’s age or identity, give a cause for the fire or specify the cause of death. No such details should be inferred before officers release further information.'),
('What is known about the response','The Irish News reported on Monday that firefighters and ambulance personnel attended a property on Forest Street and that the fire had been extinguished. The police confirmation on Tuesday establishes the fatal outcome; the earlier local reports should not be read as a final account of the incident.'),
('Further information','UK Live Brief will update this report when police provide further confirmed details. Out of respect for the deceased and those close to him we are not publishing unverified names, descriptions or speculation about the circumstances.')],
'sources':[('PSNI latest news (public media statement received directly on 29 December)','https://www.psni.police.uk/latest-news'),('The Irish News: earlier report of emergency response, 28 December','https://www.irishnews.com/news/northern-ireland/evening-briefing-hundreds-attend-protests-in-belfast-against-us-strike-in-cuba-coleraine-gun-attack-was-the-fourth-in-the-town-this-year-and-one-person-injured-in-west-belfast-house-fire-KJ6MQ3ACMJBK5OT5VMKJIRGPJM/')],
'note':'Primary source: PSNI public media statement headed Forest Street, received by UK Live Brief at 11:34am on 29 December 2026. No direct public release URL was located at publication; the PSNI latest-news page is provided for subsequent updates.'},
{
'slug':'peterborough-knife-crime-teenager-court-order-december-2026',
'title':'Peterborough knife-crime case: teenager given curfew and nine months of supervision',
'abstract':'Cambridgeshire Constabulary commended a neighbourhood officer who recovered a knife during a September patrol. The teenager was ordered to complete rehabilitation activity and a monitored curfew.',
'category':'UK News','region':'East of England','stamp':'2026-12-29T13:23:00Z','url':'https://www.cambs.police.uk/area/your-area/cambridgeshire/peterborough/peterborough-south/contact-us/our-priorities',
'photo':'Police_van_on_Cathedral_Square,_Peterborough_-_geograph.org.uk_-_6276919.jpg','caption':'Police van on Cathedral Square in Peterborough, September 2019. Archive photograph; unrelated to the case and not a photograph of the teenager or the officer involved.',
'sections':[
('Officer commended','Cambridgeshire Constabulary has praised a neighbourhood officer after a knife was recovered from a teenager stopped in Peterborough city centre during a patrol in September. The force issued the update on 29 December following the court’s decision earlier in the month.'),
('Court outcome','Police said that at Huntingdon Magistrates’ Court on 23 December the teenager was ordered to take part in five days of rehabilitation activity, observe an electronically monitored three-month curfew and remain under supervision for nine months. This report describes the outcome provided by the force; it does not infer a different sentence or additional charges.'),
('Targeted neighbourhood policing','The constabulary said the officer was undertaking additional patrols supported by the national Knife Crime Concentration Fund, which targets locations facing elevated knife-crime concerns. Inspector Sam Tucker commended the officer in the release and said officers would continue to work alongside communities and partner organisations.'),
('Protecting the young person’s identity','The force confirmed the teenager cannot be named. We have withheld identifying information and have not reproduced the arrest footage or linked to it. The archive photograph above does not depict the case. Readers should not attempt to identify the young person in comments or online.')],
'sources':[('Cambridgeshire Constabulary: current Peterborough neighbourhood priorities','https://www.cambs.police.uk/area/your-area/cambridgeshire/peterborough/peterborough-south/contact-us/our-priorities'),('HM Courts & Tribunals Service: criminal courts media guidance and youth reporting restrictions','https://www.gov.uk/government/publications/guidance-to-staff-on-supporting-media-access-to-courts-and-tribunals/jurisdictional-guidance-to-support-media-access-to-courts-and-tribunals-criminal-courts-guide-accessible-version')],
'note':'Primary source: Cambridgeshire Constabulary news release issued directly to UK Live Brief at 10:58am on 29 December 2026. The court outcome is attributed to that release; no specific public release page was located. Reporting restrictions are respected; no identifying information, prior history or arrest footage is reproduced.'},
{
'slug':'small-boat-activity-in-the-english-channel-bf8eae9816',
'title':'Home Office records no small-boat arrivals over seven days to 28 December',
'abstract':'The Home Office’s 29 December update records zero detected small-boat arrivals between 22 and 28 December. The figures remain provisional and do not count every attempted crossing.',
'category':'Immigration','region':'United Kingdom','stamp':'2026-12-29T13:22:00Z','url':DAILY,
'photo':'Home_Office,_2_Marsham_Street.jpg','caption':'Archive photograph of the Home Office building in London, not a photograph of Channel crossing activity.',
'sections':[
('Seven-day Christmas figures updated','The Home Office and Border Security Command updated their daily small-boat statistics on 29 December. The figures list zero people and zero boats arriving in the UK for each of the seven dates from 22 to 28 December inclusive. This article updates UK Live Brief’s earlier report of 27 December rather than creating a separate article for the rolling count.'),
('The longer-term picture','The same official daily page includes a rolling-year chart through 20 December. It records 25,653 arrivals during the preceding 365 days, 41% below the comparison period a year earlier. Because the rolling chart ends on a different day from the seven-day table, its total should not be interpreted as a final figure for calendar year 2026.'),
('What zero recorded arrivals means','The Home Office counts people detected when arriving in the UK or those intercepted by UK authorities and subsequently brought ashore. Its figures exclude people stopped from leaving France, those returned to France by French authorities and undetected crossings. Zero recorded arrivals is therefore not evidence that no one attempted the journey, and it says nothing about migration through other routes.'),
('Provisional numbers','The operational figures can be revised. The quarterly immigration system statistics undergo more extensive quality checks and provide the final authoritative figures. This remains a dated statistical report, not a live count, a visa-rule change or proof of any particular cause for the change in crossings.')],
'sources':[('Home Office and Border Security Command: daily figures updated 29 December',DAILY),('Home Office: methodology, weekly summaries and long-term data',BOATS)],
'note':'Updated 29 December 2026 after receiving the official GOV.UK notification at 13:17. Originally published 27 December 2026. Figures are provisional and subject to revision.'}
]

def publish(site=SITE):
    feed=site/'data/news.json'; data=json.loads(feed.read_text(encoding='utf-8'))
    rows=[morning.row_for(s,site) for s in STORIES]
    if site==SITE:
        try: from .feature_news_20261226 import cache_edition_photos
        except ImportError: from feature_news_20261226 import cache_edition_photos
        cache_edition_photos(rows)
    paths={r['article_path'] for r in rows}; urls={DAILY.rstrip('/'),BOATS.rstrip('/')}
    for s,r in zip(STORIES,rows):
        dest=site/r['article_path']; dest.parent.mkdir(parents=True,exist_ok=True)
        h=morning.article(s,r)
        if s['category']=='Entertainment': h=h.replace('categories/uk-news.html','categories/entertainment.html').replace('Official sources and verification','Sources and verification')
        if s['category']=='Immigration':
            h=h.replace('categories/uk-news.html','categories/immigration.html').replace('UK Live Brief editorial desk · 29 December 2026','UK Live Brief editorial desk · Originally published 27 December 2026 · Updated 29 December 2026').replace('"datePublished": "2026-12-29T13:22:00Z"','"datePublished": "2026-12-27T08:26:18Z"')
            r['updated_at']=s['stamp']
        dest.write_text(h,encoding='utf-8')
    data['items']=rows+[r for r in data.get('items',[]) if r.get('article_path') not in paths and str(r.get('url','')).rstrip('/') not in urls]
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    sm=site/'sitemap.xml'; xml=sm.read_text(encoding='utf-8')
    for r in rows:
        u=morning.news.BASE+r['article_path']
        if u not in xml: xml=xml.replace('</urlset>','<url><loc>'+escape(u)+'</loc></url>\n</urlset>',1)
    sm.write_text(xml,encoding='utf-8')
    for file,prefix,marker,ident,title,selected in [
        ('index.html','','<section class="container newspaper-desks" id="news-desks"','afternoon-edition-29-dec','29 December afternoon news',rows),
        ('categories/entertainment.html','../','<section class="container category-results"','afternoon-film-29-dec','Film desk · 29 December',rows[:1]),
        ('categories/uk-news.html','../','<section class="container category-results"','afternoon-uk-29-dec','UK news · 29 December',rows[1:3]),
        ('categories/immigration.html','../','<section class="container category-results"','afternoon-immigration-29-dec','Immigration · 29 December',rows[3:])]:
        p=site/file
        if not p.exists():continue
        h=p.read_text(encoding='utf-8')
        if marker in h and 'id="'+ident+'"' not in h:
            panel=morning.panel(selected,prefix,ident,title)
            if selected and selected[0]['category']=='Entertainment': panel=panel.replace('object-fit:cover;','object-fit:contain;background:#10161f;',1)
            p.write_text(h.replace(marker,panel+'\n'+marker,1),encoding='utf-8')
    print('Published three original reports and updated existing Channel report.')
if __name__=='__main__':publish()

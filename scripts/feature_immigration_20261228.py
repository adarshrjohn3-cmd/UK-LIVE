"""UKLB 28 December 2026: two distinct, source-checked immigration explainers."""
import json
from html import escape
from pathlib import Path
try:
    from . import build_articles as news
    from .photo_rights import registered_photo, cached_path
except ImportError:
    import build_articles as news
    from photo_rights import registered_photo, cached_path

SITE=Path(__file__).resolve().parents[1]/"site"
HOST="https://www.uklivebrief.co.uk/"
BASE="https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/"
RULES=BASE+"statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026-accessible"
MEMO=BASE+"explanatory-memorandum-to-the-statement-of-changes-in-immigration-rules-hc-791-10-december-2026-accessible"
TSL="stories/uk-visa-sponsorship-32-occupations-january-2027.html"
GRAD="stories/graduate-visa-january-2027-shortage-list-explained.html"
STORIES=[
 dict(slug="immigration-salary-list-closes-1-january-2027",stamp="2026-12-28T18:00:00Z",
 title="Immigration Salary List closes on 31 December: can existing Skilled Workers still extend their visas?",
 abstract="The end of the salary list closes a route into some sponsored jobs, but transitional rules protect eligible existing workers. Care workers have separate provisions.",
 url=RULES+"#changes-to-appendix-skilled-worker",
 sections=[
 ("A crucial deadline for sponsored jobs","The Immigration Salary List (ISL) reaches its previously announced closing date on 31 December 2026. The December Home Office statement HC 791 removes the appendix from 1 January 2027. The list is distinct from the Temporary Shortage List (TSL), which is being replaced rather than abolished outright. This matters most when an employer sponsors a new application or someone needs to extend or change their sponsored employment."),
 ("Who retains an option to extend?","The Home Office has broadened protections for people who joined the Skilled Worker route in lower-skilled ISL occupations. The additional group is those who entered the route in an ISL job from 22 July 2025 through 31 December 2026. Subject to the detailed rules, eligible workers can seek further permission in these jobs. The amended salary-list criteria normally require the most recent permission to have been as a Skilled Worker in an occupation listed at that time on the ISL or its former Shortage Occupation List, and the proposed job to be in the same occupation code or a qualifying former ISL job. Existing pre-July 2025 transitional provisions also matter. Neither the list closure nor the change itself cancels valid leave."),
 ("What about care workers and people on dependent visas?","The separate conditions for care workers and home carers (6135) and senior care workers (6136) remain in Appendix Skilled Worker. The Home Office says the transition for applications made within the UK continues until 22 July 2028; eligibility must be checked under SW 6.1B. This does not reopen overseas recruitment to those occupations. A dependant or Graduate visa holder is not automatically protected by the existing-worker transition merely because they live or work in Britain. They must meet the applicable requirements if switching into sponsored employment."),
 ("Why the certificate date matters","For the affected amendments a Certificate of Sponsorship (CoS) issued before 1 January 2027 attracts the rules in force on 31 December, if used in an application. The new provisions apply to certificates issued from 1 January. Employers should check the genuine job, correct occupation code, applicable going rate and salary rules rather than assume that a job title or a salary alone qualifies. An assigned CoS is not a visa grant."),
 ("Do not confuse the two lists or settlement","The government explicitly says the expanded ISL transition does not apply simply because an occupation is removed from the TSL. Workers whose job leaves that list may need sponsorship in another eligible occupation to make a further Skilled Worker application, unless another provision applies. Settlement is a separate application with separate rules, including changes due on 27 January. There is no universal new salary figure or automatic settlement entitlement in the ISL closure. Ask the sponsor to identify the exact provision and check official guidance before making decisions about a job or visa.")],
 source_note="HC 791: implementation, APP SW3–SW9 and APP ISL1; explanatory memorandum 5.22–5.26 and 6.6."),
 dict(slug="prison-probation-skilled-worker-visa-january-2027",stamp="2026-12-28T18:00:01Z",
 title="£25,000 visa threshold for eligible probation residential workers: who qualifies from January?",
 abstract="A temporary Skilled Worker concession for prison officers is extended and widened to certain Approved Premises residential jobs. The lower new-entrant threshold is not available to all workers.",
 url=MEMO+"#skilled-worker-changes-relating-to-prison-officers-and-approved-premises-jobs",
 sections=[
 ("A targeted recruitment concession","From 1 January 2027 the Home Office is widening the temporary Skilled Worker arrangements that were introduced in March 2026 to address prison staffing pressures. The change covers prison service officers in occupation code 3314 and specific residential workers in legally designated Approved Premises under occupation code 3229. It is not a general reopening of sponsorship for all prison, probation, welfare or housing posts."),
 ("The £25,000 figure explained","The explanatory memorandum identifies a reduced new-entrant salary threshold for qualifying Approved Premises workers, including some people switching from the Graduate route. For these eligible applicants the general threshold falls from £31,300 to £25,000; the appropriate occupation going rate and other rules must also be satisfied. The figure is not a new universal Skilled Worker minimum, an entitlement to a job, or a promise of future settlement. Salary requirements can be updated."),
 ("When can applicants switch or extend?","The special switching and salary provisions now run to 31 July 2028, replacing the earlier deadlines of 31 December 2026 for switching and 31 December 2027 for the salary arrangement. Under the amended SW 6.1(g), the special occupational eligibility is for permission to stay in the UK: an appropriate CoS must be issued by the deadline, or the person's last Skilled Worker permission must have been in one of these jobs based on a CoS assigned by that deadline. This is not a blanket overseas recruitment route. Eligible sponsorship can be for up to five years at a time, instead of three."),
 ("Who is outside the concession?","A general support worker, care worker, security guard or employee with a different job code cannot use the concession just because their duties sound similar. An ordinary probation officer is not necessarily an Approved Premises residential worker. Nor does being a Skilled Worker dependant or Graduate visa holder by itself establish eligibility: an applicant switching routes needs to satisfy all requirements, including sponsorship, role, salary and any new-entrant conditions."),
 ("What an applicant or employer should check","The changes apply to certificates issued from 1 January 2027; applications using earlier certificates are handled under the old rules for these amendments. Check the employer's sponsor status, the exact job description and occupation code, whether the premises qualify, and the pay requirements before applying. The concession affects entry or further permission on the work route, not automatic permanent residence. Separate settlement rules and personal circumstances require their own assessment.")],
 source_note="HC 791: implementation, APP SW1, SW3, SW7 and SW14–SW17; explanatory memorandum 5.27 and 6.6.")
]

def row_for(s,site):
    photo=registered_photo("British_biometric_passport.jpg")
    local=cached_path(photo["image_url"])
    if (site/local).is_file(): photo["image_local"]=local
    return dict(title=s["title"],category="Immigration",source="UK Live Brief",url=s["url"],
        article_path="stories/"+s["slug"]+".html",published_at=s["stamp"],abstract=s["abstract"],
        brief=s["abstract"],editorial_ready=True,kind="Original source-checked news",**photo)

def article(s,r):
    e=escape
    href=HOST+r["article_path"]
    related='<h2>Related visa changes</h2><ul><li><a href="../'+TSL+'">32 occupations leaving the Temporary Shortage List</a></li><li><a href="../'+GRAD+'">Graduate visa duration from January 2027</a></li></ul>'
    body=('<div class="container"><nav class="story-breadcrumb"><a href="../">Home</a> › <a href="../categories/immigration.html">Immigration</a></nav>'
          '<header class="article-header"><div class="article-meta"><span>IMMIGRATION</span><span>28 DECEMBER 2026</span></div><h1>'+e(r["title"])+'</h1><p class="article-deck">'+e(r["abstract"])+'</p><p class="article-byline">UK Live Brief editorial desk · 28 December 2026</p></header>'
          +news.photo_html(r)+'<div class="article-layout"><div class="article-body">'
          +''.join('<h2>'+e(h)+'</h2><p>'+e(p)+'</p>' for h,p in s["sections"])
          +related+'<h2>Sources and verification</h2><p>'+e(s["source_note"])+'</p><ul>'
          +''.join('<li><a href="'+e(u,quote=True)+'" target="_blank" rel="noopener noreferrer">'+e(l)+'</a></li>' for u,l in [(RULES,"Home Office: Statement of Changes to Immigration Rules HC 791, 10 December 2026"),(MEMO,"Home Office: Explanatory memorandum"),("https://www.gov.uk/skilled-worker-visa","GOV.UK: Skilled Worker visa guidance")])
          +'</ul><p>Checked on 28 December 2026. This is general news reporting, not individual immigration advice. For corrections contact the <a href="../contact.html">newsroom</a>.</p></div></div></div>')
    schema={"@context":"https://schema.org","@type":"NewsArticle","headline":r["title"],"description":r["abstract"],"datePublished":r["published_at"],"dateModified":r["published_at"],"author":{"@type":"Organization","name":"UK Live Brief"},"publisher":{"@type":"Organization","name":"UK Live Brief"},"mainEntityOfPage":href,"image":r["image_url"],"isBasedOn":[RULES,MEMO]}
    return news.template(r["title"],r["abstract"],body,canonical=href,social_image=r["image_url"],article_schema=schema)

def publish(site=SITE):
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    rows=[row_for(s,site) for s in STORIES]
    paths={r["article_path"] for r in rows}
    for s,r in zip(STORIES,rows):
        target=site/r["article_path"]
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(article(s,r),encoding="utf-8")
    data["items"]=rows+[r for r in data.get("items",[]) if r.get("article_path") not in paths]
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sitemap=site/"sitemap.xml"
    xml=sitemap.read_text(encoding="utf-8")
    for r in rows:
        url=HOST+r["article_path"]
        if url not in xml: xml=xml.replace("</urlset>","<url><loc>"+escape(url)+"</loc></url>\n</urlset>",1)
    sitemap.write_text(xml,encoding="utf-8")
    for path,prefix,marker in [(site/"index.html","","<section class=\"container newspaper-desks\" id=\"news-desks\""),(site/"categories/immigration.html","../","<section class=\"container category-results\"")]:
        if not path.is_file(): continue
        html=path.read_text(encoding="utf-8")
        if marker in html and 'id="immigration-28-dec"' not in html:
            cards='<section class="container immigration-edition newspaper-desks" id="immigration-28-dec"><div class="newspaper-desks__heading"><h2>January immigration rules</h2></div><div class="newspaper-desks__grid">'+''.join('<article class="newspaper-desks__card"><span class="section-kicker">IMMIGRATION</span><h3><a href="'+prefix+escape(r["article_path"])+'">'+escape(r["title"])+'</a></h3><p>'+escape(r["abstract"])+'</p></article>' for r in rows)+'</div></section>'
            path.write_text(html.replace(marker,cards+"\n"+marker,1),encoding="utf-8")
    print("Immigration explainers published:",len(rows))

if __name__=="__main__":
    publish()

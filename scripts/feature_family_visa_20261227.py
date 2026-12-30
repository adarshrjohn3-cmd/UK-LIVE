#!/usr/bin/env python3
"""Permanent original explainer: HC 791 Appendix FM changes on 4 January 2027."""
import json
import re
from html import escape
from pathlib import Path
try:
    from . import build_articles as news
    from .photo_rights import registered_photo
except ImportError:
    import build_articles as news
    from photo_rights import registered_photo

SITE = Path(__file__).resolve().parents[1] / "site"
PATH = "stories/uk-spouse-visa-income-credibility-january-2027.html"
TITLE = "UK spouse visa rules change on 4 January 2027: whose income will face new checks?"
DECK = "A dependant earning £25,000 does not personally need £29,000 to stay on an eligible work-dependant route. A switch to a spouse Family Visa is different: qualifying combined income normally must reach £29,000. The 4 January 2027 income checks also matter."
STAMP = "2026-12-27T06:30:00Z"
DATE = "27 December 2026"
STATEMENT = "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026-accessible"
MEMO = "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026/explanatory-memorandum-to-the-statement-of-changes-in-immigration-rules-hc-791-10-december-2026-accessible"
PARTNER = "https://www.gov.uk/uk-family-visa/proof-income-partner"
PARTNER_APPLY = "https://www.gov.uk/uk-family-visa/partner-spouse"
FM = "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-fm-family-members"
FMSE = "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-fm-se-family-members-specified-evidence"
WORK = "https://www.gov.uk/skilled-worker-visa/your-partner-and-children"
ILR = "https://www.gov.uk/indefinite-leave-to-remain-tier-2-t2-skilled-worker-visa/family-members"
CAPTION = "AI-generated editorial illustration of passports, wedding rings and financial documents, with a fictional couple in London. Not a documentary photograph or evidence of any visa decision."

SECTIONS = [
    ("What is changing, and when?", [
        "The Home Office is introducing a new financial credibility requirement for the family immigration route from 4 January 2027. The change, set out in the Statement of Changes to the Immigration Rules HC 791 published on 10 December, is aimed at ensuring that jobs and earnings used to satisfy family-visa financial requirements reflect real economic activity.",
        "The new provisions, APP FM1 to APP FM4, allow caseworkers to assess whether claimed employment or income is genuine and whether it has been arranged or exaggerated merely to reach the required figure. In its explanatory memorandum, the Home Office says it wants decision makers to consider the relevant evidence and protect the integrity of the financial requirement.",
        "This is a published Immigration Rules change with a future commencement date, not a consultation proposal. The official implementation section specifies 4 January, not 5 January. The Appendix FM provisions are not in the separate list of amendments carrying the express pre-4 January application protection; people with pending applications should not assume that submitting before that date necessarily exempts them."
    ]),
    ("Does the £29,000 spouse visa threshold change?", [
        "No new minimum income figure is introduced by these particular amendments. The usual minimum for new partner applications remains £29,000 a year. The difference is how confidently the Home Office can establish that the money or employment claimed under the relevant financial rules is real.",
        "For some people who first applied under the partner route before 11 April 2024 and meet its transitional conditions, the earlier £18,600 starting figure remains relevant, with additional amounts for certain children up to a £29,000 cap. The new in-country credibility provision expressly references that transitional financial rule too. People who qualify for the adequate-maintenance alternative because their sponsor receives a specified benefit, or who rely on eligible cash savings, should check the distinct requirements for those routes. This change is about the credibility of employment or income relied on under the cited provisions; it does not abolish those alternatives."
    ]),
    ("A dependant earning £25,000: is this enough to switch after their partner gets ILR?", [
        "There are two different immigration routes. Someone lawfully working in Britain on a Skilled Worker or Health and Care Worker dependant visa does not need to earn £29,000 personally just to hold or extend that dependant permission. Their own £25,000 annual wage is not, by itself, a reason for their work-dependant visa to fail. Other eligibility requirements still apply.",
        "If the main Skilled Worker or Health and Care Worker obtains indefinite leave to remain (ILR), an existing eligible dependant partner can normally continue on the work-dependant route and extend permission. That partner is not automatically required to switch to a spouse Family Visa. Work-dependant settlement has separate qualifying-residence, relationship, and maintenance requirements.",
        "If the person instead chooses and qualifies to switch to a spouse Family Visa sponsored by a British citizen or a qualifying settled partner, the usual financial test is a combined gross annual income of £29,000. Illustration: the dependant legally earns £25,000 a year in the UK and their settled partner earns £4,000 a year in qualifying income. The total is £29,000 and may meet the numerical threshold. But neither figure guarantees approval: income must be eligible, genuine and evidenced under the correct calculation category, and every other visa requirement must be satisfied. Applicants overseas cannot simply assume their overseas employment income counts.",
        "Switching routes can also affect the settlement clock. The usual five-year spouse Family Visa settlement route requires five continuous qualifying years on a family visa as a partner. Previous time on a Skilled Worker dependant visa does not normally count towards that five-year family-partner period. Eligible people who remain on their work-dependant route can preserve already accrued dependant-route residence. Costs and evidence rules differ, so switching should not be treated as compulsory or automatically beneficial.",
        "The Home Office is also bringing in additional financial credibility checks on 4 January 2027 for certain Appendix FM family visa applications, including eligible switches. This is separate from the £29,000 combined-income threshold, and it does not create a personal £29,000 requirement for existing work-dependant permission. The Skilled Worker ILR changes scheduled for 27 January 2027 are a separate set of rules."
    ]),
    ("Who is affected: new applications, extensions and switches?", [
        "The new rules apply to relevant Appendix FM family applications: partners seeking entry to the UK under the family route; partners applying from inside the UK, including eligible switches from another immigration route; and existing family-route partners seeking an extension. Related child family applications under Appendix FM also receive parallel credibility provisions. The relevant paragraphs are E-ECP.3.5, E-LTRP.3.10, E-ECC.2.8 and E-LTRC.2.8.",
        "For example, someone applying to join a British citizen or a qualifying settled partner from overseas may be affected. So may a person who switches from a different visa to the family partner route in the UK, provided they meet the switching requirements. A family-route partner renewing their permission may likewise need to show the income they rely on is genuine. Merely holding an existing visa does not automatically cancel it or require a fresh application on 4 January."
    ]),
    ("What about existing Skilled Worker and Health and Care Worker dependants?", [
        "A dependant partner of a Skilled Worker or Health and Care Worker is not automatically a family-route spouse visa holder. This distinction matters for thousands of families working in the NHS, social care and other sponsored occupations.",
        "The Appendix FM financial credibility change does not directly impose the family-route £29,000 requirement on work-visa dependant renewals or work-dependant settlement applications. Those applications have their own immigration rules. GOV.UK also explains that eligible dependants may continue extending their work-dependant permission after the main worker obtains indefinite leave to remain. They do not automatically need to switch to a family visa when the main worker settles.",
        "However, a work-visa dependant who chooses and is eligible to switch to the Appendix FM family partner route would have to comply with that route's relevant requirements. Separate Skilled Worker, occupation, sponsorship and settlement changes are outside the scope of this report. The family-route amendment should not be interpreted as a guarantee of eligibility under any other route."
    ]),
    ("Will it apply when a person applies for permanent residence (ILR)?", [
        "For an applicant seeking settlement on the five-year Appendix FM partner route, paragraph E-ILRP.1.3(1A) incorporates the eligibility requirements for permission to stay as a partner, subject to listed exceptions. On that reading, the new E-LTRP.3.10 credibility requirement is relevant when income is relied upon at that stage too. The rules for cash savings at settlement differ from those for limited permission.",
        "This does not mean every indefinite leave to remain (ILR) application now has a £29,000 threshold. Skilled Worker dependants and other immigration routes have their own settlement requirements, and the situations of applicants on different family settlement pathways should be assessed separately. Applicants should distinguish the 4 January family-finance amendment from other changes to the settlement system."
    ]),
    ("Which workers and businesses should pay attention?", [
        "The new rule is not an occupation list or a ban on particular industries. It is relevant when someone relies on employment or income for the specified family-visa financial test. It could therefore matter to workers in healthcare, social care, hospitality, retail, construction, office-based jobs, transport and other sectors, whether their employer is large or small.",
        "A nurse, speech and language therapist, care worker, restaurant employee or shop assistant with genuinely earned wages is not automatically disadvantaged because of their occupation. A legitimate promotion, pay increase, extra shifts or overtime is not prohibited by this amendment, but earnings must be eligible under the applicable financial category and backed by the required evidence. An income figure that appears on paperwork alone but does not reflect real paid work may fail the new test.",
        "The same point applies to business owners, sole traders, freelancers, taxi or delivery workers who are self-employed, and directors or employees of limited companies, including family-run companies. There is no blanket ban on self-employed income. However, turnover is not automatically qualifying personal income, and a company payroll entry is not a substitute for real work and genuinely paid earnings. Existing Appendix FM-SE rules already set different evidence requirements for self-employment and certain closely held UK companies. The new credibility test is an additional consideration."
    ]),
    ("What evidence should applicants keep?", [
        "Employees should check the specified evidence for their income category. This may include payslips, personal bank statements showing receipt of wages and an employer letter confirming employment and earnings. If relying on variable earnings or a recent job change, applicants should establish which calculation period and category apply.",
        "Self-employed applicants and those relying on a specified limited company's income may need relevant tax returns, HMRC filing evidence, accounts, bank statements, ongoing trading evidence, and salary or dividend documents where appropriate. The exact list depends on the business structure and the income category in Appendix FM-SE. These are examples, not a complete checklist. In-country applicants may sometimes combine their lawful eligible earnings with their partner's; overseas applicants cannot assume that their own current salary counts in the same way.",
        "The central question is not whether someone works in care, owns a business or earns overtime, but whether the income is genuine, eligible and properly evidenced under the route used. Readers with complex cases, pending applications, or questions about their settlement route should consult an appropriately regulated UK immigration adviser or solicitor. This report is general news analysis and not individual immigration advice."
    ])
]
LINKS = [
    ("Home Office: HC 791, implementation and APP FM1–FM4", STATEMENT),
    ("Home Office: explanatory memorandum, paragraphs 5.33–5.34", MEMO),
    ("GOV.UK: partner or spouse family visa financial requirements", PARTNER),
    ("GOV.UK: family partner visa and five-year settlement period", PARTNER_APPLY),
    ("Immigration Rules: Appendix FM, including E-ILRP.1.3(1A)", FM),
    ("Immigration Rules: Appendix FM-SE, specified evidence", FMSE),
    ("GOV.UK: Skilled Worker partner and children", WORK),
    ("GOV.UK: work-route dependant settlement and extensions", ILR),
]

def row_for():
    row = dict(title=TITLE, category="Immigration", source="UK Live Brief",
               url=STATEMENT, article_path=PATH, published_at=STAMP,
               date_modified="2026-12-30", abstract=DECK, brief=DECK,
               editorial_ready=True, kind="Original source-checked news",
               region="United Kingdom")
    row.update(image_local=news.FAMILY_AI_PATH, image_url=news.BASE+news.FAMILY_AI_PATH,
               image_source=news.BASE+news.FAMILY_AI_PATH, image_credit="UK Live Brief",
               image_license="Original AI-generated editorial illustration",
               image_alt=CAPTION, image_label="AI-generated editorial illustration",
               image_rights_verified=True, image_rights_checked="2026-12-27", image_ai_generated=True)
    row["editorial_photo_caption"] = CAPTION
    return row

def article(row):
    e = escape
    photo = news.photo_html(row)
    if not photo:
        raise RuntimeError("Approved editorial illustration unavailable")
    sections = "".join("<h2>"+e(h)+"</h2>"+"".join("<p>"+e(p)+"</p>" for p in ps) for h, ps in SECTIONS)
    sources = "".join('<p><a href="'+e(url,quote=True)+'" rel="noopener noreferrer">'+e(label)+' ↗</a></p>' for label,url in LINKS)
    body = ('<div class="article-shell container"><nav class="story-breadcrumb"><a href="../">Home</a> › '
            '<a href="../categories/immigration.html">Immigration</a> › UK visa rules</nav>'
            '<header class="article-header"><div class="article-meta"><span>UNITED KINGDOM / IMMIGRATION</span><span>'+DATE.upper()+'</span></div>'
            '<h1>'+e(TITLE)+'</h1><p class="article-deck">'+e(DECK)+'</p>'
            '<p class="article-byline">UK Live Brief editorial desk · Published '+DATE+' · Updated 30 December 2026</p></header>'+photo+
            '<div class="article-layout"><div class="article-body">'+sections+
            '<section class="article-source-citation"><h2>Official sources and verification</h2>'
            '<p>Independently written and verified against published Home Office changes and GOV.UK guidance; originally published 27 December and updated 30 December 2026.</p>'+sources+
            '<p>Contains public sector information licensed under the <a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/">Open Government Licence v3.0</a>, except where otherwise stated.</p></section>'
            '<p>For corrections, <a href="../contact.html">contact the UK Live Brief newsroom</a>.</p></div></div></div>')
    canonical = news.BASE+PATH
    schema = {"@context":"https://schema.org","@type":"NewsArticle","headline":TITLE,"description":DECK,
              "datePublished":STAMP,"dateModified":"2026-12-30T21:00:00Z","inLanguage":"en-GB","mainEntityOfPage":canonical,
              "image":row["image_url"],"isBasedOn":[u for _,u in LINKS],
              "author":{"@type":"Organization","name":"UK Live Brief"},
              "publisher":{"@type":"Organization","name":"UK Live Brief"}}
    return news.template(TITLE,DECK,body,canonical=canonical,social_image=row["image_url"],article_schema=schema)

def panel(row, prefix):
    e = escape
    link = prefix+PATH
    return ('<section class="container ilr-feature" id="family-finance-feature" aria-labelledby="family-finance-heading">'
            '<a class="ilr-feature__photo" href="'+link+'"><img src="'+e(news.photo_src(row,prefix),quote=True)+
            '" alt="'+e(CAPTION,quote=True)+'" loading="lazy" decoding="async"></a>'
            '<div class="ilr-feature__copy"><span class="ilr-feature__kicker">IMMIGRATION / FAMILY VISAS · UPDATED 30 DECEMBER 2026</span>'
            '<h2 id="family-finance-heading"><a href="'+link+'">'+e(TITLE)+'</a></h2><p>'+e(DECK)+
            '</p><p class="ilr-feature__credit">'+news.photo_credit_markup(row)+'</p>'
            '<a class="ilr-feature__read" href="'+link+'">READ THE FULL REPORT ↗</a></div></section>')

def publish(site=SITE):
    row = row_for()
    if not (site/news.FAMILY_AI_PATH).is_file():
        raise RuntimeError("Approved editorial illustration missing")
    feed = site/"data/news.json"
    data = json.loads(feed.read_text(encoding="utf-8"))
    data["items"] = [row] + [r for r in data.get("items",[]) if r.get("article_path")!=PATH]
    dest = site/PATH
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(article(row),encoding="utf-8")
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sitemap = site/"sitemap.xml"
    xml = sitemap.read_text(encoding="utf-8")
    canonical = news.BASE+PATH
    if canonical not in xml:
        if "</urlset>" not in xml:
            raise ValueError("Invalid site sitemap")
        sitemap.write_text(xml.replace("</urlset>","<url><loc>"+escape(canonical)+"</loc></url>\n</urlset>",1),encoding="utf-8")
    for page,prefix,marker in (
        (site/"index.html","","<section class=\"container coverage\" id=\"latest\""),
        (site/"categories/immigration.html","../","<section class=\"container category-results\""),
        (site/"categories/rule-changes.html","../","<section class=\"container category-results\""),
    ):
        raw = page.read_text(encoding="utf-8")
        if 'id="family-finance-feature"' in raw:
            raw = re.sub(r'<section\b[^>]*\bid="family-finance-feature"[^>]*>.*?</section>\s*',"",raw,count=1,flags=re.S)
        if marker not in raw:
            raise ValueError("Could not locate existing feature placement: "+str(page))
        page.write_text(raw.replace(marker,panel(row,prefix)+"\n"+marker,1),encoding="utf-8")
    print("Published family visa financial credibility explainer:",PATH)

if __name__ == "__main__":
    publish()

#!/usr/bin/env python3
"""Publish an original, source-cited special report on the 27 January 2027 ILR rules.

Runs after build_articles.py, which recreates generated story pages on every
scheduled refresh. Never relies on a fabricated interview or invented survey.
"""
import datetime as dt
from html import escape
import json
from pathlib import Path
from urllib.parse import urlsplit

try:
    from . import build_articles as news
    from .photo_enrich import FALLBACK_PHOTOS
except ImportError:
    import build_articles as news
    from photo_enrich import FALLBACK_PHOTOS

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
FILENAME = "earned-settlement-skilled-worker-ilr-27-january-2027.html"
PATH = "stories/" + FILENAME
URL = "https://www.uklivebrief.co.uk/" + PATH
TITLE = "UK ILR rules change on 27 January 2027: who keeps five years and why workers are concerned"
DESCRIPTION = ("The UK's 27 January 2027 Skilled Worker ILR changes bring a 10-year "
               "standard with five-year exceptions. What HC 791 says and why some workers object.")
DATE = "2026-12-12"
STATEMENT = "https://www.gov.uk/government/publications/statement-of-changes-to-the-immigration-rules-hc-791-10-december-2026"
RESPONSE = "https://www.gov.uk/government/consultations/earned-settlement/outcome/a-fairer-pathway-to-settlement-government-response-to-the-consultation"
CONSULTATION = "https://www.gov.uk/government/publications/earned-settlement-consultation-findings"
COMMITTEE = "https://publications.parliament.uk/pa/cm5902/cmselect/cmhaff/801/report.html"
COMMONS = "https://commonslibrary.parliament.uk/research-briefings/cbp-12309/"
WORKERS = "https://www.workrightscentre.org/publications/2026/earned-settlement-policy-flies-in-the-face-of-what-the-public-and-experts-say/"
COPYRIGHT = "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"


def anchor(url, label):
    if url not in (STATEMENT, RESPONSE, CONSULTATION, COMMITTEE, COMMONS, WORKERS, COPYRIGHT):
        raise ValueError("Unexpected source link")
    return '<a href="' + escape(url, quote=True) + '" target="_blank" rel="noopener noreferrer">' + escape(label) + '</a>'


def selected_photo(feed):
    photo = dict(FALLBACK_PHOTOS["Immigration"])
    for entry in feed.get("items", []):
        if (entry.get("image_url") == photo["image_url"] and
                entry.get("image_local", "").startswith("assets/news-photos/")):
            photo["image_local"] = entry["image_local"]
            break
    return photo


def art_src(photo, prefix):
    loc = str(photo.get("image_local") or "")
    if loc.startswith("assets/news-photos/") and loc.endswith(".webp"):
        return prefix + loc
    return str(photo["image_url"])


def feature_card(photo, prefix, category=False):
    image = escape(art_src(photo, prefix), quote=True)
    link = ("../" + PATH) if category else PATH
    return (
      '<section class="container ilr-feature" aria-labelledby="ilr-feature-heading">'
      '<a class="ilr-feature__photo" href="' + link + '">'
      '<img src="' + image + '" alt="Real photograph of a British passport; illustrative, not an image of an individual visa application" loading="lazy" decoding="async">'
      '</a>'
      '<div class="ilr-feature__copy">'
      '<span class="ilr-feature__kicker">IMMIGRATION / MAJOR SETTLEMENT UPDATE · 12 DECEMBER 2026</span>'
      '<h2 id="ilr-feature-heading"><a href="' + link + '">'
      'ILR changes on 27 January 2027: the 10-year rule, five-year exceptions and workers’ concerns'
      '</a></h2>'
      '<p>New Skilled Worker settlement rules have been published. Some existing care workers '
      'and other eligible groups retain a five-year route, while affected workers have '
      'raised concerns about changing expectations and family plans.</p>'
      '<p class="ilr-feature__credit">Illustrative photograph: '
      + escape(photo["image_credit"]) + ' · ' + escape(photo["image_license"]) +
      ' · <a href="' + escape(photo["image_source"], quote=True) +
      '" target="_blank" rel="noopener noreferrer">Photo source and licence</a></p>'
      '<a class="ilr-feature__read" href="' + link + '">READ THE FULL EXPLANATION ↗</a>'
      '</div></section>'
    )


def article_body(photo):
    photo_html = news.photo_html(photo)
    source1 = anchor(STATEMENT, "Home Office statement of changes HC 791")
    source2 = anchor(RESPONSE, "government response to the consultation")
    source3 = anchor(CONSULTATION, "Home Office consultation findings")
    source4 = anchor(COMMITTEE, "Parliament's Home Affairs Committee correspondence")
    source5 = anchor(WORKERS, "Work Rights Centre's published response")
    source6 = anchor(COMMONS, "House of Commons Library analysis")
    return (
      '<div class="container ilr-report">'
      '<nav class="story-breadcrumb" aria-label="Breadcrumb">'
      '<a href="../">Home</a><span>›</span>'
      '<a href="../categories/immigration.html">Immigration</a><span>›</span>ILR changes</nav>'
      '<header class="article-header">'
      '<div class="article-meta"><span>IMMIGRATION</span><span>PUBLISHED: 12 DECEMBER 2026</span>'
      '<span>RULE CHANGE: 27 JANUARY 2027</span></div>'
      '<p class="story-format">UK LIVE BRIEF / ORIGINAL SOURCE-LED REPORT</p>'
      '<h1>' + escape(TITLE) + '</h1>'
      '<p class="article-deck">The Home Office has laid a change to Skilled Worker settlement rules. '
      'While the standard pathway will lengthen to ten years, the five-year route has important '
      'exceptions. We examine the published rules and the documented concerns of migrant workers.</p>'
      '<div class="article-byline">UK Live Brief editorial desk · Published 12 December 2026 '
      '· Based on official rules, parliamentary material and attributed stakeholder responses</div>'
      '</header>'
      + photo_html +
      '<div class="ilr-report__body">'
      '<p class="ilr-report__notice"><strong>What is confirmed:</strong> The changes were laid on '
      '<strong>10 December 2026</strong> in HC 791. The Skilled Worker settlement provisions are '
      'scheduled to take effect on <strong>27 January 2027</strong>. '
      'They are not already in force as of this article’s publication. '
      'The wider Earned Settlement framework is being introduced in stages.</p>'
      '<h2>What changes on 27 January?</h2>'
      '<p>Under the first phase, the standard qualifying residence period for indefinite leave '
      'to remain (ILR) on the Skilled Worker route increases from five to ten years, '
      'unless a specific five-year provision applies. The important date concerns '
      '<strong>settlement applications under the amended Skilled Worker rules</strong>; '
      'it does not mean every migrant will automatically need ten years or that '
      'everyone’s visa expires in January.</p>'
      '<p>The changes are contained in ' + source1 + '. The government says its wider '
      'model should reflect a person’s contribution, conduct, integration and '
      'qualifying residence, instead of time in the country alone. This is set out in the '
      + source2 + '.</p>'
      '<h2>Who may still qualify after five years?</h2>'
      '<p>A five-year Skilled Worker settlement pathway remains for specified groups, '
      'subject to their individual eligibility and other requirements:</p>'
      '<ul>'
      '<li><strong>Higher-paid Skilled Workers:</strong> eligible applicants meeting '
      'the revised salary requirement of at least £50,271 as well as the applicable '
      'occupation going rate and other conditions.</li>'
      '<li><strong>Specified public-service professionals:</strong> qualifying workers '
      'whose five years are entirely in eligible health and education occupations '
      'listed in Table 3 of Appendix Skilled Occupations.</li>'
      '<li><strong>Protected existing care and certain health or education workers:</strong> '
      'specific transitional provisions for qualifying workers whose Skilled Worker '
      'permission includes an application made before 12 May 2025. '
      'The rules set occupation, sponsorship and salary tests. Relevant care workers '
      'may need to demonstrate earnings of at least £25,000 in the required period.</li>'
      '</ul>'
      '<p>These exceptions are <strong>not a blanket five-year guarantee</strong> for '
      'everyone already working in the UK. The exact occupation, permission history, '
      'salary evidence, period of work and application date matter. '
      'The ' + source6 + ' explains the care-worker protections and their limits.</p>'
      '<h2>A deadline that could matter to applicants</h2>'
      '<p>HC 791 introduces timing and refusal restrictions for many people using '
      'the five-year exceptions. A <strong>28-day application window</strong> '
      'after completing five qualifying years can apply, with a separate provision '
      'linked to permission held on 27 January 2027. '
      'An unsuccessful application made from that date may prevent another attempt '
      'on that five-year basis. Some fully qualifying Table 3 public-service workers '
      'have different treatment.</p>'
      '<p>This is an area where a person should check the operative rules and obtain '
      'regulated immigration advice before relying on a calculated deadline. '
      'It would be misleading to assume every applicant has the same 28-day window.</p>'
      '<h2>Why are some workers unhappy?</h2>'
      '<p>The central concern raised by some affected migrants is the possibility '
      'of a longer period on temporary immigration status after making financial '
      'and family plans around the previous route. A longer period before ILR can '
      'mean further sponsorship uncertainty and the prospect of more visa renewals. '
      'These are reported concerns, not proof that every migrant worker opposes '
      'the reform.</p>'
      '<p>The ' + source3 + ' record <strong>204,667 consultation responses</strong>, '
      'including <strong>202,241 individuals</strong> and 2,426 organisations. '
      'The government reported that 73% of individual respondents were current visa holders. '
      'Because the consultation was open and self-selecting, those responses '
      'are not a representative survey of all workers or the British population.</p>'
      '<p>The ' + source5 + ' criticised the treatment of some existing '
      'migrants and highlighted uncertainty about long-term security. '
      'Parliament’s Home Affairs Committee raised concerns that uncertainty '
      'over settlement had left people unable to make major life decisions; '
      'it also sought clarity for children and families. '
      'Those concerns appear in ' + source4 + '.</p>'
      '<p>Some care-sector organisations previously warned that longer settlement '
      'periods could make retention more difficult. They argued that overseas '
      'workers were recruited to help fill shortages and should have predictable '
      'settlement arrangements. The government subsequently retained a targeted '
      'five-year route for eligible existing care workers rather than adopting '
      'the originally proposed 15-year default for medium-skilled roles.</p>'
      '<h2>How does the government explain its approach?</h2>'
      '<p>The Home Office argues that permanent settlement should recognise '
      'contribution and compliance. It says the exceptions seek to acknowledge '
      'critical public services, high earnings and the particular circumstances '
      'of existing overseas care workers. The final framework also changes the '
      'original proposals, including dropping the suggested 15-year route '
      'for below-degree-level workers. Critics argue that protections do not '
      'fully address the position of all people already on a five-year expectation.</p>'
      '<h2>What should workers check now?</h2>'
      '<ol>'
      '<li>Identify the immigration route and occupation codes covering the qualifying period.</li>'
      '<li>Check whether the five-year exception applies to the precise job, '
      'salary, sponsor and permission history.</li>'
      '<li>Check the date five qualifying years are completed and any applicable '
      'submission deadline or transitional provision.</li>'
      '<li>Read the Home Office documents directly; do not treat an announced future '
      'change as though it applied to every visa category already.</li>'
      '</ol>'
      '<p>Applicants whose circumstances are complex should seek advice from a '
      'regulated UK immigration adviser or solicitor. This article is general news '
      'reporting, not a personal ILR eligibility decision.</p>'
      '<h2>Sources and verification</h2>'
      '<p>' + source1 + ' (published 10 December 2026); ' + source2 +
      ' (published 2 November 2026); ' + source3 + '; ' + source6 + '; '
      + source4 + '; and the attributed views of the ' + source5 + '.</p>'
      '<p class="ilr-report__licence">Contains public sector information licensed under the '
      + anchor(COPYRIGHT, 'Open Government Licence v3.0') +
      ', except where otherwise stated. Private publishers’ and organisations’ '
      'views are paraphrased and attributed rather than reproduced as full articles.</p>'
      '<p class="ilr-report__correction">Information checked as of 12 December 2026. '
      'If you identify a factual correction, contact the '
      '<a href="../contact.html">UK Live Brief newsroom</a>.</p>'
      '</div></div>'
    )


def make_article(photo):
    schema = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": TITLE,
        "description": DESCRIPTION,
        "datePublished": DATE,
        "dateModified": DATE,
        "inLanguage": "en-GB",
        "mainEntityOfPage": URL,
        "author": {"@type": "Organization", "name": "UK Live Brief"},
        "publisher": {"@type": "Organization", "name": "UK Live Brief",
                      "url": "https://www.uklivebrief.co.uk/"},
        "isBasedOn": [STATEMENT, RESPONSE, CONSULTATION, COMMONS, COMMITTEE, WORKERS],
    }
    return news.template(TITLE, DESCRIPTION, article_body(photo), canonical=URL,
                         social_image=photo["image_url"], article_schema=schema)


def inject_once(path, target, content):
    raw = path.read_text(encoding="utf-8")
    if target not in raw:
        raise ValueError("Cannot find article promotion position in " + str(path))
    if "class=\"container ilr-feature\"" in raw:
        raise ValueError("ILR feature already installed; regenerate from a clean build")
    path.write_text(raw.replace(target, content + "\n" + target, 1), encoding="utf-8")


def publish(site=SITE):
    feed_path = site / "data" / "news.json"
    data = json.loads(feed_path.read_text(encoding="utf-8"))
    photo = selected_photo(data)
    story = site / PATH
    story.parent.mkdir(parents=True, exist_ok=True)
    story.write_text(make_article(photo), encoding="utf-8")

    inject_once(site / "index.html",
                '<section class="container coverage" id="latest"',
                feature_card(photo, prefix="", category=False))
    for section in ("immigration", "rule-changes"):
        category_page = site / "categories" / (section + ".html")
        inject_once(category_page, '<section class="container category-results"',
                    feature_card(photo, prefix="../", category=True))

    # This original report joins the existing source-led news feed and search index.
    news_row = {
        "title": TITLE, "category": "Immigration", "source": "UK Live Brief",
        "url": STATEMENT, "article_path": PATH,
        "published_at": DATE + "T00:00:00Z",
        "abstract": DESCRIPTION, "brief": DESCRIPTION,
        "editorial_ready": True, "kind": "Original source-led analysis",
        "image_label": "Illustrative photograph — not an image of this news event",
        **photo
    }
    data["items"] = [news_row] + [row for row in data.get("items", [])
                                  if row.get("article_path") != PATH]
    feed_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                         encoding="utf-8")
    sitemap = site / "sitemap.xml"
    xml = sitemap.read_text(encoding="utf-8")
    if URL not in xml:
        if "</urlset>" not in xml:
            raise ValueError("Invalid news sitemap")
        xml = xml.replace("</urlset>",
                          "<url><loc>" + escape(URL) + "</loc></url>\n</urlset>", 1)
        sitemap.write_text(xml, encoding="utf-8")
    print("Original ILR report published:", PATH,
          "| inserted on front page, immigration and rule changes")


if __name__ == "__main__":
    publish()

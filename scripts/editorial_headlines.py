"""Consequence-first, evidence-checked headlines for UK Live Brief.

Editorial rule: lead with the actual cost, risk, deadline, disruption or
accountability where supported. Never invent a negative angle, imply a planned
policy is law, or present a source's title as our own reporting. Neutral notices
remain factual. The reviewed mapping is tied to an exact article path, original
source URL and original title; changed source material needs fresh editorial review.
This runs after all article generators and before RSS/news sitemap construction.
"""
from datetime import date
from html import escape, unescape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
REVIEW=ROOT/"scripts"/"reviewed_headlines.json"
LOCAL_HOSTS={"uklivebrief.co.uk","www.uklivebrief.co.uk"}
NEWS_TYPES={"NewsArticle","Article","OpinionNewsArticle"}
PATH=re.compile(r"stories/[a-z0-9-]+\.html\Z")
ANCHOR=re.compile(r'(<a\b[^>]*?\bhref\s*=\s*(["\'])(.*?)\2[^>]*>)(.*?)(</a\s*>)',re.I|re.S)
HEADING=re.compile(r'(<h[1-6]\b[^>]*>)([^<]*)(</h[1-6]\s*>)',re.I)
SCHEMA=re.compile(r'(<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script\s*>)',re.I|re.S)

def normal(s):
    return " ".join(unescape(str(s)).split()).casefold()

def local_path(href):
    try:
        u=urlsplit(unescape(href))
        if u.scheme and (u.scheme!="https" or u.hostname not in LOCAL_HOSTS):
            return ""
        if u.netloc and u.hostname not in LOCAL_HOSTS:
            return ""
        path=u.path.lstrip("./")
        return path if PATH.fullmatch(path) else ""
    except ValueError:
        return ""

def safety_headline(row):
    """Use only a risk explicitly present in the official safety notice."""
    title=row.get("title","")
    summary=row.get("abstract","")
    u=urlsplit(row.get("url",""))
    if u.hostname not in ("gov.uk","www.gov.uk") or not isinstance(summary,str):
        return None
    if not re.match(r"^Product (?:Recall|Safety Report): ",title):
        return None
    m=re.search(r"\bpresenting (?:a |an )?(serious chemical risk|chemical risk|microbiological risk|serious risk of fire|risk of fire|risk of serious injuries|risk of injuries)\b",summary,re.I)
    if not m:
        return None
    suffix=" — "+m.group(1).lower()
    return None if title.casefold().endswith(suffix.casefold()) else title+suffix

def traffic_headline(row):
    """Do not infer an actual road closure from generic roadworks."""
    title=row.get("title","")
    summary=row.get("abstract","")
    if row.get("kind")!="London road disruption" or not title.startswith("London traffic: ") or not isinstance(summary,str):
        return None
    if " — " not in title:
        return None
    # Preserve the route, road, postcode and incident descriptor for search.
    location,incident=title.removeprefix("London traffic: ").rsplit(" — ",1)
    if not location or not incident:
        return None
    return "London traffic alert: "+location+" — "+incident.lower()

def revised_title(row,review):
    title=row.get("title","")
    key=row.get("article_path","")
    record=review.get(key)
    if record:
        if title==record["old"] and str(row.get("url","")).rstrip("/")==record["source"].rstrip("/"):
            return record["new"]
        # Never reuse a manually approved angle for changed source material.
        return None
    return safety_headline(row) or traffic_headline(row)

def rewrite_article(html,title):
    """Keep publication date, URLs, body, images and source citations untouched."""
    escaped=escape(title,quote=True)
    html=re.sub(r'(<h1\b[^>]*>).*?(</h1\s*>)',lambda m:m[1]+escaped+m[2],html,count=1,flags=re.I|re.S)
    html=re.sub(r'(<title\b[^>]*>).*?(</title\s*>)',lambda m:m[1]+escaped+" | UK Live Brief"+m[2],html,count=1,flags=re.I|re.S)
    html=re.sub(r'(<meta\b[^>]*(?:property|name)=["\'](?:og:title|twitter:title)["\'][^>]*?content=["\'])(.*?)(["\'][^>]*>)',lambda m:m[1]+escaped+m[3],html,flags=re.I|re.S)
    def schema(m):
        try:
            data=json.loads(m[2])
            if not isinstance(data,dict) or data.get("@type") not in NEWS_TYPES or "headline" not in data:
                return m[0]
            data["headline"]=title
            return m[1]+json.dumps(data,ensure_ascii=True,separators=(",",":")).replace("<","\\u003c")+m[3]
        except (ValueError,TypeError):
            return m[0]
    return SCHEMA.sub(schema,html)

def rewrite_links(html,changes):
    # Exact title matches preserve navigation, read-more links and external citations.
    def anchor(m):
        path=local_path(m[3])
        if not path or path not in changes:
            return m[0]
        old,new=changes[path]
        before=normal(m[4])
        if before in {normal(old),normal(old.removeprefix("Editorial: "))}:
            return m[1]+escape(new,quote=True)+m[5]
        return m[0]
    html=ANCHOR.sub(anchor,html)
    # Custom lead/category headings may deliberately use a shorter headline.
    # Update only a heading containing one local story link, never a body CTA.
    linked_heading=re.compile(r"(<h[1-6]\b[^>]*>)(\s*<a\b[^>]*>.*?</a\s*>\s*)(</h[1-6]\s*>)",re.I|re.S)
    def linked(m):
        link=ANCHOR.fullmatch(m[2].strip())
        path=local_path(link[3]) if link else ""
        if path not in changes:
            return m[0]
        return m[1]+link[1]+escape(changes[path][1],quote=True)+link[5]+m[3]
    html=linked_heading.sub(linked,html)
    # Some front-page or category headings are plain text rather than links.
    by_title={normal(old):new for old,new in changes.values()}
    def heading(m):
        new=by_title.get(normal(m[2]))
        return m[1]+escape(new,quote=True)+m[3] if new else m[0]
    return HEADING.sub(heading,html)

def publish(site=SITE, review_path=REVIEW):
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    approved=json.loads(review_path.read_text(encoding="utf-8"))
    review={r["path"]:r for r in approved}
    changes={}
    reviewed=0
    for row in data.get("items",[]):
        path=row.get("article_path","")
        old=row.get("title")
        if not isinstance(path,str) or not PATH.fullmatch(path) or not (site/path).is_file() or not isinstance(old,str):
            continue
        reviewed+=1
        new=revised_title(row,review)
        if not new or new==old:
            continue
        changes[path]=(old,new)
        row["title"]=new
    # Rebuild only headline presentation, never story body/source or timestamps.
    for file in site.rglob("*.html"):
        original=file.read_text(encoding="utf-8")
        path=file.relative_to(site).as_posix()
        result=rewrite_links(original,changes)
        if path in changes:
            result=rewrite_article(result,changes[path][1])
        if result!=original:
            file.write_text(result,encoding="utf-8")
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Editorial headline review: {reviewed} article/notice rows checked; {len(changes)} titles updated; URLs, publication dates and sources retained.")

if __name__=="__main__":
    publish()

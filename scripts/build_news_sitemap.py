#!/usr/bin/env python3
"""Google News discovery sitemap for genuinely original, recent UK Live Brief reporting.

Use the *publication* date of our own reports; never rewrite dates or
present source-published briefs as fresh UK Live Brief reporting.
Search inclusion, Google News placement and traffic are not guaranteed.
"""
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

SITE = Path(__file__).resolve().parents[1] / "site"
HOST = "https://www.uklivebrief.co.uk/"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
NEWS_NS = "http://www.google.com/schemas/sitemap-news/0.9"
ET.register_namespace("", SITEMAP_NS)
ET.register_namespace("news", NEWS_NS)
VALID_STORY = re.compile(r"stories/[a-z0-9-]+\.html\Z")


def latest_originals(site, now):
    """Current and previous UTC calendar day only; no invented publication times."""
    feed = site / "data" / "news.json"
    if not feed.is_file():
        return []
    data = json.loads(feed.read_text(encoding="utf-8"))
    originals = []
    seen = set()
    for article in data.get("items", []):
        if not isinstance(article, dict):
            continue
        if (article.get("source") != "UK Live Brief"
                or article.get("editorial_ready") is not True):
            continue
        path, title = article.get("article_path"), article.get("title")
        if (not isinstance(path, str) or not VALID_STORY.fullmatch(path)
                or not isinstance(title, str) or not title.strip()
                or path in seen or not (site / path).is_file()):
            continue
        raw_date = str(article.get("published_at", ""))[:10]
        try:
            publication_day = datetime.strptime(raw_date, "%Y-%m-%d").date()
        except ValueError:
            continue
        age = (now.date() - publication_day).days
        if not (0 <= age <= 1):
            continue
        seen.add(path)
        originals.append((HOST + path, title.strip(), publication_day.isoformat()))
    return originals


def render(site=SITE, now=None):
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    now = now.astimezone(timezone.utc)
    root = ET.Element(f"{{{SITEMAP_NS}}}urlset")
    for url, title, published in latest_originals(site, now):
        record = ET.SubElement(root, f"{{{SITEMAP_NS}}}url")
        ET.SubElement(record, f"{{{SITEMAP_NS}}}loc").text = url
        news = ET.SubElement(record, f"{{{NEWS_NS}}}news")
        publication = ET.SubElement(news, f"{{{NEWS_NS}}}publication")
        ET.SubElement(publication, f"{{{NEWS_NS}}}name").text = "UK Live Brief"
        ET.SubElement(publication, f"{{{NEWS_NS}}}language").text = "en"
        ET.SubElement(news, f"{{{NEWS_NS}}}publication_date").text = published
        ET.SubElement(news, f"{{{NEWS_NS}}}title").text = title
    ET.indent(root, space="  ")
    result = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    (site / "news-sitemap.xml").write_bytes(result + b"\n")
    print("Google News sitemap updated:", len(root), "recent original stories")


if __name__ == "__main__":
    render()

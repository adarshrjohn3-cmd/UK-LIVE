#!/usr/bin/env python3
"""Official parliamentary source desk. No automatic reporting or social posts."""
from __future__ import annotations

import datetime as dt
from email.utils import parsedate_to_datetime
from html import escape
import json
from pathlib import Path
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UTC = dt.timezone.utc
SITE = Path(__file__).resolve().parents[1] / "site"
LICENCE = "https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/"
FEEDS = {
    "Written ministerial statements": "https://api.parliament.uk/written-answers/written-statements.rss",
    "Written parliamentary answers": "https://api.parliament.uk/written-answers/answers.rss",
    "Public bill updates": "https://bills.parliament.uk/rss/publicbills.rss",
}
ALLOWED_PATHS = {
    "Written ministerial statements": ("questions-statements.parliament.uk", r"/written-statements/detail/\d{4}-\d{2}-\d{2}/[A-Za-z0-9]+"),
    "Written parliamentary answers": ("questions-statements.parliament.uk", r"/written-questions/detail/\d{4}-\d{2}-\d{2}/[A-Za-z0-9]+"),
    "Public bill updates": ("bills.parliament.uk", r"/bills/\d+"),
}
LIMITS = {"Written ministerial statements": 12, "Written parliamentary answers": 12, "Public bill updates": 8}
NOTES = {
    "Written ministerial statements": "Ministerial statement; check the official text and implementation status.",
    "Written parliamentary answers": "Ministerial response to a parliamentary question; not a new law or independent verification of every claim.",
    "Public bill updates": "Bill record updated; this does not mean the bill has passed or entered into force.",
}
PRIORITY = re.compile(r"immigra|visa|asylum|settlement|health|social.?care|nhs|pension|benefit|universal.?credit|tax|budget|econom|employment|housing|cyber|security|public.?service|transport|education|energy|police", re.I)
START = "<!-- UKLB-PARLIAMENT-DESK-START -->"
END = "<!-- UKLB-PARLIAMENT-DESK-END -->"


def stamp(value):
    try:
        if not value:
            return None
        try:
            result = dt.datetime.fromisoformat(value.replace("Z","+00:00"))
        except ValueError:
            result = parsedate_to_datetime(value)
        if result.tzinfo is None:
            result = result.replace(tzinfo=UTC)
        return result.astimezone(UTC)
    except (TypeError, ValueError, OverflowError):
        return None


def allowed_link(kind, link):
    try:
        parsed = urllib.parse.urlsplit(link)
        host, pattern = ALLOWED_PATHS[kind]
        return (parsed.scheme == "https" and parsed.netloc == host and
                not parsed.query and not parsed.fragment and
                re.fullmatch(pattern, parsed.path) is not None)
    except ValueError:
        return False


def read_items(stream, kind, now):
    """Read at most 400 recent entries. The all-answers RSS can be several MB."""
    result = []
    observed = 0
    for event, element in ET.iterparse(stream, events=("end",)):
        if element.tag != "item":
            continue
        observed += 1
        raw_title = element.findtext("title") or ""
        title = " ".join(raw_title.split())[:210]
        link = (element.findtext("link") or "").strip()
        when = stamp(element.findtext("pubDate") or element.findtext("{http://www.w3.org/2005/Atom}updated"))
        if (title and allowed_link(kind, link) and when and
                now - dt.timedelta(days=14) <= when <= now):
            result.append({
                "title": title, "url": link, "source": "UK Parliament",
                "kind": kind, "published_at": when.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "note": NOTES[kind],
            })
        element.clear()
        if observed >= 400:
            break
    # Prioritise UKLB's public-interest subject areas for the short desk.
    # Chronological order is retained within each priority group.
    result.sort(key=lambda row: (bool(PRIORITY.search(row["title"])), row["published_at"]), reverse=True)
    seen_urls, seen_titles = set(), set()
    unique = []
    for row in result:
        key = (" ".join(re.findall(r"[a-z0-9]+", row["title"].casefold())), row["published_at"][:10])
        if row["url"] in seen_urls or key in seen_titles:
            continue
        seen_urls.add(row["url"])
        seen_titles.add(key)
        unique.append(row)
        if len(unique) >= LIMITS[kind]:
            break
    return unique


def collect(now=None, opener=urllib.request.urlopen):
    now = now or dt.datetime.now(UTC)
    items, status = [], {}
    for kind, url in FEEDS.items():
        try:
            request = urllib.request.Request(url, headers={
                "User-Agent": "UK-Live-Brief/1.0 parliamentary source desk",
                "Accept": "application/rss+xml,application/xml,text/xml",
            })
            with opener(request, timeout=20) as response:
                # Reject a redirect to an unrelated provider.
                if urllib.parse.urlsplit(response.geturl()).netloc != urllib.parse.urlsplit(url).netloc:
                    raise ValueError("Unexpected feed host")
                rows = read_items(response, kind, now)
            items.extend(rows)
            status[kind] = {"status": "ok", "count": len(rows), "feed": url}
            print("Parliament:", kind, len(rows))
        except Exception as exc:
            status[kind] = {"status": "unavailable", "count": 0, "feed": url}
            print("Parliament source unavailable:", kind, type(exc).__name__)
    return {"checked_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "sources": status,
            "items": sorted(items, key=lambda row: row["published_at"], reverse=True),
            "licence": LICENCE,
            "editorial_status": "Source notices only; independent reporting and images require editorial review."}


def render(data):
    esc = lambda value: escape(str(value), quote=True)
    checked = stamp(data["checked_at"])
    date = checked.strftime("%d %B %Y, %H:%M UTC") if checked else "Unavailable"
    html = [START, '<section class="container source-index" id="parliament-source-desk" aria-label="UK Parliament source desk">',
            '<span class="section-kicker">POLITICS / PRIMARY SOURCES</span><h2>UK Parliament source desk</h2>',
            '<p>Latest official parliamentary notices, not independently reported news. A question, statement or bill update is not necessarily a change in law. Checked '+esc(date)+'.</p>',
            '<p><a href="https://www.parliament.uk/news/">Parliament news</a> · <a href="https://hansard.parliament.uk/">Hansard debates</a> · <a href="https://www.parliamentlive.tv/">Live proceedings</a> · <a href="https://committees.parliament.uk/">Committee news</a></p>']
    for kind in FEEDS:
        html.append('<h3>'+esc(kind)+'</h3>')
        rows = [x for x in data["items"] if x["kind"] == kind and allowed_link(kind,x["url"])]
        if data["sources"][kind]["status"] != "ok":
            html.append('<p>Feed temporarily unavailable. Check the official source directly.</p>')
        elif not rows:
            html.append('<p>No eligible new source notices in the last 14 days.</p>')
        for row in rows:
            when = stamp(row["published_at"])
            date_label = when.strftime("%d %B %Y") if when else "Date unavailable"
            link = esc(row["url"])
            html.append('<article class="source-index__item"><div class="source-index__story"><small>UK Parliament · '+esc(date_label)+'</small><h3><a href="'+link+'" target="_blank" rel="noopener noreferrer">'+esc(row["title"])+'</a></h3><p>'+esc(row["note"])+'</p></div><a class="source-index__open" href="'+link+'" target="_blank" rel="noopener noreferrer">ORIGINAL SOURCE ↗</a></article>')
    html.append('<p>Source: UK Parliament. Parliamentary information reused under the <a href="'+LICENCE+'">Open Parliament Licence</a>. No Parliamentary photographs or footage are reproduced here.</p></section>'+END)
    return "\n".join(html)


def publish(data, site=SITE):
    directory = site / "data"
    directory.mkdir(parents=True, exist_ok=True)
    category = site / "categories" / "politics.html"
    page = category.read_text(encoding="utf-8")
    page = re.sub(re.escape(START)+r".*?"+re.escape(END), "", page, flags=re.S)
    # Insert after the existing reporting and source listings, before the footer.
    if page.count("</main>") != 1:
        raise ValueError("Politics page main boundary changed")
    page = page.replace("</main>", render(data)+"\n</main>", 1)
    (directory / "parliament.json").write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    category.write_text(page, encoding="utf-8")
    print("Parliament source desk:", len(data["items"]), "notices")


if __name__ == "__main__":
    publish(collect())

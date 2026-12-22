"""Refresh the front-page hero from the final published news feed."""
import json
import re
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
try:
    from . import build_articles as news
except ImportError:
    import build_articles as news

SITE=Path(__file__).resolve().parents[1]/"site"

def latest_report(rows, site, now=None):
    now=now or datetime.now(timezone.utc)
    candidates=[]
    for row in rows:
        path=row.get("article_path","")
        if row.get("editorial_ready") is not True or row.get("category")=="Traffic" or row.get("opinion") is True or not news.allowed_front_source(row.get("url")):
            continue
        if not re.fullmatch(r"stories/[a-z0-9-]+\.html",path) or not (site/path).is_file():
            continue
        if re.match(r"^(Guidance:|Policy paper:|Form:|Collection:|Register of licensed sponsors|Immigration Rules$|HMRC manuals$)",str(row.get("title","")),re.I):
            continue
        try:
            published=datetime.fromisoformat(row["published_at"].replace("Z","+00:00"))
            if published.tzinfo is None or published>now:
                continue
        except (KeyError,TypeError,ValueError):
            continue
        candidates.append((published,row))
    return max(candidates,key=lambda item:item[0])[1] if candidates else None

def refresh(site=SITE, now=None):
    feed=json.loads((site/"data/news.json").read_text(encoding="utf-8"))
    lead=latest_report(feed.get("items",[]),site,now)
    if not lead:
        print("No verified dated article available to replace homepage lead")
        return
    e=lambda s:escape(str(s or ""),quote=True)
    path=e(lead["article_path"])
    label=e(lead.get("category","UK News").upper())
    title=e(lead["title"])
    date=e(news.date_label(lead["published_at"]).upper())
    summary=e(lead.get("abstract") or lead.get("brief") or "")
    original=lead.get("image_url","")
    source=lead.get("image_source","")
    if news.approved_custody_photo(lead) and (site/news.CUSTODY_PHOTO_PATH).is_file():
        photo=news.CUSTODY_PHOTO_PATH
        credit="Official custody photograph: Wiltshire Police — used with permission."
        alt=e(lead.get("image_alt"))
    elif (urlsplit(original).scheme=="https" and urlsplit(original).hostname in ("upload.wikimedia.org","thumb.wikimedia.org")
            and urlsplit(source).scheme=="https" and urlsplit(source).hostname=="commons.wikimedia.org" and lead.get("image_license")):
        local=lead.get("image_local","")
        photo=local if re.fullmatch(r"assets/news-photos/[0-9a-f]{16}\.webp",local) and (site/local).is_file() else original
        credit='Illustrative photograph · '+e(lead.get("image_credit"))+' · '+e(lead["image_license"])+' · <a href="'+e(source)+'" rel="noopener noreferrer" target="_blank">Image credit ↗</a>'
        alt=e(lead.get("image_alt") or "Illustrative photograph")
    else:
        photo="assets/editorial/"+news.editorial_illustration(lead)+".svg"
        alt="Editorial illustration, not event photography"
        credit="Editorial illustration · not a photograph of the event"
    published_label="PUBLISHED" if lead.get("source")=="UK Live Brief" else "SOURCE PUBLISHED"
    html=('<article class="lead-story lead-story--photo" id="lead-story">'
          '<div class="lead-story__top"><span class="source-chip"><span class="live-dot" aria-hidden="true"></span> LATEST REPORT</span>'
          '<span class="lead-story__date" id="lead-date">'+published_label+' '+date+'</span></div>'
          '<div class="lead-story__art" id="lead-story-art" aria-hidden="true"><img src="'+e(photo)+'" alt="'+alt+'" decoding="async" fetchpriority="high"></div>'
          '<div class="lead-story__content"><span class="lead-story__tag" id="lead-kind">'+label+'</span>'
          '<h2 id="lead-title"><a href="'+path+'">'+title+'</a></h2><p id="lead-summary">'+summary+'</p>'
          '<a id="lead-link" href="'+path+'">READ THE NEWS BRIEF <span aria-hidden="true">↗</span></a>'
          '<div id="lead-photo-credit" class="lead-photo-credit">'+credit+'</div></div></article>')
    home=site/"index.html"
    old=home.read_text(encoding="utf-8")
    updated,count=re.subn(r'<article\b[^>]*\bid="lead-story"[^>]*>.*?</article>',lambda _:html,old,count=1,flags=re.S)
    if count!=1:
        raise RuntimeError("Could not locate homepage lead")
    home.write_text(updated,encoding="utf-8")
    print("Latest-news homepage lead:",lead["article_path"],lead["published_at"])

if __name__=="__main__":
    refresh()

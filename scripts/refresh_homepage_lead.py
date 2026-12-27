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

def verify_publication(site=SITE):
    """Fail the deployment before export if any publisher or photo fails rights checks."""
    path=site/"data/news.json"
    data=json.loads(path.read_text(encoding="utf-8"))
    counts={"registered_photo_records":0,"direct_permission_records":0,"original_ai_illustrations":0,"no_photo_records":0}
    for row in data.get("items",[]):
        if news.restricted_publisher(row):
            raise RuntimeError("Restricted publisher in release: "+str(row.get("source")))
        if news.approved_custody_photo(row):
            if not (site/news.CUSTODY_PHOTO_PATH).is_file():
                raise RuntimeError("Permission-scoped photo absent")
            counts["direct_permission_records"]+=1
        elif news.approved_family_ai(row):
            if not (site/news.FAMILY_AI_PATH).is_file():
                raise RuntimeError("Approved family visa illustration absent")
            counts["original_ai_illustrations"]+=1
        elif (row.get("opinion") is True and row.get("image_local")=="assets/editorial/chief-editor-ilr-the-one-pound-trap-20261221.webp"
              and row.get("image_license")=="Original AI-generated editorial illustration" and (site/row["image_local"]).is_file()):
            counts["original_ai_illustrations"]+=1
        elif not row.get("image_url") and not row.get("image_local"):
            counts["no_photo_records"]+=1
        elif news.is_reviewed_photo(row):
            if row.get("image_local") and not (site/row["image_local"]).is_file():
                raise RuntimeError("Cached image missing: "+row["image_local"])
            counts["registered_photo_records"]+=1
        else:
            raise RuntimeError("Unreviewed image, licence mismatch or stale cache reference: "+str(row.get("title")))
    # No legacy Film-News or Filmoria records are allowed to survive a refresh.
    data["entertainment_enabled"]=any(r.get("category")=="Entertainment" for r in data.get("items",[]))
    data["rights_audit"]={"status":"passed","photo_register_review":"2026-12-22","restricted_feeds":"paused",**counts}
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Publication rights check passed:",counts)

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
    lead=news.display_photo(lead)
    original=lead.get("image_url","")
    source=lead.get("image_source","")
    if news.approved_custody_photo(lead) and (site/news.CUSTODY_PHOTO_PATH).is_file():
        photo=news.CUSTODY_PHOTO_PATH
        credit="Official custody photograph: Wiltshire Police — used with permission."
        alt=e(lead.get("image_alt"))
    elif news.approved_family_ai(lead) and (site/news.FAMILY_AI_PATH).is_file():
        photo=news.FAMILY_AI_PATH
        credit=news.photo_credit_markup(lead)
        alt=e(lead.get("image_alt"))
    elif (urlsplit(original).scheme=="https" and urlsplit(original).hostname in ("upload.wikimedia.org","thumb.wikimedia.org")
            and urlsplit(source).scheme=="https" and urlsplit(source).hostname=="commons.wikimedia.org" and lead.get("image_license")):
        local=lead.get("image_local","")
        photo=local if re.fullmatch(r"assets/news-photos/[0-9a-f]{16}\.webp",local) and (site/local).is_file() else original
        credit=news.photo_credit_markup(lead)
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
    verify_publication()
    refresh()

#!/usr/bin/env python3
"""Enrich published news with attribution-checked Wikimedia Commons illustrations.

Uses a small number of photo searches by category, not bulk image scraping.
If no appropriately licensed photo is found, no photograph is misrepresented.
"""
import datetime as dt
import hashlib
import html
import json
import os
from pathlib import Path
import re
import urllib.parse
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/"site"/"data"/"news.json"
CACHE=ROOT/".cache"/"photo-bank.json"
CATEGORIES={
 "Immigration":"British passport",
 "Business":"small business UK shopfront",
 "UK News":"Houses of Parliament London",
 "Rule Changes":"Palace Westminster",
 "Entertainment":"cinema interior",
 "Traffic":"London traffic bus",
}
GOOD_PREFIX=("CC BY ","CC BY-SA ","CC0","Public domain")
def tidy(s):
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]*>"," ",str(s or "")))).strip()[:90]
def val(meta,key):
    v=meta.get(key,{})
    return v.get("value","") if isinstance(v,dict) else str(v or "")
def fetch_photos(cat,term):
    params={
      "action":"query","generator":"search","gsrsearch":term,
      "gsrnamespace":6,"gsrlimit":14,"prop":"imageinfo",
      "iiprop":"url|mime|extmetadata","iiurlwidth":800,"format":"json",
      "formatversion":"2"}
    url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(params)
    req=urllib.request.Request(url,headers={
     "User-Agent":"UKLiveBrief/1.0 (https://www.uklivebrief.co.uk/; licensed news images)",
     "Accept":"application/json"})
    with urllib.request.urlopen(req,timeout=18) as res:
        payload=json.loads(res.read(1_500_000))
    picks=[]
    for page in payload.get("query",{}).get("pages",[]):
        infos=page.get("imageinfo",[])
        if not infos:continue
        i=infos[0];meta=i.get("extmetadata") or {}
        lic=tidy(val(meta,"LicenseShortName"))
        licence_url=val(meta,"LicenseUrl")
        if not lic.startswith(GOOD_PREFIX):continue
        if any(bad in lic.lower() for bad in ("noncommercial","-nc","-nd")):continue
        if lic.lower().startswith("cc") and not (
          licence_url.startswith("https://creativecommons.org/licenses/by/") or
          licence_url.startswith("https://creativecommons.org/licenses/by-sa/") or
          licence_url.startswith("http://creativecommons.org/licenses/by/") or
          licence_url.startswith("http://creativecommons.org/licenses/by-sa/") or
          licence_url.startswith("https://creativecommons.org/publicdomain/zero/") or
          lic.lower().startswith("cc0")):continue
        if not str(i.get("mime","")).startswith("image/"):continue
        if not any(str(i.get("mime",""))==v for v in ("image/jpeg","image/png","image/webp")):continue
        title=page.get("title","")
        if any(word in title.lower() for word in ("logo","vector","map","diagram","icon","screenshot","poster","drawing")):continue
        image=i.get("thumburl") or i.get("url") or ""
        u=urllib.parse.urlparse(image)
        if u.scheme!="https" or u.hostname!="upload.wikimedia.org":continue
        src=i.get("descriptionurl") or ""
        if not src.startswith("https://commons.wikimedia.org/wiki/File:"):continue
        # A vague fallback cannot satisfy attribution where a creator is named.
        # Omit images without a recoverable credited creator or supplied credit line.
        artist=tidy(val(meta,"Artist")) or tidy(val(meta,"Credit"))
        if not artist:continue
        picks.append({
           "image_url":image,
           "image_alt":"Illustrative photograph: "+tidy(title.removeprefix("File:")),
           "image_credit":artist,
           "image_license":lic,
           "image_license_url":licence_url,
           "image_source":src,
           "image_label":"Illustrative image — not a photograph of this specific news event"})
        if len(picks)>=4:break
    return picks
def main():
    feed=json.loads(DEST.read_text())
    old={}
    if CACHE.exists():
        try:
            old=json.loads(CACHE.read_text())
            stamp=dt.datetime.fromisoformat(old.get("checked_at","").replace("Z","+00:00"))
            if (dt.datetime.now(dt.timezone.utc)-stamp).total_seconds()>86400:old={}
        except (ValueError,TypeError):old={}
    bank=old.get("photos",{}) if isinstance(old,dict) else {}
    warnings=[]
    for category,term in CATEGORIES.items():
        if bank.get(category):continue
        try:
            pictures=fetch_photos(category,term)
            if pictures:bank[category]=pictures
            else:warnings.append(category+": no licence-verified image available")
        except Exception as e:
            warnings.append(category+": image provider unavailable ("+type(e).__name__+")")
    for entry in feed.get("items",[]):
        cat=entry.get("category")
        pictures=bank.get(cat) or []
        if not pictures:continue
        key=hashlib.sha256((entry.get("title") or "").encode()).hexdigest()
        # Reserve most covers for original, clearly labelled editorial artwork.
        # Only one in four receives a licensed Commons photograph; every
        # remaining story has a topic-matched local illustration fallback.
        if int(key[:2],16)%4 != 0:continue
        photo=pictures[int(key[2:10],16)%len(pictures)]
        entry.update(photo)
    feed["images_note"]="Most stories use clearly labelled AI-created conceptual illustrations. Where a licensed Commons photo is used, its creator, licence and original page are linked."
    feed["image_warnings"]=warnings
    DEST.write_text(json.dumps(feed,ensure_ascii=False,indent=2)+"\n")
    if bank:
        CACHE.parent.mkdir(parents=True,exist_ok=True)
        CACHE.write_text(json.dumps({"checked_at":dt.datetime.now(dt.timezone.utc).isoformat(),
            "photos":bank},ensure_ascii=False,indent=2)+"\n")
    print("Verified Wikimedia photograph categories:",list(bank))
    print("Image warnings:",warnings)
if __name__=="__main__":main()

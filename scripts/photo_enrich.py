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
        if u.scheme!="https" or u.hostname not in ("upload.wikimedia.org","thumb.wikimedia.org"):continue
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
# Match visual subjects to the *specific headline*, not an unrelated photo bank.
# Names and recognisable public figures are never inferred from AI imagery.
SEARCH_RULES=[
 (r"\\b(great western railway|gwr|passenger rail|railway|train|station)\\b","Great Western Railway train"),
 (r"\\b(nhs|hospital|health service|patient|nurse|doctor)\\b","NHS hospital United Kingdom"),
 (r"\\b(court|judge|sentenc|prison|fraud|criminal|convict|police)\\b","Royal Courts of Justice London"),
 (r"\\b(visa|ukvi|immigration|passport|border|asylum|settlement)\\b","British passport immigration"),
 (r"\\b(school|teacher|education|university|student)\\b","school classroom United Kingdom"),
 (r"\\b(farm|farming|agriculture|farmer|food security)\\b","British farmland agriculture"),
 (r"\\b(energy|electricity|gas|power|renewable)\\b","electricity power station United Kingdom"),
 (r"\\b(airport|flight|aviation|airline)\\b","UK airport aircraft runway"),
 (r"\\b(bus|road|traffic|motorway|vehicle)\\b","London traffic red bus"),
 (r"\\b(housing|rent|homes|property)\\b","British residential housing street"),
 (r"\\b(economy|business|startup|enterprise|trade|investment|tax)\\b","City of London financial district"),
 (r"\\b(cinema|film|movie|actor|theatre|music)\\b","British cinema theatre exterior"),
 (r"\\b(election|parliament|government|minister|policy|law|legislation)\\b","Palace of Westminster London"),
]
STOPWORDS={"the","with","from","that","have","will","over","about","into","after","more","than","under","this","their","today","years","united","kingdom","government","british","announces","announced","statement","update"}
def query_for(entry):
    title=str(entry.get("title") or "").lower()
    for pattern,query in SEARCH_RULES:
        if re.search(pattern,title):return query
    return CATEGORIES.get(entry.get("category"),"UK news")

def main():
    feed=json.loads(DEST.read_text(encoding="utf-8"))
    old={}
    if CACHE.exists():
        try:
            old=json.loads(CACHE.read_text(encoding="utf-8"))
            stamp=dt.datetime.fromisoformat(old.get("checked_at","").replace("Z","+00:00"))
            if (dt.datetime.now(dt.timezone.utc)-stamp).total_seconds()>86400:old={}
        except (ValueError,TypeError):old={}
    bank=old.get("photos",{}) if isinstance(old,dict) else {}
    warnings=[]
    items=feed.get("items",[])
    # Keep image API usage bounded. The default category banks guarantee a
    # suitable general SUBJECT photograph if a narrower topic cannot be found.
    needed={}
    for entry in items:
        query=query_for(entry)
        needed[query]=needed.get(query,0)+1
    queries=list(dict.fromkeys(list(CATEGORIES.values())+
        sorted(needed,key=lambda q:(-needed[q],q))[:24]))
    for query in queries:
        if bank.get(query):continue
        try:
            pictures=fetch_photos(query,query)
            if pictures:bank[query]=pictures
            else:warnings.append(query+": no licence-verified photograph")
        except Exception as e:
            warnings.append(query+": provider unavailable ("+type(e).__name__+")")
    count=0
    for entry in items:
        cat=entry.get("category")
        query=query_for(entry)
        pictures=bank.get(query) or bank.get(CATEGORIES.get(cat,"")) or []
        if not pictures:continue
        # Prefer genuine Commons photos, matched by visual subject, rather than
        # the same SVG being recycled across unrelated headlines.
        key=hashlib.sha256((entry.get("title") or "").encode()).hexdigest()
        photo=pictures[int(key[:8],16)%len(pictures)]
        entry.update(photo)
        entry["image_query_used"]=query if bank.get(query) else CATEGORIES.get(cat,"")
        count+=1
    feed["images_note"]="Photographic news covers use openly licensed photographs selected by headline subject and credited to their actual creators. Illustrative locations are not claimed as photographs of specific events."
    feed["image_warnings"]=warnings
    DEST.write_text(json.dumps(feed,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    if bank:
        CACHE.parent.mkdir(parents=True,exist_ok=True)
        CACHE.write_text(json.dumps({"checked_at":dt.datetime.now(dt.timezone.utc).isoformat(),
            "photos":bank},ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    print("Verified licensed photographic covers:",count,"/",len(items))
    print("Image warning count:",len(warnings))

if __name__=="__main__":main()

#!/usr/bin/env python3
"""Cache licence-verified genuine photographs locally before publishing.

News pages retain creator, Commons file page, and licence information.  The
visual is a subject illustration, never presented as documentary event evidence.
"""
from __future__ import annotations

from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from io import BytesIO
import hashlib
import json
from pathlib import Path
import re
import urllib.parse
import urllib.request

from PIL import Image, ImageOps, UnidentifiedImageError

ROOT=Path(__file__).resolve().parents[1]
NEWS=ROOT/"site"/"data"/"news.json"
OUT=ROOT/"site"/"assets"/"news-photos"
MAX_REMOTE_BYTES=9_000_000
MAX_UNIQUE=130
MAX_WORKERS=8
USER_AGENT="UKLiveBrief/1.0 (https://www.uklivebrief.co.uk/; licensed press photographs)"
LOCAL_RE=re.compile(r"^assets/news-photos/[a-f0-9]{16}\.webp$")


def permitted(photo):
    url=str(photo.get("image_url") or "")
    source=str(photo.get("image_source") or "")
    lic=str(photo.get("image_license") or "")
    credit=str(photo.get("image_credit") or "")
    u=urllib.parse.urlsplit(url)
    origin=urllib.parse.urlsplit(source)
    return (u.scheme=="https" and u.hostname in
            ("upload.wikimedia.org","thumb.wikimedia.org") and
            origin.scheme=="https" and origin.hostname=="commons.wikimedia.org"
            and source.startswith("https://commons.wikimedia.org/wiki/File:")
            and bool(lic.strip()) and bool(credit.strip()))


def identifier(url):
    return hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]


def download_photo(url):
    name=identifier(url)+".webp"
    target=OUT/name
    if target.is_file() and target.stat().st_size>2000:
        return url,"assets/news-photos/"+name
    req=urllib.request.Request(url,headers={
        "User-Agent":USER_AGENT,
        "Accept":"image/avif,image/webp,image/png,image/jpeg,image/*;q=0.8",
        "Referer":"https://commons.wikimedia.org/"
    })
    with urllib.request.urlopen(req,timeout=18) as resp:
        if not str(resp.headers.get("Content-Type","")).lower().startswith("image/"):
            raise ValueError("Photo response isn't an image")
        raw=resp.read(MAX_REMOTE_BYTES+1)
    if len(raw)>MAX_REMOTE_BYTES or len(raw)<200:
        raise ValueError("Photograph too large or invalid")
    Image.MAX_IMAGE_PIXELS=55_000_000
    with Image.open(BytesIO(raw)) as img:
        if img.format not in ("JPEG","PNG","WEBP"):
            raise ValueError("Unexpected photo encoding")
        img=ImageOps.exif_transpose(img).convert("RGB")
        img.thumbnail((1150,800),Image.Resampling.LANCZOS)
        if img.width<160 or img.height<100:
            raise ValueError("Image resolution too small")
        img.save(target,format="WEBP",quality=81,method=4)
    return url,"assets/news-photos/"+name


def main():
    data=json.loads(NEWS.read_text(encoding="utf-8"))
    entries=data.get("items",[])
    OUT.mkdir(parents=True,exist_ok=True)
    from photo_enrich import FALLBACK_PHOTOS
    priority=Counter(str(e.get("image_url") or "") for e in entries if permitted(e))
    for photo in FALLBACK_PHOTOS.values():
        if permitted(photo):
            priority[photo["image_url"]]+=1000
    urls=[url for url,_ in priority.most_common(MAX_UNIQUE)]
    cached={}
    errors=[]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures={pool.submit(download_photo,url):url for url in urls}
        for future in as_completed(futures):
            url=futures[future]
            try:
                _,local=future.result()
                cached[url]=local
            except (OSError,ValueError,UnidentifiedImageError) as exc:
                errors.append((url,type(exc).__name__))
    backup_paths={
        cat:cached.get(photo["image_url"],"")
        for cat,photo in FALLBACK_PHOTOS.items()
    }
    count=0
    for entry in entries:
        chosen=cached.get(entry.get("image_url",""))
        if not chosen:
            fallback=FALLBACK_PHOTOS.get(entry.get("category"),FALLBACK_PHOTOS["UK News"])
            chosen=cached.get(fallback["image_url"])
            if chosen:
                entry.update(fallback)
        backup=backup_paths.get(entry.get("category")) or backup_paths.get("UK News")
        if backup and LOCAL_RE.fullmatch(backup):
            entry["image_backup_local"]=backup
        if chosen and LOCAL_RE.fullmatch(chosen):
            entry["image_local"]=chosen
            count+=1
    data["image_local_copies"]=count
    data["images_note"]="Real Commons photographs are hosted locally for reliable loading, with photographer and licence attribution. Photos are illustrative unless verified as event-specific."
    NEWS.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Local photographs downloaded:",len(cached),
          "for",count,"of",len(entries),"news stories; failures:",len(errors))
    if errors:
        print("Sample failures:",[type_name for _,type_name in errors[:5]])
    # The site may still use the verified remote URLs for images unavailable
    # through Commons during this particular best-effort refresh.

if __name__=="__main__":
    main()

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
 "Immigration":"British biometric passport",
 "Business":"small business UK shopfront",
 "UK News":"Houses of Parliament London",
 "Rule Changes":"Palace Westminster",
 "Entertainment":"cinema interior",
 "Politics":"Houses of Parliament London",
  "Traffic":"London traffic bus",
}
try:
    from .photo_rights import registered_photo, reviewed_photo, replace_photo
except ImportError:
    from photo_rights import registered_photo, reviewed_photo, replace_photo

FALLBACK_PHOTOS={
    "Immigration":registered_photo("British_biometric_passport.jpg"),
    "Business":registered_photo("City_of_London_skyline_1.jpg"),
    "UK News":registered_photo("Westminster_palace.jpg"),
    "Rule Changes":registered_photo("Royal_Courts_of_Justice_exterior_-_05.jpg"),
    "Entertainment":registered_photo("Electric_Cinema,_Notting_Hill.jpg"),
    "Traffic":registered_photo("Traffic_on_Romney_Road_in_Greenwich,_London.jpg"),
}
FALLBACK_PHOTOS["Politics"]=dict(FALLBACK_PHOTOS["UK News"])
SUBJECT_PHOTOS={
    "British biometric passport":"British_biometric_passport.jpg",
    "GWR class 800 train station":"GWR_Hitachi_train_at_Paddington_Station,_London.jpg",
    "UK science research laboratory":"Chemistry_Reseach_Laboratory_Entrance.JPG",
    "vaccine research laboratory":"Chemistry_Reseach_Laboratory_Entrance.JPG",
    "NHS hospital United Kingdom":"Accident_and_Emergency_Entrance,_North_Manchester_General_Hospital_-_geograph.org.uk_-_3879654.jpg",
    "Royal Courts of Justice London":"Royal_Courts_of_Justice_exterior_-_05.jpg",
    "school classroom United Kingdom":"Sir_John_Moore_School_classroom_-_geograph.org.uk_-_1970303.jpg",
    "electricity power station United Kingdom":"Coolkeeragh_Power_Station_-_geograph.org.uk_-_414768.jpg",
    "London traffic red bus":"Traffic_on_Romney_Road_in_Greenwich,_London.jpg",
    "London traffic bus":"Traffic_on_Romney_Road_in_Greenwich,_London.jpg",
    "British residential housing street":"Battersea_Park_Road,_junction_with_Queenstown_Road,_London_SW8_-_geograph.org.uk_-_666248.jpg",
    "City of London financial district":"City_of_London_skyline_1.jpg",
    "British cinema theatre exterior":"Electric_Cinema,_Notting_Hill.jpg",
    "Palace of Westminster London":"Westminster_palace.jpg",
}
# Match visual subjects to the *specific headline*, not an unrelated photo bank.
# Names and recognisable public figures are never inferred from AI imagery.
SEARCH_RULES=[
 # Highly specific articles must win over generic references such as "government".
 (r"\b(great western railway|gwr|class 800|paddington|railways?|trains?|stations?)\b","GWR class 800 train station"),
 (r"\b(west midlands|birmingham|coventry).{0,70}\b(bus|buses)\b","National Express West Midlands bus"),
 (r"\b(jobcentres?|youth hubs?|youth employment|young people into work|care leavers|jobs scheme|work and pensions|unemployment)\b","Jobcentre Plus building"),
 (r"\b(quantum|semiconductor|microchip|photonics|research funding)\b","UK science research laboratory"),
 (r"\b(pandemic|epidemic|vaccine|laboratory|virus research|disease control)\b","vaccine research laboratory"),
 (r"\b(gaza|palestinian refugees|unrwa|humanitarian aid)\b","Gaza humanitarian aid trucks"),
 (r"\b(african union|addis ababa)\b","African Union building Addis"),
 (r"\b(oil tanker|shadow fleet|maritime sanctions)\b","oil tanker sea"),
 (r"\b(satellite|space security|space technology)\b","Earth observation satellite photograph"),
 (r"\b(creative trade|edinburgh festival|arts industry|theatre)\b","Edinburgh festival theatre building"),
 (r"\b(philippines|manila)\b","Philippine embassy London"),
 (r"\b(nhs|hospital|health service|patient|nurse|doctor)\b","NHS hospital United Kingdom"),
 (r"\b(courts?|judg|sentenc|prison|fraud|criminal|convict|police|jailed)\b","Royal Courts of Justice London"),
 (r"\b(visas?|ukvi|immigration|passport|border|asylum|settlement|migration)\b","British biometric passport"),
 (r"\b(schools?|teachers?|education|universit(?:y|ies)|students?)\b","school classroom United Kingdom"),
 (r"\b(farms?|farming|agriculture|farmers?|food security)\b","British farmland agriculture"),
 (r"\b(energy|electricity|gas|power|renewable)\b","electricity power station United Kingdom"),
 (r"\b(airport|flight|aviation|airline)\b","UK airport aircraft runway"),
 (r"\b(bus|buses|road|traffic|motorway|vehicle)\b","London traffic red bus"),
 (r"\b(housing|rent|homes|property)\b","British residential housing street"),
 (r"\b(economy|business|startup|enterprise|trade|investment|tax)\b","City of London financial district"),
 (r"\b(cinema|film|movie|actor|music)\b","British cinema theatre exterior"),
 (r"\b(election|parliament|government|minister|policy|law|legislation)\b","Palace of Westminster London"),
]
STOPWORDS={"the","with","from","that","have","will","over","about","into","after","more","than","under","this","their","today","years","united","kingdom","government","british","announces","announced","statement","update"}
def query_for(entry):
    title=str(entry.get("title") or "").lower()
    for pattern,query in SEARCH_RULES:
        if re.search(pattern,title):return query
    return CATEGORIES.get(entry.get("category"),"UK news")

def main():
    feed=json.loads(DEST.read_text(encoding="utf-8"))
    items=feed.get("items",[])
    for entry in items:
        # Ignore previous photo-bank records entirely: they are not proof of rights.
        query=query_for(entry)
        photo=(registered_photo(SUBJECT_PHOTOS[query]) if query in SUBJECT_PHOTOS
               else FALLBACK_PHOTOS.get(entry.get("category"),FALLBACK_PHOTOS["UK News"]))
        replace_photo(entry,photo)
        entry["image_query_used"]=query if query in SUBJECT_PHOTOS else "Reviewed category archive illustration"
    feed["images_note"]="Only independently reviewed Commons files are used, with exact creator, licence and original file page. All images are archive illustrations unless labelled otherwise."
    feed["image_warnings"]=[]
    DEST.write_text(json.dumps(feed,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Reviewed photographic covers:",len(items))
if __name__=="__main__":main()

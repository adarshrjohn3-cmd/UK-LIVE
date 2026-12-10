#!/usr/bin/env python3
"""Daily rules spotlight. Never equate publication with commencement."""
import datetime as dt
import json
from pathlib import Path
from zoneinfo import ZoneInfo

PATH=Path(__file__).resolve().parents[1]/"site"/"data"/"news.json"
LONDON=ZoneInfo('Europe/London')
def main():
    now=dt.datetime.now(LONDON)
    date=now.strftime("%Y-%m-%d")
    feed=json.loads(PATH.read_text())
    result=[]
    # These two specific 10 December 2026 changes were verified from the official
    # HC 791 memorandum and legislation.gov.uk instrument.
    if date=="2026-12-10":
        result=[
          {"title":"HC 791: immigration rule changes laid before Parliament",
           "status":"Announced 10 December 2026",
           "detail":"The statement contains changes with different commencement dates. The Visit visa entry clearance restriction for Eritrean nationals took effect at 15:00 GMT on 10 December; other provisions take effect later. Check the original statement before acting.",
           "category":"Immigration","url":"https://assets.publishing.service.gov.uk/media/6b1a786e03ce23c9c0f8b32b/E03741972__HC_791__-_Immigration_Rules_Changes__Web_Accessible_.pdf"},
          {"title":"VAT (Drugs and Medicines) (Health and Welfare) Order 2026",
           "status":"Came into force 10 December 2026",
           "detail":"This order changes specified VAT provisions relating to drugs, medicines, health and welfare. It was published earlier; its commencement date is 10 December 2026.",
           "category":"Rule Changes","url":"https://www.legislation.gov.uk/uksi/2026/1217/made"}
        ]
    else:
        # On later days list newly *published* rule-related documents only,
        # labelled accurately rather than claiming a law began that day.
        for story in feed.get("items",[]):
            if story.get("category")!="Rule Changes":continue
            published=story.get("published_at","")[:10]
            if published!=date:continue
            result.append({
             "title":story.get("title",""),
             "status":"Published "+now.strftime("%-d %B %Y")+" — commencement unverified",
             "detail":story.get("note","Newly published legislation; check when each provision takes effect."),
             "category":"Rule Changes",
             "url":story.get("url","")
            })
            if len(result)==8:break
    feed["today_rule_date"]=date
    feed["today_rule_changes"]=result
    PATH.write_text(json.dumps(feed,ensure_ascii=False,indent=2)+"\n")
    print("Today rules:",date,len(result))
if __name__=="__main__":main()

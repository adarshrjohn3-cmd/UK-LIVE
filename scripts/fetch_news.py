#!/usr/bin/env python3
"""Source-linked public information directory. No automated legal interpretations."""
import datetime as dt
import email.utils
import html
import json
import os
from pathlib import Path
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

DEST=Path(__file__).resolve().parents[1]/'site'/'data'/'news.json'
UTC=dt.timezone.utc
KEYWORDS=('immigration','visa','visas','ukvi','settlement','indefinite leave','skilled worker','sponsor','sponsorship','dependant','dependent','evisa','asylum','right to work','entry clearance','student visa','graduate visa','graduate route','post-study','study visa','student sponsor','international student')
ALLOWED=('www.gov.uk','gov.uk','filmoria.co.uk','www.filmoria.co.uk')
def fetch(url):
    req=urllib.request.Request(url,headers={'User-Agent':'UK-Live-Brief/1.0 source-linked website','Accept':'application/json,application/atom+xml,application/rss+xml'})
    with urllib.request.urlopen(req,timeout=20) as response:return response.read(2000000)
def tidy(value):
    return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>',' ',value or ''))).strip()[:190]
def date(value):
    if not value:return None
    try:
        try:d=dt.datetime.fromisoformat(value.replace('Z','+00:00'))
        except ValueError:d=email.utils.parsedate_to_datetime(value)
        if d.tzinfo is None:d=d.replace(tzinfo=UTC)
        return d.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ')
    except (TypeError,ValueError):return None
def safe(url):
    try:
        p=urllib.parse.urlsplit(url)
        return p.scheme=='https' and p.hostname in ALLOWED
    except ValueError:return False
def gov(query):
    params=urllib.parse.urlencode({'q':query,'filter_organisations':'home-office','count':35,'order':'-public_timestamp','fields':['title','description','link','public_timestamp']},doseq=True)
    obj=json.loads(fetch('https://www.gov.uk/api/search.json?'+params))
    out=[]
    for x in obj.get('results',[]):
        title=tidy(x.get('title'));description=tidy(x.get('description'))
        path=x.get('link','')
        url=('https://www.gov.uk'+path) if isinstance(path,str) and path.startswith('/') else path
        published=date(x.get('public_timestamp'))
        if not title or not safe(url) or not published:continue
        if not any(word in (title+' '+description).lower() for word in KEYWORDS):continue
        out.append(dict(title=title,url=url,source='GOV.UK / Home Office',category='Immigration',published_at=published,kind='Official government page',abstract=description[:450],note='The page publication date is not necessarily a change commencement date. Check the source.'))
    return out
def atom(url):
    root=ET.fromstring(fetch(url))
    ns={'a':'http://www.w3.org/2005/Atom'};out=[]
    for node in root.findall('a:entry',ns):
        title=tidy(node.findtext('a:title',namespaces=ns))
        updated=date(node.findtext('a:published',namespaces=ns) or node.findtext('a:updated',namespaces=ns))
        link=node.find('a:link',ns);url=link.get('href','') if link is not None else ''
        if not title or not safe(url) or not updated:continue
        if not any(word in title.lower() for word in KEYWORDS):continue
        out.append(dict(title=title,url=url,source='GOV.UK',category='Immigration',published_at=updated,kind='Official government update',note='Read the government source for eligibility and effective dates.'))
    return out
def entertainment():
    key=os.environ.get('FILMORIA_FEED_KEY','').strip()
    if not key:return []
    out=[]
    for section in ('movies','ott'):
        url='https://www.filmoria.co.uk/'+section+'/feed/?'+urllib.parse.urlencode({'filmoria_key':key})
        root=ET.fromstring(fetch(url))
        for node in root.findall('./channel/item')[:25]:
            title=tidy(node.findtext('title'));link=(node.findtext('link') or '').strip();published=date(node.findtext('pubDate'))
            if title and safe(link) and published:
                out.append(dict(title=title,url=link,source='Filmoria',category='Entertainment',published_at=published,kind='Film and streaming',note='Headline and link only. Full coverage at the original publisher.'))
    return out
def main():
    sources=[
        ('Rules',lambda:gov('immigration rules')),
        ('Visas',lambda:gov('visa sponsorship')),
        ('eVisas',lambda:gov('eVisa')),
        ('Skilled Workers',lambda:gov('Skilled Worker visa')),
        ('Student Visa',lambda:gov('Student visa')),
        ('Graduate Route',lambda:gov('Graduate visa')),
        ('Home Office',lambda:atom('https://www.gov.uk/government/organisations/home-office.atom')),
        ('UKVI',lambda:atom('https://www.gov.uk/government/organisations/uk-visas-and-immigration.atom')),
        ('Licensed films',entertainment)]
    entries=[];errors=[]
    for name,fn in sources:
        try:
            found=fn();entries.extend(found);print(name,len(found))
        except Exception as exc:
            errors.append(name);print('Source error:',name,type(exc).__name__,str(exc)[:100])
    if DEST.exists():
        try:
            old=json.loads(DEST.read_text()).get('items',[])
            entries.extend(x for x in old if isinstance(x,dict) and x.get('kind')!='Reference guide')
        except (OSError,ValueError):pass
    now=dt.datetime.now(UTC);cutoff=now-dt.timedelta(days=120)
    unique={}
    for entry in entries:
        if not safe(entry.get('url','')):continue
        published=date(entry.get('published_at'))
        if not published:continue
        timestamp=dt.datetime.fromisoformat(published.replace('Z','+00:00'))
        if cutoff<=timestamp<=now+dt.timedelta(days=1):
            entry['published_at']=published
            unique[entry['url'].rstrip('/')]=entry
    final=sorted(unique.values(),key=lambda x:x['published_at'],reverse=True)[:90]
    payload=dict(generated_at=now.strftime('%Y-%m-%dT%H:%M:%SZ'),status='ok' if final else 'source_unavailable',sources_warning=bool(errors),entertainment_enabled=bool(os.getenv('FILMORIA_FEED_KEY')),items=final)
    DEST.parent.mkdir(parents=True,exist_ok=True)
    DEST.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    print('Saved',len(final),'source-linked headlines')
if __name__=='__main__':main()

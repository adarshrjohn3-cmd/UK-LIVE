#!/usr/bin/env python3
"""Additional source-linked UK news, law, entertainment and TfL feeds."""
import datetime as dt
import json
import re
import urllib.parse
import xml.etree.ElementTree as ET
import fetch_news as core
import politics_trends as discovery

UTC=dt.timezone.utc
extra_hosts=('www.legislation.gov.uk','legislation.gov.uk','www.film-news.co.uk',
             'film-news.co.uk','tfl.gov.uk','www.tfl.gov.uk',
             'www.ons.gov.uk','ons.gov.uk',
             'www.bbc.co.uk','bbc.co.uk','www.bbc.com','bbc.com',
             'www.theguardian.com','theguardian.com')
core.ALLOWED=tuple(set(core.ALLOWED+extra_hosts))
now=dt.datetime.now(UTC)
def entry(title,link,source,category,when,kind,note):
    title=core.tidy(title)
    timestamp=core.date(when)
    if title and timestamp and core.safe(link):
        return dict(title=title,url=link,source=source,category=category,
                    published_at=timestamp,kind=kind,note=note)
def gov_all():
    url='https://www.gov.uk/api/search.json?'+urllib.parse.urlencode({
      'q':'','count':95,'order':'-public_timestamp',
      'fields':['title','description','link','public_timestamp']},doseq=True)
    data=json.loads(core.fetch(url));out=[]
    for row in data.get('results',[]):
        link=row.get('link') or ''
        if link.startswith('/'):link='https://www.gov.uk'+link
        title=row.get('title') or ''
        text=(title+' '+(row.get('description') or '')).lower()
        cat='Immigration' if any(word in text for word in core.KEYWORDS) else 'UK News'
        e=entry(title,link,'GOV.UK',cat,row.get('public_timestamp'),
                'Official government publication',
                'Read the government source for details and dates; not every announcement is a new law.')
        if e:
            e['abstract']=core.tidy(row.get('description') or '')[:450]
            out.append(e)
    return out
def business():
    """Department and innovation agency news, not a full market or funding-deadline feed."""
    result=[]
    for organisation, publisher in (
        ('department-for-business-and-trade', 'Department for Business and Trade'),
        ('innovate-uk', 'Innovate UK'),
    ):
        query=urllib.parse.urlencode({
            'filter_organisations':organisation,
            'filter_content_store_document_type':['news_story','press_release'],
            'count':45,'order':'-public_timestamp',
            'fields':['title','description','link','public_timestamp'],
        },doseq=True)
        try:
            rows=json.loads(core.fetch('https://www.gov.uk/api/search.json?'+query))['results']
        except Exception as exc:
            print('Business source error',organisation,type(exc).__name__)
            continue
        for row in rows:
            link=row.get('link') or ''
            if link.startswith('/government/news/'):
                link='https://www.gov.uk'+link
            elif not link.startswith('https://www.gov.uk/government/news/'):
                continue
            title=row.get('title') or ''
            kind='Funding & support' if re.search(r'\b(funding|grants?|loans?|investment|finance)\b',title,re.I) else 'Business & enterprise'
            item=entry(title,link,'GOV.UK / '+publisher,'Business',row.get('public_timestamp'),kind,
                       'An official business announcement. Check the original source for who it applies to, dates and terms. A mention here is not an endorsement.')
            if item:
                item['official_description']=core.tidy(row.get('description'))
                result.append(item)
    if not result:
        raise RuntimeError('No verified business updates from either publisher')
    return result
def public_interest_department(organisation, publisher, pattern, limit=25):
    """Dated official press releases only; never turn SEO phrases into events."""
    query=urllib.parse.urlencode({
        'filter_organisations':organisation,
        'filter_content_store_document_type':['news_story','press_release'],
        'count':55,'order':'-public_timestamp',
        'fields':['title','description','link','public_timestamp'],
    },doseq=True)
    data=json.loads(core.fetch('https://www.gov.uk/api/search.json?'+query))
    rows=data.get('results',[])
    if not isinstance(rows,list):
        raise ValueError('Invalid official GOV.UK search feed')
    items=[]
    for row in rows:
        if not isinstance(row,dict):continue
        title=row.get('title') or ''
        description=row.get('description') or ''
        if not re.search(pattern,title+' '+description,re.I):continue
        link=row.get('link') or ''
        if isinstance(link,str) and link.startswith('/government/news/'):
            link='https://www.gov.uk'+link
        if not isinstance(link,str) or not link.startswith('https://www.gov.uk/government/news/'):
            continue
        item=entry(title,link,'GOV.UK / '+publisher,'UK News',
                   row.get('public_timestamp'),'Official departmental announcement',
                   'This is an attributed UK government announcement, not proof a measure is in force or an independent verification of every claim.')
        if item:
            item['abstract']=core.tidy(description)
            items.append(item)
            if len(items)>=limit:break
    return items

def dwp_news():
    """Official Universal Credit, welfare, employment and State Pension updates."""
    return public_interest_department(
        'department-for-work-pensions','Department for Work and Pensions',
        r'\b(universal credit|benefits?|state pension|pensions?|jobcentres?|'
        r'disability|winter fuel|cost.of.living|carers?|welfare|employment support|'
        r'claimants?|child maintenance)\b',22)

def foreign_affairs_news():
    """UK government foreign-policy notices; not a general world news wire."""
    return public_interest_department(
        'foreign-commonwealth-development-office',
        'Foreign, Commonwealth & Development Office',
        r'\b(ukraine|russia|iran|middle east|gaza|israel|sudan|'
        r'foreign secretary|diplomacy|sanctions|humanitarian|'
        r'foreign policy|war|conflict)\b',22)

def national_transport_news():
    """Transport ministry notices, NOT real-time flight or train status."""
    return public_interest_department(
        'department-for-transport','Department for Transport',
        r'\b(airport|aviation|flight|airline|passenger|rail|railway|train|'
        r'bus|transport|road|coach|travel|gatwick|heathrow|stansted|luton|'
        r'eurostar)\b',20)

def laws():
    root=ET.fromstring(core.fetch('https://www.legislation.gov.uk/new/data.feed'))
    ns={'a':'http://www.w3.org/2005/Atom'};out=[]
    for n in root.findall('a:entry',ns)[:100]:
        link=''
        for a in n.findall('a:link',ns):
            candidate=(a.get('href') or '').replace('http://www.legislation.gov.uk','https://www.legislation.gov.uk')
            if core.safe(candidate) and (not link or a.get('rel')=='alternate'):link=candidate
        e=entry(n.findtext('a:title',namespaces=ns),link,'legislation.gov.uk','Rule Changes',
                n.findtext('a:published',namespaces=ns) or n.findtext('a:updated',namespaces=ns),
                'Newly published legislation',
                'Newly published legislation is not necessarily in force. Check start dates and territorial extent.')
        if e:out.append(e)
    return out
def ons_releases():
    """Only already published ONS statistics, not upcoming or embargoed releases."""
    url='https://www.ons.gov.uk/releasecalendar?rss&highlight=true&limit=30&page=1&release-type=type-published&sort=date-newest'
    root=ET.fromstring(core.fetch(url))
    out=[]
    for node in root.findall('./channel/item')[:35]:
        title=core.tidy(node.findtext('title') or '')
        if not title or 'time series' in title.lower():continue
        link=(node.findtext('link') or '').strip()
        if not link.startswith('https://www.ons.gov.uk/releases/'):continue
        item=entry(title,link,'Office for National Statistics','UK News',
                   node.findtext('pubDate'),
                   'New official statistical release',
                   'ONS release calendar: a publication announcement, not a conclusion about the data. Check the source for actual figures, methodology and revisions.')
        if item:
            description=core.tidy(node.findtext('description') or '')
            item['abstract']=description or item['note']
            out.append(item)
    return out

def entertainment():
    root=ET.fromstring(core.fetch('https://www.film-news.co.uk/rss/UK/news'))
    out=[]
    for n in root.findall('./channel/item')[:60]:
        e=entry(n.findtext('title'),(n.findtext('link') or '').strip(),
                'Film-News.co.uk','Entertainment',n.findtext('pubDate'),
                'Film news headline','Film-News.co.uk: follow the source for the full article; text and photos not reproduced.')
        if e:
            # Film-News only permits the title and first complete sentence with direct attribution.
            raw=core.tidy(n.findtext('description') or '')
            match=re.search(r'^(.{12,350}?[.!?])(?:\s|$)',raw)
            if match:e['brief']=match.group(1)
            out.append(e)
    return out
def london():
    out=[];timestamp=now.strftime('%Y-%m-%dT%H:%M:%SZ')
    roads=json.loads(core.fetch('https://api.tfl.gov.uk/Road/all/Disruption'))
    for row in roads[:65]:
        if not isinstance(row,dict):continue
        if str(row.get('status','active')).lower() not in ('active','active long term','ongoing','scheduled'):continue
        loc=core.tidy(row.get('location') or 'London road')
        description=core.tidy(row.get('category') or 'disruption')
        e=entry('London traffic: '+loc+' — '+description,'https://tfl.gov.uk/traffic/status/',
                'Transport for London','Traffic',timestamp,'London road disruption',
                'Official TfL incident snapshot. London area only. Verify current status before travelling.')
        if e:
            detail=core.tidy(row.get('comments') or row.get('currentUpdate') or row.get('remark') or '')
            e['traffic_detail']='TfL reports '+description.lower()+' near '+loc+'.'+(' '+detail[:400] if detail else ' Check TfL for the latest details.')
            out.append(e)
    return out
def london_lines():
    out=[];timestamp=now.strftime('%Y-%m-%dT%H:%M:%SZ')
    lines=json.loads(core.fetch('https://api.tfl.gov.uk/Line/Mode/tube,dlr,overground,elizabeth-line/Status'))
    for line in lines:
        if not isinstance(line,dict):continue
        for status in line.get('lineStatuses',[]):
            severity=core.tidy(status.get('statusSeverityDescription'))
            if not severity or severity.lower()=='good service':continue
            e=entry((line.get('name') or 'TfL line')+' — '+severity,
                    'https://tfl.gov.uk/tube-dlr-overground/status/',
                    'Transport for London','Traffic',timestamp,'London transit status',
                    core.tidy(status.get('reason') or severity))
            if e:
                line_name=core.tidy(line.get('name') or 'London transport')
                reason=core.tidy(status.get('reason') or '')
                e['traffic_detail']='TfL lists '+line_name+' as '+severity.lower()+'.'+(' '+reason[:400] if reason else '')
                out.append(e)
            break
    return out
def main():
    core.main()
    saved=json.loads(core.DEST.read_text())
    seen={};logs={};errors=[]
    jobs=[('UK government news',gov_all),('UK official statistics',ons_releases),('New laws',laws),
          ('UK business news',business),
           ('UK Government politics',lambda:discovery.official_politics(now)),
           ('Independent political publisher headlines',lambda:discovery.publisher_politics(now)),
          ('DWP benefits and pensions',dwp_news),
          ('UK official foreign affairs',foreign_affairs_news),
          ('UK transport department',national_transport_news),
          ('Entertainment news',entertainment),
          ('London road traffic',london),('London transport',london_lines)]
    data=[x for x in saved.get('items',[]) if x.get('category')!='Traffic']
    for name,fn in jobs:
        try:
            rows=fn();data.extend(rows);logs[name]=len(rows);print(name,len(rows))
        except Exception as exc:
            errors.append(name);print('Source error',name,type(exc).__name__,str(exc)[:150])
    expiry={'Immigration':75,'UK News':14,'Rule Changes':75,'Entertainment':14,
            'Traffic':0.10,'Business':120,'Politics':14}
    count={category:0 for category in expiry}
    limits={'Immigration':80,'UK News':100,'Rule Changes':85,'Entertainment':55,
            'Traffic':60,'Business':45,'Politics':35}
    # Fixed source diversity: one busy general GOV.UK feed must not crowd out
    # real DWP, FCDO, DfT or official statistics news. Only eligible, dated
    # and actually sourced articles can occupy these slots.
    source_reservations={
        'Office for National Statistics':12,
        'GOV.UK / Department for Work and Pensions':12,
        'GOV.UK / Foreign, Commonwealth & Development Office':12,
        'GOV.UK / Department for Transport':12,
    }
    selected_ons=0
    def story_order(p):
        name=p.get('title','').lower()
        descriptive=not name.startswith(('guidance:', 'policy paper:', 'news story:'))
        speciality={'Business':3,'Politics':3,'Immigration':2,'Rule Changes':1}.get(p.get('category'),0)
        # A known specialist publisher gives better attribution than general
        # GOV.UK when their copies refer to the same source URL and date.
        detailed=str(p.get('source','')).startswith('GOV.UK / ')
        return (p.get('published_at',''),speciality,detailed,descriptive)
    ordered=sorted(data,key=story_order,reverse=True)
    def add_if_eligible(x):
        nonlocal selected_ons
        category=x.get('category')
        if category not in expiry or not core.safe(x.get('url','')):return False
        date=core.date(x.get('published_at'))
        if not date:return False
        age=(now-dt.datetime.fromisoformat(date.replace('Z','+00:00'))).total_seconds()/86400
        if age<-1 or age>expiry[category] or count[category]>=limits[category]:
            return False
        if (category=='UK News' and x.get('source')!='Office for National Statistics'
                and count[category]-selected_ons>=limits[category]-source_reservations['Office for National Statistics']):
            return False
        # For Traffic, different incidents share TfL status URLs.
        key=(x['url'].rstrip('/'),x.get('title','').lower()[:150]) if category=='Traffic' else x['url'].rstrip('/')
        if key in seen:return False
        seen[key]=x
        count[category]+=1
        if category=='UK News' and x.get('source')=='Office for National Statistics':
            selected_ons+=1
        return True
    for publisher,max_items in source_reservations.items():
        chosen=0
        for report in ordered:
            if report.get('category')=='UK News' and report.get('source')==publisher:
                if add_if_eligible(report):chosen+=1
                if chosen>=max_items:break
        print('Reserved source selected:',publisher,chosen)
    # Reserve some places for attributable primary government sources.
    # Otherwise fast-moving press feeds can fill Politics before official
    # documents are offered, leaving readers only third-party summaries.
    politics_official=0
    for report in ordered:
        if report.get('category')=='Politics' and str(report.get('source','')).startswith('GOV.UK /'):
            if add_if_eligible(report):politics_official+=1
            if politics_official>=6:break
    print('Official Politics sources selected:',politics_official)
    for report in ordered:
        add_if_eligible(report)
    publisher_counts={}
    for report in seen.values():
        publisher=str(report.get('source') or 'Unknown')
        publisher_counts[publisher]=publisher_counts.get(publisher,0)+1
    print('Published publisher breakdown:',publisher_counts)
    try:
        trends=discovery.trending_uk(now)
        logs['Google Trends GB']=len(trends)
    except Exception as exc:
        trends=[]
        errors.append('Google Trends GB')
        print('Trending source unavailable:',type(exc).__name__,str(exc)[:150])
    saved.update(items=sorted(seen.values(),key=story_order,reverse=True),generated_at=now.strftime('%Y-%m-%dT%H:%M:%SZ'),
                 trending_searches=trends,trends_checked_at=now.strftime('%Y-%m-%dT%H:%M:%SZ'),
                 source_counts=logs,source_errors=errors,
                 sources_warning=saved.get('sources_warning',False) or bool(errors),
                 entertainment_enabled=count['Entertainment']>0,
                 coverage_note='Live road/transport feed currently covers London (TfL); National Highways for wider England.')
    core.DEST.write_text(json.dumps(saved,indent=2,ensure_ascii=False)+'\n')
    print('News categories:',count,'Source failures:',errors)
if __name__=='__main__':main()

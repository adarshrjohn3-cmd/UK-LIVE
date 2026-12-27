'use strict';
/* UK Live Brief — source-linked mobile-swipe news carousel.
   Every slide is an actual on-site article, with conceptual art instead of
   potentially misattributed photos of private people. No automatic page redirects. */
['fresh-carousel','latest-carousel'].forEach(id=>{
  const fresh=id==='fresh-carousel';
  const root=document.getElementById(id+'');
  const track=document.getElementById(id+'-track');
  if(!root || !track)return;
  const counter=document.getElementById(id+'-counter');
  const progress=document.getElementById(id+'-progress');
  const pauseButton=document.getElementById(id+'-pause');
  const previous=document.getElementById(id+'-prev');
  const next=document.getElementById(id+'-next');
  const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
  // Each slide advances after three seconds unless the visitor pauses it.
  const delay=3000;
  let list=[],index=0,timer=null,lastSignature='',paused=false,hovered=false,focused=false,scrollTick=null;

  const editorial={
    'UK News':'uk-news','Immigration':'immigration','Business':'business',
    'Rule Changes':'rule-changes','Traffic':'traffic','Entertainment':'entertainment','Politics':'uk-news'
  };
  const timeLabel=(iso)=>{
    const date=new Date(iso);
    return Number.isFinite(date.valueOf())?
      new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'Europe/London'}).format(date):'DATE UNAVAILABLE';
  };
  const el=(tag,klass,text)=>{
    const node=document.createElement(tag);
    if(klass)node.className=klass;
    if(text!==undefined)node.textContent=text;
    return node;
  };
  const safeLocal=(path)=>typeof path==='string'&&/^stories\/[a-z0-9-]+\.html$/.test(path);
  const valid=(item)=>item&&item.editorial_ready===true&&item.opinion!==true&&safeLocal(item.article_path)&&
    typeof item.title==='string'&&item.title.length>6&&
    typeof item.published_at==='string'&&Number.isFinite(Date.parse(item.published_at))&&
    typeof item.category==='string'&&Object.hasOwn(editorial,item.category);

  function slides(items,paths=[],matches=[]){
    if(!fresh){
      const reports=new Map(items.filter(valid).map(x=>[x.article_path,x]));
      const seen=new Set();
      return [...new Set(paths)].filter(path=>reports.has(path)).map(path=>({...reports.get(path),matched:matches.includes(path)})).filter(x=>{
        const key=x.title.toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();
        if(seen.has(key))return false;seen.add(key);return true;
      });
    }
    const news=[],seen=new Set();
    for(const story of items.filter(valid).sort((a,b)=>Date.parse(b.published_at)-Date.parse(a.published_at))){
      if(story.category==='Traffic'||Date.parse(story.published_at)>Date.now()||!isFeatureCandidate(story))continue;
      if(seen.has(story.article_path))continue;
      seen.add(story.article_path);news.push(story);
      if(news.length===6)break;
    }
    return news;
  }
  // Only use photos already licence-checked by the UK Live Brief source
  // collector. Cached local WebP images retain the Commons source credit.
  const photoLocal=(path)=>typeof path==='string' &&
    /^assets\/news-photos\/[0-9a-f]{16}[.]webp$/.test(path)?path:'';
  function approvedLicence(item){
    const match=/^CC BY(-SA)? (2\.0|2\.5|3\.0|4\.0)$/.exec(item.image_license||'');
    const expected=match?'https://creativecommons.org/licenses/by'+(match[1]?'-sa':'')+'/'+match[2]+'/':item.image_license==='CC0 1.0'?'https://creativecommons.org/publicdomain/zero/1.0/':item.image_license==='Public domain'?item.image_source:'';
    return !!expected&&item.image_license_url===expected;
  }
  const approvedCustodyPhoto=(item)=>item?.article_path==='stories/philip-young-life-sentence-24-year-minimum-december-2026.html' && item.image_local==='assets/editorial/philip-young-wiltshire-police.jpg' && item.image_url==='https://www.uklivebrief.co.uk/assets/editorial/philip-young-wiltshire-police.jpg' && item.image_source==='https://www.wiltshire.police.uk/news/wiltshire/news/2026/november-2026/four-men-found-guilty-of-raping-or-sexually-assaulting-joanne-young/' && item.image_credit==='Wiltshire Police' && item.image_license==='Used with permission';
  const approvedFamilyAI=(item)=>item?.article_path==="stories/uk-spouse-visa-income-credibility-january-2027.html" && item.image_local==="assets/editorial/uk-spouse-visa-credibility-20261227.jpg" && item.image_url==="https://www.uklivebrief.co.uk/assets/editorial/uk-spouse-visa-credibility-20261227.jpg" && item.image_source==="https://www.uklivebrief.co.uk/assets/editorial/uk-spouse-visa-credibility-20261227.jpg" && item.image_credit==='UK Live Brief' && item.image_license==='Original AI-generated editorial illustration' && item.image_ai_generated===true && item.image_rights_verified===true;
  const trustedPhoto=(item)=>{
    if(!item)return null;
    if(approvedFamilyAI(item))return {url:item.image_local,backup:item.image_url,source:item.image_source,artist:item.image_credit,license:item.image_license,alt:item.image_alt,generated:true};
    if(approvedCustodyPhoto(item))return {url:item.image_local,backup:item.image_url,source:item.image_source,artist:item.image_credit,license:item.image_license,alt:item.image_alt,officialCustody:true};
    try{
      const original=new URL(item.image_url),credit=new URL(item.image_source);
      if(original.protocol!=='https:' ||
        !['upload.wikimedia.org','thumb.wikimedia.org'].includes(original.hostname) ||
        credit.protocol!=='https:' || credit.hostname!=='commons.wikimedia.org' ||
        typeof item.image_credit!=='string' || !item.image_credit.trim() ||
        item.image_rights_verified!==true || !credit.pathname.startsWith('/wiki/File:') || !approvedLicence(item))return null;
      return {url:photoLocal(item.image_local)||item.image_url,
        backup:item.image_url,source:item.image_source,artist:item.image_credit,
        license:item.image_license,licenseUrl:item.image_license_url,alt:item.image_alt||
          'Licensed illustrative photograph for a UK news topic; not necessarily an event photo.'};
    }catch{return null;}
  };
  const photoFor=trustedPhoto;
  function imageFor(item){
    const photo=photoFor(item);
    const img=el('img','latest-carousel__image');
    const code=editorial[item.category]||'uk-news';
    const fallback='assets/editorial/'+(item.category==='UK News'?'uklb-latest-news':code)+'.svg';
    img.src=photo?photo.url:fallback;
    img.alt=photo?photo.alt:
      'Conceptual illustration for '+item.category.toLowerCase()+'; not a photograph of this news event';
    img.loading='lazy';img.decoding='async';
    img.addEventListener('error',()=>{
      if(photo && photo.backup && img.src!==photo.backup){
        img.src=photo.backup;
      }else if(photo){
        img.hidden=true;
      }
    });
    return img;
  }
  function buildCard(item,i,total){
    // One native link wraps the entire large card. A tap anywhere opens the
    // UK Live Brief report, while native horizontal swipe remains scrollable.
    // Avoid nested links, click handlers and automatic page navigation.
    const card=el('a','latest-carousel__slide');
    card.href=item.article_path;
    card.dataset.analyticsPosition=String(i+1);
    card.dataset.analyticsCategory=item.category;
    card.setAttribute('aria-roledescription','slide');
    card.setAttribute('aria-label',(
      'Read UK Live Brief news: ')+
      item.title+' — slide '+(i+1)+' of '+total);
    const picture=el('div','latest-carousel__media');
    const image=imageFor(item);
    if(!i)image.loading='eager';
    picture.append(image);
    const artLabel=el('span','latest-carousel__art-note',photoFor(item)?.officialCustody?'OFFICIAL CUSTODY PHOTOGRAPH':photoFor(item)?.generated?'AI-GENERATED EDITORIAL ILLUSTRATION':photoFor(item)?'ILLUSTRATIVE PHOTOGRAPH · NOT EVENT EVIDENCE':'EDITORIAL ILLUSTRATION · NOT EVENT PHOTOGRAPHY');
    picture.append(artLabel);
    const body=el('div','latest-carousel__body');
    const meta=el('div','latest-carousel__meta');
    meta.append(el('span','latest-carousel__category',(fresh?'':item.matched?'TRENDING · ':'DESK PICK · ')+item.category.toUpperCase()));
    meta.append(el('time','latest-carousel__date',timeLabel(item.published_at)));
    body.append(meta);
    const heading=el('h3','latest-carousel__title',item.title);
    body.append(heading);
    const summary=typeof item.abstract==='string'?item.abstract:(typeof item.brief==='string'?item.brief:'');
    if(summary)body.append(el('p','latest-carousel__summary',summary.slice(0,250)));
    body.append(el('span','latest-carousel__publisher','SOURCE: '+(item.source||'UK Live Brief')));
    body.append(el('span','latest-carousel__read',
      'OPEN FULL NEWS STORY ↗'));
    body.append(el('span','latest-carousel__tap-note','TAP OR CLICK ANYWHERE ON THIS NEWS CARD'));
    card.append(picture,body);
    return card;
  }
  function updateCounter(){
    counter.textContent=list.length?String(index+1)+' / '+list.length:'—';
    progress.style.width=list.length?String((index+1)*100/list.length)+'%':'0%';
    // The licence link sits outside the one-click slide to avoid nested links.
    const credit=document.getElementById(fresh?'fresh-carousel-photo-credit':'latest-carousel-photo-credit');
    if(credit){
      const photo=list.length?photoFor(list[index]):null;
      credit.hidden=!photo;
      const old=credit.parentElement.querySelector('.carousel-direct-licence');if(old)old.remove();
      if(photo){
        credit.href=photo.source;
        credit.textContent=photo.officialCustody?'Official custody photograph: Wiltshire Police — used with permission.':photo.generated?'AI-generated editorial illustration · UK Live Brief · Not event photography.':'Illustrative photo (not the actual event): '+photo.artist+' · '+photo.license+' · Original archive photo ↗ (resized/cropped)';
        if(!photo.officialCustody&&!photo.generated&&photo.licenseUrl!==photo.source){
          const licence=el('a','carousel-direct-licence',' · Licence ↗'); licence.href=photo.licenseUrl;licence.target='_blank';licence.rel='noopener noreferrer';credit.after(licence);
        }
      }else{
        credit.removeAttribute('href');
      }
    }
    [...track.children].forEach((card,i)=>{card.tabIndex=i===index?0:-1;});
    previous.disabled=list.length<2;
    next.disabled=list.length<2;
    pauseButton.disabled=list.length<2;
  }
  function moveTo(nextIndex,behavior='smooth'){
    if(!list.length)return;
    index=(nextIndex+list.length)%list.length;
    const slide=track.children[index];
    if(slide)track.scrollTo({left:slide.offsetLeft-track.offsetLeft,behavior});
    updateCounter();
  }
  function stop(){if(timer!==null){window.clearInterval(timer);timer=null;}}
  function canRotate(){return !paused&&!hovered&&!focused&&!document.hidden&&!reduced.matches&&list.length>1;}
  function rotate(){
    stop();
    if(canRotate())timer=window.setInterval(()=>{if(canRotate())moveTo(index+1);},delay);
  }
  function changePause(shouldPause){
    paused=shouldPause;
    pauseButton.setAttribute('aria-pressed',String(paused));
    pauseButton.textContent=paused?'Resume':'Pause';
    rotate();
  }
  function update(items,paths=[],matches=[]){
    const result=slides(items,paths,matches);
    if(!fresh)document.getElementById('latest-carousel-heading').textContent=result.some(x=>x.matched)?'Trending now':'Top stories';
    if(!result.length){
      stop();list=[];index=0;lastSignature='';updateCounter();
      if(fresh){root.hidden=true;document.getElementById('lead-story').hidden=false;}
      else track.replaceChildren(el('p','latest-carousel__loading','Browse the latest reports below.'));
      return;
    }
    if(fresh){document.getElementById('lead-story').hidden=false;root.hidden=false;}
    const signature=result.map(x=>(x.matched?'trend:':'news:')+x.article_path+':'+x.title+':'+x.published_at).join('|');
    if(signature===lastSignature)return;
    const current=paused||focused||hovered?list[index]?.title:null;
    stop();list=result;lastSignature=signature;
    track.replaceChildren(...result.map((item,i)=>buildCard(item,i,result.length)));
    index=Math.max(0,result.findIndex(x=>x.title===current));
    moveTo(index,'instant');
    rotate();
  }
  new ResizeObserver(()=>{if(list.length)moveTo(index,'instant');}).observe(track);
  previous.addEventListener('click',()=>moveTo(index-1));
  next.addEventListener('click',()=>moveTo(index+1));
  pauseButton.addEventListener('click',()=>changePause(!paused));
  track.addEventListener('pointerdown',()=>{hovered=true;rotate();},{passive:true});
  track.addEventListener('pointerup',()=>{hovered=false;rotate();},{passive:true});
  track.addEventListener('pointercancel',()=>{hovered=false;rotate();},{passive:true});
  root.addEventListener('mouseenter',()=>{hovered=true;rotate();});
  root.addEventListener('mouseleave',()=>{hovered=false;rotate();});
  root.addEventListener('focusin',()=>{focused=true;rotate();});
  root.addEventListener('focusout',()=>{
    window.setTimeout(()=>{focused=root.contains(document.activeElement);rotate();},0);
  });
  track.addEventListener('keydown',(e)=>{
    if(e.key==='ArrowRight'){e.preventDefault();moveTo(index+1);}
    if(e.key==='ArrowLeft'){e.preventDefault();moveTo(index-1);}
  });
  track.addEventListener('scroll',()=>{
    if(scrollTick!==null)window.clearTimeout(scrollTick);
    scrollTick=window.setTimeout(()=>{
      const children=[...track.children];
      if(!children.length)return;
      const nearest=children.reduce((best,c,i)=>Math.abs(c.offsetLeft-track.offsetLeft-track.scrollLeft)<Math.abs(children[best].offsetLeft-track.offsetLeft-track.scrollLeft)?i:best,0);
      index=nearest;updateCounter();
    },90);
  },{passive:true});
  document.addEventListener('visibilitychange',rotate);
  reduced.addEventListener('change',rotate);
  window.addEventListener('uklb:feed-updated',(event)=>{
    if(Array.isArray(event.detail?.items))update(fresh?(event.detail.recent||[]):event.detail.items,event.detail.reports,event.detail.matches);
  });
  updateCounter();
});
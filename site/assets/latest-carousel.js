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
  const valid=(item)=>item&&item.editorial_ready===true&&safeLocal(item.article_path)&&
    typeof item.title==='string'&&item.title.length>6&&
    typeof item.published_at==='string'&&Number.isFinite(Date.parse(item.published_at))&&
    typeof item.category==='string'&&Object.hasOwn(editorial,item.category);

  const validTrend=(item)=>{
    if(!item || item.source!=='Google Trends · United Kingdom' ||
       typeof item.title!=='string' || !item.title.trim() || item.title.length>110 ||
       typeof item.published_at!=='string')return false;
    const when=Date.parse(item.published_at);
    const age=Date.now()-when;
    return Number.isFinite(when) && age>=0 && age<=36*60*60*1000;
  };
  function slides(items,trendingSearches=[]){
    // Actual news links stay inside UK Live Brief; no external headline redirects.
    const news=[],seen=new Set();
    for(const story of items.filter(valid).sort((a,b)=>Date.parse(b.published_at)-Date.parse(a.published_at))){
      if(story.category==='Traffic'||Date.parse(story.published_at)>Date.now()||!isFeatureCandidate(story))continue;
      if(seen.has(story.article_path))continue;
      seen.add(story.article_path);news.push(story);
      if(news.length===12)break;
    }
    if(fresh)return news;
    // Google Trends reveals search demand; it is never labelled as verified news.
    const trends=[],topics=new Set();
    for(const term of (Array.isArray(trendingSearches)?trendingSearches:[])){
      if(!validTrend(term))continue;
      const key=term.title.trim().toLocaleLowerCase('en-GB');
      if(topics.has(key))continue;
      topics.add(key);
      trends.push({
        title:term.title.trim(),source:'Google Trends UK',
        category:'UK SEARCH TREND',published_at:term.published_at,
        article_path:'categories/trending.html#trend-'+encodeURIComponent(term.title.trim()),
        trend:true,
        abstract:'People in the UK are searching for this topic. Search activity does not verify an event or a news claim.'
      });
      if(trends.length===10)break;
    }
    return trends;
  }
  // Only use photos already licence-checked by the UK Live Brief source
  // collector. Cached local WebP images retain the Commons source credit.
  const photoLocal=(path)=>typeof path==='string' &&
    /^assets\/news-photos\/[0-9a-f]{16}[.]webp$/.test(path)?path:'';
  const trustedPhoto=(item)=>{
    if(!item || item.trend)return null;
    try{
      const original=new URL(item.image_url),credit=new URL(item.image_source);
      if(original.protocol!=='https:' ||
        !['upload.wikimedia.org','thumb.wikimedia.org'].includes(original.hostname) ||
        credit.protocol!=='https:' || credit.hostname!=='commons.wikimedia.org' ||
        typeof item.image_credit!=='string' || !item.image_credit.trim() ||
        typeof item.image_license!=='string' || !item.image_license.trim())return null;
      return {url:photoLocal(item.image_local)||item.image_url,
        backup:item.image_url,source:item.image_source,artist:item.image_credit,
        license:item.image_license,alt:item.image_alt||
          'Licensed illustrative photograph for a UK news topic; not necessarily an event photo.'};
    }catch{return null;}
  };
  // Subject-neutral image for UK search-trend cards, sourced from Commons.
  // Never suggest a trend has independent news-event photography.
  const UK_TRENDS_PHOTO={
    url:'https://thumb.wikimedia.org/wikipedia/commons/thumb/4/48/Westminster_palace.jpg/960px-Westminster_palace.jpg',
    backup:null,
    source:'https://commons.wikimedia.org/wiki/File:Westminster_palace.jpg',
    artist:'DaniKauf',license:'CC BY-SA 3.0',
    alt:'Illustrative photo of the Palace of Westminster, unrelated to the reported search term.'
  };
  const photoFor=(item)=>trustedPhoto(item)||(item.trend?UK_TRENDS_PHOTO:null);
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
      }else if(!img.src.endsWith('/uk-news.svg')){
        img.src='assets/editorial/uk-news.svg';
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
    // Hash public trending labels so no free-form search text enters custom analytics fields.
    if(item.trend){let h=2166136261;for(const c of item.title){h=Math.imul(h^c.charCodeAt(0),16777619);}card.dataset.analyticsTrendId='trend-'+(h>>>0).toString(16);}
    card.setAttribute('aria-roledescription','slide');
    card.setAttribute('aria-label',(
      item.trend?'Explore UK search trend: ':'Read UK Live Brief news: ')+
      item.title+' — slide '+(i+1)+' of '+total);
    const picture=el('div','latest-carousel__media');
    const image=imageFor(item);
    if(!i)image.loading='eager';
    picture.append(image);
    if(item.trend)picture.append(el('span','trend-number',String(i+1).padStart(2,'0')));
    const artLabel=el('span','latest-carousel__art-note',photoFor(item)?'ILLUSTRATIVE PHOTOGRAPH · NOT EVENT EVIDENCE':'EDITORIAL ILLUSTRATION · NOT EVENT PHOTOGRAPHY');
    if(item.trend)artLabel.textContent='UK SEARCH INTEREST · NOT VERIFIED NEWS';
    picture.append(artLabel);
    const body=el('div','latest-carousel__body');
    const meta=el('div','latest-carousel__meta');
    meta.append(el('span','latest-carousel__category',item.category.toUpperCase()));
    meta.append(el('time','latest-carousel__date',timeLabel(item.published_at)));
    body.append(meta);
    const heading=el('h3','latest-carousel__title',item.title);
    body.append(heading);
    const summary=typeof item.abstract==='string'?item.abstract:(typeof item.brief==='string'?item.brief:'');
    if(summary)body.append(el('p','latest-carousel__summary',summary.slice(0,250)));
    body.append(el('span','latest-carousel__publisher','SOURCE: '+(item.source||'UK Live Brief')));
    body.append(el('span','latest-carousel__read',
      item.trend?'OPEN UK TRENDING NEWS ↗':'OPEN FULL NEWS STORY ↗'));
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
      if(photo){
        credit.href=photo.source;
        credit.textContent='Illustrative photo: '+photo.artist+' · '+photo.license+' · Commons credit ↗';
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
  function update(items,trendingSearches=[]){
    const result=slides(items,trendingSearches);
    if(!result.length){
      stop();list=[];index=0;lastSignature='';updateCounter();
      if(fresh){root.hidden=true;document.getElementById('lead-story').hidden=false;}
      else track.replaceChildren(el('p','latest-carousel__loading','No recent UK search data available. Check back after the next refresh.'));
      return;
    }
    if(fresh){document.getElementById('lead-story').hidden=true;root.hidden=false;}
    const signature=result.map(x=>(x.trend?'trend:':'news:')+x.article_path+':'+x.title+':'+x.published_at).join('|');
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
    if(Array.isArray(event.detail?.items))update(event.detail.items,event.detail.trendingSearches);
  });
  updateCounter();
});
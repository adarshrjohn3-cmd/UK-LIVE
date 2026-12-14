'use strict';
/* UK Live Brief — source-linked mobile-swipe news carousel.
   Every slide is an actual on-site article, with conceptual art instead of
   potentially misattributed photos of private people. No automatic page redirects. */
(() => {
  const root=document.getElementById('latest-carousel');
  const track=document.getElementById('latest-carousel-track');
  if(!root || !track)return;
  const counter=document.getElementById('latest-carousel-counter');
  const progress=document.getElementById('latest-carousel-progress');
  const pauseButton=document.getElementById('latest-carousel-pause');
  const previous=document.getElementById('latest-carousel-prev');
  const next=document.getElementById('latest-carousel-next');
  const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
  // Each slide advances after seven seconds unless the visitor pauses it.
  const delay=7000;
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
      if(story.article_path==='stories/who-gave-them-my-number-uk-nuisance-calls-data-brokers.html')continue;
      if(seen.has(story.article_path))continue;
      seen.add(story.article_path);news.push(story);
      if(news.length===6)break;
    }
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
        article_path:'categories/trending.html',
        trend:true,
        abstract:'People in the UK are searching for this topic. Search activity does not verify an event or a news claim.'
      });
      if(trends.length===2)break;
    }
    const chosen=[];
    for(let i=0;i<news.length;i++){
      chosen.push(news[i]);
      if((i===0||i===2) && trends.length)chosen.push(trends.shift());
    }
    // When there are no full news reports, show fresh search interests only.
    return chosen.length?chosen:trends;
  }
  function imageFor(item){
    const code=editorial[item.category]||'uk-news';
    const img=el('img','latest-carousel__image');
    img.src='assets/editorial/'+(item.category==='UK News'?'uklb-latest-news':code)+'.svg';
    img.alt=item.trend?'Conceptual illustration of UK search trends, not evidence of a news event':
      'Conceptual illustration for '+item.category.toLowerCase()+'; not a photograph of this news event';
    img.loading='lazy';img.decoding='async';
    img.addEventListener('error',()=>{if(!img.src.endsWith('/uk-news.svg'))img.src='assets/editorial/uk-news.svg';},{once:true});
    return img;
  }
  function buildCard(item,i,total){
    const article=el('article','latest-carousel__slide');
    article.setAttribute('aria-roledescription','slide');
    article.setAttribute('aria-label',String(i+1)+' of '+total);
    const picture=el('a','latest-carousel__media');
    picture.href=item.article_path;
    picture.append(imageFor(item));
    const artLabel=el('span','latest-carousel__art-note','EDITORIAL ILLUSTRATION · NOT EVENT PHOTOGRAPHY');
    artLabel.textContent=item.trend?'GOOGLE SEARCH TREND · NOT A VERIFIED NEWS EVENT':artLabel.textContent;
    picture.append(artLabel);
    const body=el('div','latest-carousel__body');
    const meta=el('div','latest-carousel__meta');
    meta.append(el('span','latest-carousel__category',item.category.toUpperCase()));
    meta.append(el('time','latest-carousel__date',timeLabel(item.published_at)));
    body.append(meta);
    const heading=el('h3','latest-carousel__title');
    const a=el('a','',item.title);
    a.href=item.article_path;heading.append(a);body.append(heading);
    const text=typeof item.abstract==='string'?item.abstract:(typeof item.brief==='string'?item.brief:'');
    if(text)body.append(el('p','latest-carousel__summary',text.slice(0,225)));
    body.append(el('span','latest-carousel__publisher',item.source||'UK Live Brief'));
    const cta=el('a','latest-carousel__read',item.trend?'EXPLORE UK SEARCH TRENDS ↗':'READ NEWS ON UK LIVE BRIEF ↗');
    cta.href=item.article_path;body.append(cta);
    article.append(picture,body);
    return article;
  }
  function updateCounter(){
    counter.textContent=list.length?String(index+1)+' / '+list.length:'—';
    progress.style.width=list.length?String((index+1)*100/list.length)+'%':'0%';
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
    pauseButton.textContent=paused?'Resume autoplay':'Pause autoplay';
    rotate();
  }
  function update(items,trendingSearches=[]){
    const result=slides(items,trendingSearches);
    if(!result.length)return;
    const signature=result.map(x=>(x.trend?'trend:':'news:')+x.article_path+':'+x.title+':'+x.published_at).join('|');
    if(signature===lastSignature)return;
    const current=list[index]?.title;
    stop();list=result;lastSignature=signature;
    track.replaceChildren(...result.map((item,i)=>buildCard(item,i,result.length)));
    index=Math.max(0,result.findIndex(x=>x.title===current));
    moveTo(index,'instant');
    rotate();
  }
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
})();

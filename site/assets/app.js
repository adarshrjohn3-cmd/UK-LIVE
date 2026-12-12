'use strict';

const ACCEPTED_HOSTS = new Set(['gov.uk', 'www.gov.uk', 'filmoria.co.uk', 'www.filmoria.co.uk', 'legislation.gov.uk', 'www.legislation.gov.uk', 'film-news.co.uk', 'www.film-news.co.uk', 'tfl.gov.uk', 'www.tfl.gov.uk', 'www.ons.gov.uk', 'ons.gov.uk']);
const MAX_PER_PAGE = 9;
let articles = [];
let category = 'All';
let searchTerm = '';
let visibleLimit = MAX_PER_PAGE;
let mostRecentFeed = null;
let feedLoading = false;
let feedLoaded = false;

const byId = id => document.getElementById(id);
function safeSource(url) {
  try { const parsed = new URL(url); return parsed.protocol === 'https:' && ACCEPTED_HOSTS.has(parsed.hostname); }
  catch { return false; }
}
function readableDate(value, long = false) {
  const date = new Date(value);
  if (!Number.isFinite(date.valueOf())) return 'DATE UNAVAILABLE';
  return new Intl.DateTimeFormat('en-GB', long ?
    {day:'numeric', month:'long', year:'numeric', timeZone:'Europe/London'} :
    {day:'numeric', month:'short', year:'numeric', timeZone:'Europe/London'}).format(date);
}
function make(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}
function localArticle(item) {
  return typeof item.article_path==='string' && /^stories\/[a-z0-9-]+\.html$/.test(item.article_path) ? item.article_path : null;
}
function addSourceLink(container, item, label = 'READ ARTICLE ON UK LIVE BRIEF') {
  const link = make('a', label + ' ↗');
  const local=localArticle(item);
  link.href = local || item.url;
  if(!local){link.target='_blank';link.rel='noopener noreferrer';}
  container.append(link);
  return link;
}

const PHOTO_HOSTS=new Set(['upload.wikimedia.org','thumb.wikimedia.org']);
const RULE_HOSTS=new Set(['www.gov.uk','gov.uk','www.legislation.gov.uk','legislation.gov.uk','assets.publishing.service.gov.uk']);
function validPhoto(story){
  try{
    const u=new URL(story.image_url),s=new URL(story.image_source);
    return u.protocol==='https:'&&PHOTO_HOSTS.has(u.hostname)&&
       s.protocol==='https:'&&s.hostname==='commons.wikimedia.org'&&
       typeof story.image_license==='string'&&typeof story.image_credit==='string';
  }catch{return false}
}
function safeRuleUrl(url){
  try{const u=new URL(url);return u.protocol==='https:'&&RULE_HOSTS.has(u.hostname)}catch{return false}
}
function editorialIllustration(story){
  // These drawings are topic symbols, never photos or evidence of an event.
  const title=String(story.title||'').toLowerCase();
  const category=String(story.category||'');
  if(/\b(rail|railway|train|station|transport|traffic|flight|road|bus|airport)\b/.test(title))return 'traffic';
  if(/\b(visa|immigration|asylum|migrant|passport|border|settlement)\b/.test(title))return 'immigration';
  if(/\b(court|criminal|fraud|convict|jail|prison|sentence|judg|legislation|law|rule)\b/.test(title))return 'rule-changes';
  if(category==='Entertainment')return 'entertainment';
  if(category==='Business'||/\b(economy|funding|enterprise|business|investment)\b/.test(title))return 'business';
  return {'Immigration':'immigration','Rule Changes':'rule-changes','Traffic':'traffic','UK News':'uk-news'}[category]||'uk-news';
}
function editorialImage(story) {
  const img=make('img');
  img.src='assets/editorial/'+editorialIllustration(story)+'.svg';
  img.alt='AI-generated editorial illustration — a symbolic topic image, not a photograph of the reported event.';
  img.loading='lazy';
  img.decoding='async';
  return img;
}
function editorialCaption() {
  return make('figcaption','AI-generated editorial illustration · Not a photograph of the event','story-photo__credit story-photo__credit--ai');
}
function storyFallback(story) {
  const fallback=make('div',undefined,'story-photo__fallback story-photo__fallback--'+story.category.replace(/\s+/g,'-'));
  fallback.setAttribute('role','img');
  fallback.setAttribute('aria-label','UK Live Brief topic illustration, not a photograph of this event');
  fallback.append(make('span','UK LIVE BRIEF'),make('strong',story.category));
  return fallback;
}
function storyPhotograph(story){
  if(!validPhoto(story)){
    const figure=make('figure',undefined,'story-photo story-photo--ai');
    figure.append(editorialImage(story), editorialCaption());
    return figure;
  }
  const figure=make('figure',undefined,'story-photo');
  const image=make('img');
  image.src=story.image_url;
  image.alt=story.image_alt||'Illustrative photograph; not a depiction of this exact story.';
  image.loading='lazy';image.decoding='async';image.referrerPolicy='no-referrer';
  image.onerror=()=>{const fallback=editorialImage(story);fallback.onerror=()=>fallback.remove();image.replaceWith(fallback);};
  const caption=make('figcaption',undefined,'story-photo__credit');
  caption.append(make('span','Illustrative photo · '+story.image_credit+' · '+story.image_license+' · '));
  const a=make('a','Credits & licence ↗');a.href=story.image_source;a.target='_blank';a.rel='noopener noreferrer';caption.append(a);
  figure.append(image,caption);
  return figure;
}
function renderTodayRules(feed){
  const container=byId('today-rule-cards');
  const empty=byId('today-rule-empty');
  const label=byId('today-rule-date');
  if(!container||!empty||!label)return;
  container.replaceChildren();
  const dateParts=Object.fromEntries(new Intl.DateTimeFormat('en-GB',{year:'numeric',month:'2-digit',day:'2-digit',timeZone:'Europe/London'}).formatToParts(new Date()).filter(p=>p.type!=='literal').map(p=>[p.type,p.value]));
  const today=dateParts.year+'-'+dateParts.month+'-'+dateParts.day;
  const items=feed.today_rule_date===today&&Array.isArray(feed.today_rule_changes)?feed.today_rule_changes:[];
  label.textContent=new Intl.DateTimeFormat('en-GB',{weekday:'short',day:'numeric',month:'long',year:'numeric',timeZone:'Europe/London'}).format(new Date()).toUpperCase();
  for(const rule of items.slice(0,8)){
    if(!rule||!safeRuleUrl(rule.url))continue;
    const article=make('article',undefined,'today-rule');
    const status=make('span',rule.status||'Newly published · check commencement','today-rule__status');
    const local=localArticle(rule);
    const heading=make('h3');
    const headlink=make('a',rule.title||'Official rule update');headlink.href=local||rule.url;
    if(!local){headlink.target='_blank';headlink.rel='noopener noreferrer';}
    heading.append(headlink);
    article.append(status,heading,make('p',rule.detail||'Read the summary for the key facts and source document.'));
    const source=make('a',local?'READ SIMPLE NEWS BRIEF ↗':'READ OFFICIAL DOCUMENT ↗','today-rule__link');
    source.href=local||rule.url;
    if(!local){source.target='_blank';source.rel='noopener noreferrer';}
    article.append(source);container.append(article);
  }
  empty.hidden=container.children.length>0;
}

function removeBusinessDuplicates(items) {
  const businessUrls=new Set(items.filter(x=>x.category==='Business').map(x=>x.url.replace(/\/$/,'')));
  return items.filter(x=>x.category!=='UK News' || !businessUrls.has(x.url.replace(/\/$/,'')));
}
function filteredArticles() {
  let items=articles.filter(item => (category === 'All' || item.category === category) &&
    (item.title.toLowerCase().includes(searchTerm) || item.source.toLowerCase().includes(searchTerm) || (item.abstract||'').toLowerCase().includes(searchTerm)));
  if(category==='All') items=removeBusinessDuplicates(items.filter(x=>x.editorial_ready===true));
  if(category !== 'All' || searchTerm) return items;
  const grouped=['UK News','Immigration','Business','Rule Changes','Entertainment','Traffic'];
  const groups=grouped.map(c=>items.filter(x=>x.category===c));
  const out=[];let more=true;
  while(more){more=false;for(const group of groups){if(group.length){out.push(group.shift());more=true;}}}
  return out;
}
function renderCard(item, i) {
  const card = make('article', undefined, 'story-card');
  const meta = make('div', undefined, 'story-card__meta');
  meta.append(make('span', item.category.toUpperCase(), 'story-card__category'),
              make('span', readableDate(item.published_at), 'story-card__date'));
  card.append(meta);
  const photo=storyPhotograph(item);
  if(photo)card.append(photo);
  else card.append(storyFallback(item));
  card.append(make('span', String(i + 1).padStart(2,'0'), 'story-card__index'));
  const h3 = make('h3');
  const link = make('a', item.title);
  link.href = localArticle(item) || item.url;
  if(!localArticle(item)){link.target='_blank';link.rel='noopener noreferrer';}
  h3.append(link); card.append(h3);
  const note = make('p', item.abstract || item.brief || item.note || 'Open the original publication for the supporting information.');
  card.append(note);
  const foot = make('div',undefined,'story-card__foot');
  foot.append(make('span', item.source));
  const footLinks=make('span',undefined,'story-card__foot-links');
  addSourceLink(footLinks,item,item.editorial_ready===true?'READ REPORT':'VIEW SOURCE UPDATE');
  const originalLabel=item.source==='Film-News.co.uk'?'Read the full article at Film-News.co.uk ↗':
    item.source==='Filmoria'?'Read the full story at Filmoria ↗':'ORIGINAL SOURCE ↗';
  const primary=make('a',originalLabel);
  primary.href=item.url;
  primary.target='_blank';
  primary.rel='noopener noreferrer';
  primary.setAttribute('aria-label','Read the original source: '+item.source);
  footLinks.append(primary);
  if(item.category==='Traffic'&&item.source==='Transport for London'){
    const credit=make('a','Powered by TfL Open Data');
    credit.href='https://tfl.gov.uk/info-for/open-data-users';
    credit.target='_blank';credit.rel='noopener noreferrer';
    footLinks.append(credit);
  }
  foot.append(footLinks);
  card.append(foot);
  return card;
}
function renderList() {
  const matching = filteredArticles();
  const grid = byId('news-grid');
  grid.replaceChildren();
  matching.slice(0, visibleLimit).forEach((item,i)=>grid.append(renderCard(item,i)));
  byId('news-empty').hidden = matching.length !== 0;
  if(!matching.length)byId('news-empty').textContent='No current evidence-backed news articles match this selection. Browse our official source updates by section.';
  const more = byId('load-more');
  more.hidden = matching.length <= visibleLimit;
  more.textContent = 'LOAD MORE STORIES ↓';
}

// Static, screen-reader-friendly headline strip. No automatically moving marquee
// and no "breaking" label unless independently verified.
// Newspaper desk grid: the latest real source-linked reports, not invented news.
function renderDeskHighlights(items) {
  const root=byId('desk-highlights');
  if (!root) return;
  const desks=[
    {label:'01 / UK NEWS',heading:'National headlines',url:'categories/uk-news.html',
      test:x=>x.category==='UK News'},
    {label:'02 / POLICY',heading:'Immigration & rules',url:'categories/immigration.html',
      test:x=>x.category==='Immigration'||x.category==='Rule Changes'},
    {label:'03 / BUSINESS',heading:'Enterprise & economy',url:'categories/business.html',
      test:x=>x.category==='Business'||x.source==='Office for National Statistics'},
    {label:'04 / MORE NEWS',heading:'More verified reports',url:'categories/topics.html',
      test:x=>isFeatureCandidate(x)}
  ];
  const selected=new Set();
  root.replaceChildren();
  desks.forEach(desk=>{
    const column=make('section',undefined,'newspaper-desks__column');
    const label=make('span',desk.label,'newspaper-desks__label');
    column.append(label);
    const h3=make('h3');
    const title=make('a',desk.heading);
    title.href=desk.url;
    h3.append(title);
    column.append(h3);
    const candidates=items.filter(desk.test)
      .filter(x=>isFeatureCandidate(x) ||
                 (desk.label==='02 / POLICY'&&x.category==='Rule Changes'))
      .filter(x=>!selected.has(x.url));
    // Give policy, economy and culture/travel each a real mix of subjects
    // instead of allowing a high-frequency feed to occupy both headlines.
    const preferred={
      '02 / POLICY':[x=>x.category==='Immigration',x=>x.category==='Rule Changes'],
      '03 / BUSINESS':[x=>x.category==='Business',x=>x.source==='Office for National Statistics'],
      '04 / MORE NEWS':[isFeatureCandidate]
    }[desk.label]||[];
    const relevant=[];
    for(const match of preferred){
      const story=candidates.find(x=>match(x)&&!relevant.includes(x));
      if(story)relevant.push(story);
    }
    for(const story of candidates){
      if(relevant.length>=2)break;
      if(!relevant.includes(story))relevant.push(story);
    }
    if(!relevant.length)column.append(make('p','No recent verified reports for this desk.','newspaper-desks__empty'));
    for(const story of relevant){
      selected.add(story.url);
      const piece=make('article',undefined,'newspaper-desks__item');
      piece.append(make('span',readableDate(story.published_at)+' · '+story.source,'newspaper-desks__meta'));
      const headline=make('h4');
      const a=make('a',story.title);
      const local=localArticle(story);
      a.href=local||story.url;
      if(!local){a.target='_blank';a.rel='noopener noreferrer';}
      headline.append(a);
      piece.append(headline);
      column.append(piece);
    }
    const more=make('a','MORE FROM THIS DESK ↗','newspaper-desks__more');
    more.href=desk.url;
    column.append(more);
    root.append(column);
  });
}

function renderHeadlineStrip(items) {
  const bar=byId('news-alert-bar'), region=byId('news-alert-items');
  if(!bar||!region)return;
  const recent=items.filter(isFeatureCandidate)
    .filter((x,i,arr)=>arr.findIndex(y=>y.url===x.url)===i).slice(0,5);
  region.replaceChildren();
  for(const item of recent){
    const link=make('a',item.title,'news-alert-bar__item');
    const local=localArticle(item);
    link.href=local||item.url;
    if(!local){link.target='_blank';link.rel='noopener noreferrer';}
    region.append(link);
  }
  bar.hidden=recent.length===0;
}
function headlineThumb(item){
  const thumb=make('span',undefined,'top-headline__thumb top-headline__thumb--'+item.category.replace(/\s+/g,'-'));
  if(validPhoto(item)){
    const img=make('img');
    img.src=item.image_url;img.alt='';img.loading='lazy';img.decoding='async';img.referrerPolicy='no-referrer';
    img.onerror=()=>img.remove();
    thumb.append(img);
  } else {
    const img=editorialImage(item);
    img.alt=''; // The linked headline immediately alongside describes this image.
    thumb.append(img);
    thumb.classList.add('top-headline__thumb--ai');
  }
  return thumb;
}
function isFeatureCandidate(item) {
  return item.editorial_ready===true && item.category!=='Traffic' &&
    !/^(Guidance:|Policy paper:|Form:|Collection:|Register of licensed sponsors|Immigration Rules$|HMRC manuals$)/i.test(item.title) &&
    !/\/\d{4}\/\d{4}$/.test(item.title);
}

function renderLead() {
  const homepage=removeBusinessDuplicates(articles.filter(isFeatureCandidate));
  // Lead with the most recent evidence-backed article, not an older story solely because it has a photo.
  const first = homepage[0];
  if (!first) { byId('top-headlines').replaceChildren(make('p','Updates are temporarily unavailable. Check the official links below.','headline-placeholder')); return; }
  const heroArt=byId('lead-story-art');
  const heroCredit=byId('lead-photo-credit');
  const heroPanel=byId('lead-story');
  if(heroArt&&heroCredit&&heroPanel){
    heroArt.querySelectorAll('img').forEach(img=>img.remove());
    heroCredit.replaceChildren();
    heroPanel.classList.remove('lead-story--photo');
    if(validPhoto(first)){
      const img=make('img');
      img.src=first.image_url;
      img.alt=first.image_alt||'Illustrative photo related to the news category';
      img.decoding='async';
      img.referrerPolicy='no-referrer';
      img.onerror=()=>{img.remove();heroPanel.classList.remove('lead-story--photo');heroCredit.replaceChildren()};
      heroArt.prepend(img);
      heroPanel.classList.add('lead-story--photo');
      heroCredit.append(make('span','Illustrative · '+first.image_credit+' · '+first.image_license+' · '));
      const a=make('a','Photo credits ↗');
      a.href=first.image_source;a.target='_blank';a.rel='noopener noreferrer';heroCredit.append(a);
    } else {
      const img=editorialImage(first);
      img.loading='eager';
      heroArt.prepend(img);
      heroPanel.classList.add('lead-story--photo');
      heroCredit.append(make('span','AI-generated editorial illustration · Not an event photograph'));
    }
  }
  const leadTitle=byId('lead-title');
  const leadHeadline=make('a',first.title);
  leadHeadline.href=localArticle(first)||first.url;
  if(!localArticle(first)){leadHeadline.target='_blank';leadHeadline.rel='noopener noreferrer';}
  leadTitle.replaceChildren(leadHeadline);
  byId('lead-date').textContent = 'SOURCE PUBLISHED ' + readableDate(first.published_at).toUpperCase();
  byId('lead-kind').textContent = first.kind || 'GOV.UK UPDATE';
  byId('lead-summary').textContent = first.abstract || first.brief || first.note || 'Open our story to see the original source and supporting details.';
  const leadLink = byId('lead-link'); leadLink.href = localArticle(first) || first.url;
  if(localArticle(first)){leadLink.removeAttribute('target');leadLink.removeAttribute('rel');leadLink.firstChild.textContent='READ EASY NEWS BRIEF ';}
  const parent=byId('top-headlines'); parent.replaceChildren();
  const rest=homepage.filter(x=>x.url!==first.url&&isFeatureCandidate(x)).slice(0,4);
  if (!rest.length) {parent.append(make('p','More source-linked headlines will appear after the next update.','headline-placeholder'));return;}
  rest.forEach((item,i)=>{
    const box=make('article',undefined,'top-headline');
    box.append(headlineThumb(item));
    const inner=make('div');
    inner.append(make('span',item.category.toUpperCase()+'  /  '+readableDate(item.published_at),'top-headline__meta'));
    const title=make('h3'),a=make('a',item.title);a.href=localArticle(item)||item.url;if(!localArticle(item)){a.target='_blank';a.rel='noopener noreferrer';}title.append(a);inner.append(title);
    if(validPhoto(item)){
      const credit=make('small','Illustrative photo: '+item.image_credit+' · '+item.image_license+' · ','top-headline__image-credit');
      const source=make('a','Image licence ↗');source.href=item.image_source;
      source.target='_blank';source.rel='noopener noreferrer';credit.append(source);inner.append(credit);
    } else {
      inner.append(make('small','AI-generated illustration · Not an event photograph','top-headline__image-credit'));
    }
    box.append(inner);parent.append(box);
  });
}
function refreshCounts(){
  const unique=removeBusinessDuplicates(articles.filter(isFeatureCandidate));
  byId('story-count').textContent=unique.length;
  byId('count-all').textContent=unique.length;
  byId('count-business').textContent=articles.filter(x=>x.category==='Business').length;
  byId('count-immigration').textContent=articles.filter(x=>x.category==='Immigration').length;
  byId('count-entertainment').textContent=articles.filter(x=>x.category==='Entertainment').length;
  byId('count-uknews').textContent=articles.filter(x=>x.category==='UK News').length;
  byId('count-rules').textContent=articles.filter(x=>x.category==='Rule Changes').length;
  byId('count-traffic').textContent=articles.filter(x=>x.category==='Traffic').length;
}
function setup(){
  const now=new Date();
  byId('current-date').textContent = new Intl.DateTimeFormat('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric',timeZone:'Europe/London'}).format(now).toUpperCase();
  byId('copyright-year').textContent = new Intl.DateTimeFormat('en-GB',{year:'numeric',timeZone:'Europe/London'}).format(now);
  document.querySelectorAll('.filter').forEach(button=>button.addEventListener('click',()=>{
    category=button.dataset.category;
    visibleLimit=MAX_PER_PAGE;
    document.querySelectorAll('.filter').forEach(item=>{const selected=item===button;item.classList.toggle('active',selected);item.setAttribute('aria-pressed',String(selected));});
    renderList();
  }));
  document.querySelectorAll('[data-jump-category]').forEach(link=>link.addEventListener('click',()=>{
    const next=link.dataset.jumpCategory;
    const button=Array.from(document.querySelectorAll('.filter')).find(x=>x.dataset.category===next);
    if(button)button.click();
  }));
  byId('news-search').addEventListener('input',e=>{searchTerm=e.target.value.trim().toLowerCase();visibleLimit=MAX_PER_PAGE;renderList();});
  byId('load-more').addEventListener('click',()=>{visibleLimit+=MAX_PER_PAGE;renderList();});
  loadLatestNews();
  // Check the published JSON periodically without reloading the visitor's page.
  // Source collection and deployment run separately and are best effort.
  setInterval(() => {
    if (document.visibilityState === 'visible') loadLatestNews();
  }, 120000);
}
function loadLatestNews(){
  if(feedLoading)return;
  feedLoading=true;
  // Fresh query avoids keeping a stale CDN/browser JSON object in a long-lived tab.
  fetch('data/news.json?edition='+Date.now(),{cache:'no-store'}).then(response=>{
    if (!response.ok) throw Error('Unable to retrieve news feed');
    return response.json();
  }).then(feed=>{
    if(!feed || !Array.isArray(feed.items))throw Error('Invalid feed');
    const generation=(typeof feed.generated_at==='string' && !Number.isNaN(Date.parse(feed.generated_at)))
      ? feed.generated_at : null;
    // Do not replace the working feed with undated or older published content.
    if(feedLoaded && (!generation || (mostRecentFeed && Date.parse(generation)<=Date.parse(mostRecentFeed))))return;
    const filtered=feed.items
      .filter(x=>x&&typeof x.title==='string'&&typeof x.source==='string'&&typeof x.published_at==='string'&&safeSource(x.url)&&['Immigration','UK News','Rule Changes','Entertainment','Traffic','Business'].includes(x.category))
      .sort((a,b)=>Date.parse(b.published_at)-Date.parse(a.published_at));
    if(!filtered.length && feedLoaded)return;
    articles=filtered;
    feedLoaded=true;
    mostRecentFeed=generation;
    const stamp=generation?new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit',timeZone:'Europe/London',hour12:false}).format(new Date(generation)):null;
    byId('feed-status').textContent=stamp
      ? 'Last source check: '+stamp+' UK'+(feed.sources_warning?' · Some sources unavailable':'')+' · Auto-refresh on this page'
      : 'Source feed awaiting a dated update';
    if(feed.entertainment_enabled && byId('entertainment-status'))byId('entertainment-status').textContent='Film-News.co.uk source-linked entertainment headlines update automatically.';
    renderTodayRules(feed);
    const editionItems=removeBusinessDuplicates(articles);
    refreshCounts();renderHeadlineStrip(editionItems);renderDeskHighlights(editionItems);renderLead();renderList();
  }).catch(()=>{
    // Keep last known good news on a temporary network failure.
    if(feedLoaded){
      byId('feed-status').textContent='Showing last verified source check · Refresh temporarily unavailable';
      return;
    }
    byId('feed-status').textContent='Feed temporarily unavailable · Use official sources below';
    const desks=byId('desk-highlights');
    if(desks)desks.replaceChildren(make('p','News updates are temporarily unavailable. Browse our sourced sections below.','newspaper-desks__pending'));
    renderTodayRules({});
    byId('top-headlines').replaceChildren(make('p','We could not load the feed. Use the official government guides below.','headline-placeholder'));
    byId('news-grid').replaceChildren();
    byId('news-empty').hidden=false;
    byId('news-empty').textContent='The source-linked news feed is temporarily unavailable.';
  }).finally(()=>{feedLoading=false;});
}
document.addEventListener('DOMContentLoaded',setup);
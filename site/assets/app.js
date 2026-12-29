'use strict';

const ACCEPTED_HOSTS = new Set(['gov.uk', 'www.gov.uk', 'assets.publishing.service.gov.uk', 'www.ofcom.org.uk', 'ofcom.org.uk', 'legislation.gov.uk', 'www.legislation.gov.uk', 'tfl.gov.uk', 'www.tfl.gov.uk', 'www.ons.gov.uk', 'ons.gov.uk', 'ico.org.uk', 'www.ico.org.uk', 'www.parliament.uk', 'bills.parliament.uk', 'commonslibrary.parliament.uk', 'committees.parliament.uk']);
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
  try { const parsed = new URL(url); return parsed.protocol === 'https:' && (ACCEPTED_HOSTS.has(parsed.hostname) || parsed.href === "https://apnews.com/article/avengers-doomsday-box-office-7b9788518b04a9642e8fc959bfa364e9" || parsed.href === "https://www.sacnilk.com/quicknews/King_2026_Box_Office_Collection_Day_6" || parsed.href === "https://www.netflix.com/tudum/articles/narnia-release-date" || parsed.href === "https://weather.metoffice.gov.uk/forecast/uk?playlistVideoId=6264452258001" || parsed.href === "https://www.nationalrail.co.uk/dolphinjunction/" || parsed.href === "https://www.psni.police.uk/latest-news/appeal-information-whereabouts-man-derrylondonderry" || parsed.href === "https://reporting.psni.police.uk/appeals" || parsed.href === "https://trafficwatchni.com/twni/traffic-news" || parsed.href === "https://www.psni.police.uk/latest-news/police-confirm-name-man-who-died-carrickfergus-collision" || parsed.href === "https://news.met.police.uk/news/kidnap-gang-jailed-for-more-than-30-years-516530" || parsed.href === "https://news.met.police.uk/news/victim-named-in-croydon-fatal-collision-as-detectives-renew-appeal-516536" || parsed.href === "https://www.psni.police.uk/latest-news/reminder-keep-your-home-protected-christmas" || parsed.href === "https://news.met.police.uk/news/independent-investigation-launched-following-fatal-collision-516537" || parsed.href === "https://news.met.police.uk/news/arrest-made-in-greenwich-murder-investigation-516538" || parsed.href === "https://www.psni.police.uk/latest-news/police-scene-dunmurry-house-fire" || parsed.href === "https://www.reuters.com/business/media-telecom/clint-eastwood-famed-tough-guy-actor-oscar-winning-director-dies-96-2026-12-23/" || parsed.href === 'https://www.psni.police.uk/latest-news/man-aged-60s-sadly-dies-following-carrickfergus-collision' || parsed.href === 'https://www.psni.police.uk/latest-news/man-charged-following-reports-armed-men-coalisland' || parsed.href === 'https://guildhe.ac.uk/news-and-policy-insights/guildhe-raises-concerns-around-earned-settlement-reforms-joint-sector' || parsed.href === 'https://www.president.gov.ua/en/news/vdalosya-uzgoditi-pripinennya-vognyu-na-tri-periodi-rizdvo-n-107821' || parsed.href === 'https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/12/Statistical-commentary-November-2026-SQ21fr.pdf' || parsed.href === 'https://www.aol.com/articles/reform-ban-visas-migrant-crime-220000000.html' || parsed.href === 'https://www.wiltshire.police.uk/news/wiltshire/news/2026/november-2026/four-men-found-guilty-of-raping-or-sexually-assaulting-joanne-young/'); }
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
const approvedCustodyPhoto=(story)=>story?.article_path==='stories/philip-young-life-sentence-24-year-minimum-december-2026.html' && story.image_local==='assets/editorial/philip-young-wiltshire-police.jpg' && story.image_url==='https://www.uklivebrief.co.uk/assets/editorial/philip-young-wiltshire-police.jpg' && story.image_source==='https://www.wiltshire.police.uk/news/wiltshire/news/2026/november-2026/four-men-found-guilty-of-raping-or-sexually-assaulting-joanne-young/' && story.image_credit==='Wiltshire Police' && story.image_license==='Used with permission';
function approvedLicence(story){
  const match=/^CC BY(-SA)? (2\.0|2\.5|3\.0|4\.0)$/.exec(story.image_license||'');
  const expected=match?'https://creativecommons.org/licenses/by'+(match[1]?'-sa':'')+'/'+match[2]+'/':story.image_license==='CC0 1.0'?'https://creativecommons.org/publicdomain/zero/1.0/':story.image_license==='Public domain'?story.image_source:'';
  return !!expected&&story.image_license_url===expected;
}
function appendPhotoLinks(parent,story,label){
  const original=make('a',label);original.href=story.image_source;original.target='_blank';original.rel='noopener noreferrer';parent.append(original);
  if(story.image_license_url!==story.image_source){
    const licence=make('a',' · Licence ↗');licence.href=story.image_license_url;licence.target='_blank';licence.rel='noopener noreferrer';parent.append(licence);
  }
  parent.append(make('span',' · Archive photo; resized/cropped for display.'));
}
const approvedFamilyAI=(story)=>story?.article_path==="stories/uk-spouse-visa-income-credibility-january-2027.html" && story.image_local==="assets/editorial/uk-spouse-visa-credibility-20261227.jpg" && story.image_url==="https://www.uklivebrief.co.uk/assets/editorial/uk-spouse-visa-credibility-20261227.jpg" && story.image_source==="https://www.uklivebrief.co.uk/assets/editorial/uk-spouse-visa-credibility-20261227.jpg" && story.image_credit==='UK Live Brief' && story.image_license==='Original AI-generated editorial illustration' && story.image_ai_generated===true && story.image_rights_verified===true;
function validPhoto(story){
  if(approvedCustodyPhoto(story)||approvedFamilyAI(story))return true;
  try{
    const u=new URL(story.image_url),s=new URL(story.image_source);
    return u.protocol==='https:'&&PHOTO_HOSTS.has(u.hostname)&&
       s.protocol==='https:'&&s.hostname==='commons.wikimedia.org'&&s.pathname.startsWith('/wiki/File:')&&
       story.image_rights_verified===true&&typeof story.image_credit==='string'&&story.image_credit.trim().length>0&&
       approvedLicence(story);
  }catch{return false}
}
function safeRuleUrl(url){
  try{const u=new URL(url);return u.protocol==='https:'&&RULE_HOSTS.has(u.hostname)}catch{return false}
}
// Genuine photographs are included in the feed with Commons attribution.
// Prefer our own optimized copies; retry the identical credited original if needed.
function photoLocal(path){
  return typeof path==='string' && /^assets\/news-photos\/[0-9a-f]{16}\.webp$/.test(path) ? path : '';
}
function photoUrl(story){
  return validPhoto(story)?((approvedCustodyPhoto(story)||approvedFamilyAI(story))?story.image_local:(photoLocal(story.image_local)||story.image_url)):'';
}
function attachPhoto(img,story){
  const local=validPhoto(story)?((approvedCustodyPhoto(story)||approvedFamilyAI(story))?story.image_local:photoLocal(story.image_local)):'';
  const source=validPhoto(story)?story.image_url:'';
  img.src=local||source;
  if(local&&source&&local!==source){
    img.addEventListener('error',()=>{
      if(img.src.endsWith(local)){img.src=source;}
    });
  }
}
function storyPhotograph(story){
  if(story.opinion===true && story.image_local==='assets/editorial/chief-editor-ilr-the-one-pound-trap-20261221.webp'){
    const figure=make('figure',undefined,'story-photo');const image=make('img');image.src=story.image_local;image.alt=story.image_alt||'AI-generated editorial illustration';image.loading='lazy';figure.append(image,make('figcaption','AI-generated conceptual illustration · Editorial opinion','story-photo__credit'));return figure;
  }
  if(!validPhoto(story))return null;
  const figure=make('figure',undefined,'story-photo');
  const image=make('img');
  attachPhoto(image,story);
  image.alt=story.image_alt||'Relevant licensed photograph illustrating this news topic, not necessarily the event.';
  image.loading='lazy';image.decoding='async';
  const caption=make('figcaption',undefined,'story-photo__credit');
  if(approvedCustodyPhoto(story))caption.append(make('span','Official custody photograph: Wiltshire Police — used with permission.'));
  else if(approvedFamilyAI(story))caption.append(make('span','AI-generated editorial illustration · UK Live Brief · Not event photography.'));
  else {caption.append(make('span','Illustrative photo — not the actual event · '+story.image_credit+' · '+story.image_license+' · '));
  appendPhotoLinks(caption,story,'Original image ↗');}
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
const frontSlots=new Set();
const headlineKey=x=>x.title.toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim().split(' ').slice(0,8).join(' ');
function reserve(x){frontSlots.add(x.article_path||x.url);frontSlots.add(headlineKey(x));}
function available(x){return !frontSlots.has(x.article_path||x.url)&&!frontSlots.has(headlineKey(x));}
function filteredArticles() {
  let items=articles.filter(item => (category === 'All' || item.category === category) &&
    (item.title.toLowerCase().includes(searchTerm) || item.source.toLowerCase().includes(searchTerm) || (item.abstract||'').toLowerCase().includes(searchTerm)));
  if(category==='All') items=removeBusinessDuplicates(items.filter(x=>x.editorial_ready===true));
  if(category !== 'All' || searchTerm) return items;
  items=items.filter(x=>x.opinion!==true&&available(x));
  const grouped=['UK News','Politics','Immigration','Business','Rule Changes','Entertainment','Traffic'];
  const groups=grouped.map(c=>items.filter(x=>x.category===c));
  const out=[];let more=true;
  while(more){more=false;for(const group of groups){if(group.length){out.push(group.shift());more=true;}}}
  return out;
}
function renderCard(item, i) {
  const card = make('article', undefined, 'story-card');
  const meta = make('div', undefined, 'story-card__meta');
  meta.append(make('span', item.opinion===true?'CHIEF EDITOR’S VIEW · OPINION':item.category.toUpperCase(), 'story-card__category'),
              make('span', readableDate(item.published_at), 'story-card__date'));
  card.append(meta);
  const photo=storyPhotograph(item);
  if(photo)card.append(photo);
  // Story cards never substitute unrelated symbols for unavailable photographs.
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
      selected.add(story.url);reserve(story);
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
    attachPhoto(img,item);
    img.alt='';img.loading='lazy';img.decoding='async';
    thumb.append(img);
  }
  return thumb;
}
function isFeatureCandidate(item) {
  return item.editorial_ready===true && item.opinion!==true && item.category!=='Traffic' &&
    !/^(Guidance:|Policy paper:|Form:|Collection:|Register of licensed sponsors|Immigration Rules$|HMRC manuals$)/i.test(item.title) &&
    !/\/\d{4}\/\d{4}$/.test(item.title);
}

function renderLead(paths) {
  const homepage=removeBusinessDuplicates(articles.filter(isFeatureCandidate));
  // Lead with the most recently published verified report, never a permanent editorial pin.
  const first = homepage[0];
  if (!first) { byId('top-headlines').replaceChildren(make('p','Updates are temporarily unavailable. Check the official links below.','headline-placeholder')); return; }
  const heroArt=byId('lead-story-art');
  const heroCredit=byId('lead-photo-credit');
  const heroPanel=byId('lead-story');
  const isInvestigation=first.kind==='Original public-records investigation';
  if(heroPanel)heroPanel.classList.toggle('lead-story--investigation',isInvestigation);
  const authorByline=byId('lead-story-byline');
  if(authorByline){
    authorByline.hidden=!isInvestigation;
    if(isInvestigation)authorByline.textContent='Investigated and written by '+(first.byline||'Adarsh Reni John');
  }
  if(heroArt&&heroCredit&&heroPanel){
    heroArt.querySelectorAll('img').forEach(img=>img.remove());
    heroCredit.replaceChildren();
    heroPanel.classList.remove('lead-story--photo');
    if(validPhoto(first)){
      const img=make('img');
      attachPhoto(img,first);
      img.alt=first.image_alt||'Authentic photograph related to the news topic';
      img.decoding='async';
      heroArt.prepend(img);
      heroPanel.classList.add('lead-story--photo');
      if(approvedCustodyPhoto(first))heroCredit.append(make('span','Official custody photograph: Wiltshire Police — used with permission.'));
      else if(approvedFamilyAI(first))heroCredit.append(make('span','AI-generated editorial illustration · UK Live Brief · Not event photography.'));
      else {heroCredit.append(make('span','Illustrative — not the actual event · '+first.image_credit+' · '+first.image_license+' · '));
      appendPhotoLinks(heroCredit,first,'Original image ↗');}
    }
  }
  const leadTitle=byId('lead-title');
  const leadHeadline=make('a',first.title);
  leadHeadline.href=localArticle(first)||first.url;
  if(!localArticle(first)){leadHeadline.target='_blank';leadHeadline.rel='noopener noreferrer';}
  leadTitle.replaceChildren(leadHeadline);
  byId('lead-date').textContent = (isInvestigation?(first.updated_at?'UPDATED ':'PUBLISHED '):'SOURCE PUBLISHED ') + readableDate(isInvestigation?(first.updated_at||first.published_at):first.published_at).toUpperCase();
  byId('lead-kind').textContent = isInvestigation?'SPECIAL INVESTIGATION':(first.kind || 'GOV.UK UPDATE');
  byId('lead-summary').textContent = first.abstract || first.brief || first.note || 'Open our story to see the original source and supporting details.';
  const leadLink = byId('lead-link'); leadLink.href = localArticle(first) || first.url;
  if(localArticle(first)){leadLink.removeAttribute('target');leadLink.removeAttribute('rel');leadLink.firstChild.textContent=isInvestigation?'READ THE INVESTIGATION ':'READ EASY NEWS BRIEF ';}
  const parent=byId('top-headlines'); parent.replaceChildren();
  frontSlots.clear();reserve(first);
  for(const x of articles)if(paths.includes(x.article_path))reserve(x);
  const fresh=[],rest=[];
  for(const x of homepage){
    if(!available(x)||!x.article_path||Date.parse(x.published_at)>Date.now())continue;
    reserve(x);
    if(fresh.length<6)fresh.push(x);
    else rest.push(x);
    if(rest.length===4)break;
  }
  window.uklbRecent=fresh;
  if (!rest.length) {parent.append(make('p','More source-linked headlines will appear after the next update.','headline-placeholder'));return;}
  rest.forEach((item,i)=>{
    const box=make('article',undefined,'top-headline');
    box.append(headlineThumb(item));
    const inner=make('div');
    inner.append(make('span',item.category.toUpperCase()+'  /  '+readableDate(item.published_at),'top-headline__meta'));
    const title=make('h3'),a=make('a',item.title);a.href=localArticle(item)||item.url;if(!localArticle(item)){a.target='_blank';a.rel='noopener noreferrer';}title.append(a);inner.append(title);
    if(validPhoto(item)){
      if(approvedCustodyPhoto(item))inner.append(make('small','Official custody photograph: Wiltshire Police — used with permission.','top-headline__image-credit'));
      else if(approvedFamilyAI(item))inner.append(make('small','AI-generated editorial illustration · UK Live Brief','top-headline__image-credit'));
      else {const credit=make('small','Illustrative photo (not the actual event): '+item.image_credit+' · '+item.image_license+' · ','top-headline__image-credit');
      appendPhotoLinks(credit,item,'Original image ↗');inner.append(credit);}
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
  byId('count-politics').textContent=articles.filter(x=>x.category==='Politics').length;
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
      .filter(x=>x&&typeof x.title==='string'&&typeof x.source==='string'&&typeof x.published_at==='string'&&safeSource(x.url)&&localArticle(x)&&x.editorial_ready===true&&['Immigration','UK News','Rule Changes','Entertainment','Traffic','Business','Politics'].includes(x.category))
      .sort((a,b)=>Date.parse(b.published_at)-Date.parse(a.published_at));
    if(!filtered.length && feedLoaded)return;
    articles=filtered;
    feedLoaded=true;
    mostRecentFeed=generation;
    const stamp=generation?new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit',timeZone:'Europe/London',hour12:false}).format(new Date(generation)):null;
    byId('feed-status').textContent=stamp
      ? 'Last source check: '+stamp+' UK'+(feed.sources_warning?' · Some sources unavailable':'')+' · Auto-refresh on this page'
      : 'Source feed awaiting a dated update';
    if(feed.entertainment_enabled && byId('entertainment-status'))byId('entertainment-status').textContent='Original film reporting and source-checked entertainment updates.';
    renderTodayRules(feed);
    refreshCounts();
    renderHeadlineStrip([]);
    const approvedReports=(Array.isArray(feed.trending_reports)?feed.trending_reports:[]).filter(path=>typeof path==='string'&&articles.some(item=>localArticle(item)===path));
    renderLead(approvedReports);
    const editionItems=removeBusinessDuplicates(articles).filter(available);
    renderDeskHighlights(editionItems);
    renderList();
    // Reuse the same verified feed for the homepage swipe carousel without extra fetching.
    window.dispatchEvent(new CustomEvent('uklb:feed-updated',{detail:{items:articles,recent:window.uklbRecent, reports:approvedReports,matches:Array.isArray(feed.trend_matches)?feed.trend_matches:[]}}));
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
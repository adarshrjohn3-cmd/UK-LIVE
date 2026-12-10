'use strict';

const ACCEPTED_HOSTS = new Set(['gov.uk', 'www.gov.uk', 'filmoria.co.uk', 'www.filmoria.co.uk', 'legislation.gov.uk', 'www.legislation.gov.uk', 'film-news.co.uk', 'www.film-news.co.uk', 'tfl.gov.uk', 'www.tfl.gov.uk']);
const MAX_PER_PAGE = 9;
let articles = [];
let category = 'All';
let searchTerm = '';
let visibleLimit = MAX_PER_PAGE;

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
function addSourceLink(container, item, label = 'READ ORIGINAL SOURCE') {
  const link = make('a', label + ' ↗');
  link.href = item.url; link.target='_blank'; link.rel='noopener noreferrer';
  container.append(link);
  return link;
}
function filteredArticles() {
  const items=articles.filter(item => (category === 'All' || item.category === category) &&
    (item.title.toLowerCase().includes(searchTerm) || item.source.toLowerCase().includes(searchTerm)));
  if(category !== 'All' || searchTerm) return items;
  const grouped=['Immigration','UK News','Rule Changes','Entertainment','Traffic'];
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
  card.append(make('span', String(i + 1).padStart(2,'0'), 'story-card__index'));
  const h3 = make('h3');
  const link = make('a', item.title);
  link.href = item.url; link.target='_blank'; link.rel='noopener noreferrer';
  h3.append(link); card.append(h3);
  const note = make('p', item.note || 'Check the original publisher for the full context.');
  card.append(note);
  const foot = make('div',undefined,'story-card__foot');
  foot.append(make('span', item.source));
  addSourceLink(foot,item,item.source==='Film-News.co.uk'?'READ FULL ARTICLE AT FILM-NEWS.CO.UK':'READ SOURCE');
  card.append(foot);
  return card;
}
function renderList() {
  const matching = filteredArticles();
  const grid = byId('news-grid');
  grid.replaceChildren();
  matching.slice(0, visibleLimit).forEach((item,i)=>grid.append(renderCard(item,i)));
  byId('news-empty').hidden = matching.length !== 0;
  const more = byId('load-more');
  more.hidden = matching.length <= visibleLimit;
  more.textContent = 'LOAD MORE STORIES ↓';
}
function renderLead() {
  const first = articles.find(x=>x.category!=='Traffic') || articles[0];
  if (!first) { byId('top-headlines').replaceChildren(make('p','Updates are temporarily unavailable. Check the official links below.','headline-placeholder')); return; }
  byId('lead-title').textContent = first.title;
  byId('lead-date').textContent = 'SOURCE PUBLISHED ' + readableDate(first.published_at).toUpperCase();
  byId('lead-kind').textContent = first.kind || 'GOV.UK UPDATE';
  byId('lead-summary').textContent = first.note || 'The original publication contains the full details.';
  const leadLink = byId('lead-link'); leadLink.href = first.url;
  const parent=byId('top-headlines'); parent.replaceChildren();
  const rest=articles.filter(x=>x.url!==first.url&&x.category!=='Traffic').slice(0,4);
  if (!rest.length) {parent.append(make('p','More source-linked headlines will appear after the next update.','headline-placeholder'));return;}
  rest.forEach((item,i)=>{
    const box=make('article',undefined,'top-headline');
    box.append(make('span',String(i+1).padStart(2,'0'),'top-headline__number'));
    const inner=make('div');
    inner.append(make('span',item.category.toUpperCase()+'  /  '+readableDate(item.published_at),'top-headline__meta'));
    const title=make('h3'),a=make('a',item.title);a.href=item.url;a.target='_blank';a.rel='noopener noreferrer';title.append(a);inner.append(title);
    box.append(inner,make('span','↗','top-headline__arrow'));parent.append(box);
  });
}
function refreshCounts(){
  byId('story-count').textContent=articles.length;
  byId('count-all').textContent=articles.length;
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
  fetch('data/news.json',{cache:'no-store'}).then(response=>{
    if (!response.ok) throw Error('Unable to retrieve news feed');
    return response.json();
  }).then(feed=>{
    articles=(Array.isArray(feed.items)?feed.items:[])
      .filter(x=>x&&typeof x.title==='string'&&typeof x.source==='string'&&typeof x.published_at==='string'&&safeSource(x.url)&&['Immigration','UK News','Rule Changes','Entertainment','Traffic'].includes(x.category))
      .sort((a,b)=>Date.parse(b.published_at)-Date.parse(a.published_at));
    const stamp=feed.generated_at?new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit',timeZone:'Europe/London',hour12:false}).format(new Date(feed.generated_at)):null;
    byId('feed-status').textContent=stamp?'Last source check: '+stamp+(feed.sources_warning?' · Some sources unavailable':''):'Source feed awaiting first update';
    if(feed.entertainment_enabled) byId('entertainment-status').textContent='Film-News.co.uk source-linked entertainment headlines are updating automatically.';
    refreshCounts();renderLead();renderList();
  }).catch(()=>{byId('feed-status').textContent='Feed temporarily unavailable · Use official sources below';byId('top-headlines').replaceChildren(make('p','We could not load the feed. Use the official government guides below.','headline-placeholder'));byId('news-grid').replaceChildren();byId('news-empty').hidden=false;byId('news-empty').textContent='The source-linked news feed is temporarily unavailable.';});
}
document.addEventListener('DOMContentLoaded',setup);
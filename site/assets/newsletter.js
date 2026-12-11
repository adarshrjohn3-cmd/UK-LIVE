'use strict';
// Only activate Stripe buttons after billing AND paid-email fulfilment are verified.
// Never collect subscriber data in static GitHub Pages files or localStorage.
document.addEventListener('DOMContentLoaded', async () => {
  const topicList=document.getElementById('newsletter-topics');
  const summary=document.getElementById('topic-summary');
  if(topicList && summary){
    topicList.addEventListener('change',()=>{
      const chosen=[...topicList.querySelectorAll('input:checked')].map(el=>el.value);
      summary.textContent=chosen.length ? 'Your preview: '+chosen.join(', ')+'. Preferences are not saved yet.' : 'Choose one or more interests to preview your daily news selection.';
    });
  }
  try{
    const r=await fetch('data/newsletter-links.json',{cache:'no-store'});
    if(!r.ok)return;
    const data=await r.json();
    if(!data || data.launch_ready!==true || data.email_delivery_ready!==true || data.topic_management_ready!==true)return;
    const configured=data.plans||{};
    for(const [plan,id] of [['personalised','checkout-personalised'],['complete','checkout-complete']]){
      const entry=configured[plan];
      if(!entry || entry.active!==true || !entry.url)continue;
      const url=new URL(entry.url);
      if(url.protocol!=='https:' || url.hostname!=='buy.stripe.com' || url.username || url.password || url.hash || url.search)continue;
      const host=document.getElementById(id);
      if(!host)continue;
      const a=document.createElement('a');
      a.href=url.toString();a.rel='noopener noreferrer';a.target='_blank';
      a.textContent='SUBSCRIBE SECURELY VIA STRIPE ↗';
      host.replaceChildren(a);
    }
    if(['personalised','complete'].every(x=>document.getElementById('checkout-'+x)?.querySelector('a'))){
      document.getElementById('launch-status').textContent='Secure monthly checkout is available. Topic selection and daily email delivery are linked to the subscriber system; review your plan and billing terms in Stripe Checkout before paying.';
      try{
        const customerPortal=new URL(data.portal_url);
        if(customerPortal.protocol==='https:' && customerPortal.hostname==='billing.stripe.com' && customerPortal.pathname.startsWith('/p/login/') && !customerPortal.search && !customerPortal.hash){
          const container=document.getElementById('billing-portal-container');
          const link=document.getElementById('billing-portal-link');
          if(container && link){ link.href=customerPortal.href; container.hidden=false; }
        }
      }catch{}
    }
  }catch{ /* Stay in safe prelaunch state. */ }
});

document.addEventListener('DOMContentLoaded',async()=>{
  const holder=document.getElementById('sample-briefs');
  if(!holder)return;
  try{
    const resp=await fetch('data/news.json',{cache:'no-store'});
    if(!resp.ok)throw Error('News feed unavailable');
    const data=await resp.json();
    if(!data || !Array.isArray(data.items))throw Error('Invalid news feed');
    const preferred=['UK News','Immigration','Business','Rule Changes','Entertainment','Traffic'];
    const records=data.items.filter(x=>x && typeof x.title==='string' && typeof x.category==='string' && preferred.includes(x.category) && typeof x.article_path==='string' && /^stories\/[a-z0-9-]+\.html$/.test(x.article_path));
    const selected=[];
    for(const kind of preferred){
      const candidate=records.find(x=>x.category===kind);
      if(candidate)selected.push(candidate);
      if(selected.length===4)break;
    }
    if(!selected.length)throw Error('No verified news stories');
    holder.replaceChildren();
    for(const story of selected){
      const card=document.createElement('article');card.className='nl-preview__card';
      const eyebrow=document.createElement('span');eyebrow.className='nl-preview__eyebrow';eyebrow.textContent=story.category;
      const title=document.createElement('h3');
      const link=document.createElement('a');link.href=story.article_path;link.textContent=story.title.slice(0,190);
      title.append(link);
      const excerpt=document.createElement('p');excerpt.textContent=(story.abstract||story.official_description||story.note||'Read the verified summary and follow the original source.').slice(0,215);
      const meta=document.createElement('div');meta.className='nl-preview__meta';
      let stamp='Publication date unavailable';
      if(typeof story.published_at==='string'){
        const dt=new Date(story.published_at);
        if(Number.isFinite(dt.valueOf()))stamp=new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'Europe/London'}).format(dt);
      }
      meta.textContent=stamp+' · '+(typeof story.source==='string'?story.source.slice(0,56):'Source-linked');
      card.append(eyebrow,title,excerpt,meta);
      try{
        const u=new URL(story.url);
        const allowed=['www.gov.uk','gov.uk','www.legislation.gov.uk','legislation.gov.uk','tfl.gov.uk','www.tfl.gov.uk','www.film-news.co.uk','film-news.co.uk','www.filmoria.co.uk','filmoria.co.uk','www.ons.gov.uk','ons.gov.uk'];
        if(u.protocol==='https:' && allowed.includes(u.hostname)){
          const source=document.createElement('a');
          source.className='nl-preview__source';source.href=u.toString();
          source.target='_blank';source.rel='noopener noreferrer';
          source.textContent='VIEW ORIGINAL SOURCE ↗';
          card.append(source);
        }
      }catch{}
      holder.append(card);
    }
  }catch{
    holder.replaceChildren();
    const note=document.createElement('p');note.className='nl-preview__loading';
    note.textContent='The latest sample is temporarily unavailable. You can still browse the news directly on the homepage.';
    holder.append(note);
  }
});

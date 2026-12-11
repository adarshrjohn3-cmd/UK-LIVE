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
    }
  }catch{ /* Stay in safe prelaunch state. */ }
});

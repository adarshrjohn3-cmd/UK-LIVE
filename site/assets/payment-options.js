'use strict';
// Only reveal payment links that have been explicitly configured and validated
// by the publisher. There is no Stripe connection or secret in this browser code.
document.addEventListener('DOMContentLoaded',async()=>{
  try{
    const response=await fetch('data/payment-links.json',{cache:'no-store'});
    if(!response.ok)return;
    const data=await response.json();
    if(!Array.isArray(data.links))return;
    for(const entry of data.links){
      if(!entry||entry.active!==true||!['category','home','articles'].includes(entry.package)||![7,28].includes(entry.days))continue;
      try{
        const u=new URL(entry.url);
        if(u.protocol!=='https:'||u.hostname!=='buy.stripe.com'||u.search||u.hash||u.username||u.password)continue;
        const host=document.querySelector('[data-checkout-package="'+entry.package+'"]');
        if(!host)continue;
        const button=document.createElement('a');
        button.href=u.href;button.target='_blank';button.rel='noopener noreferrer';
        button.textContent='PAY VIA STRIPE · '+entry.days+' DAYS ↗';
        host.append(button);
      }catch{}
    }
  }catch{}
});

'use strict';
// A private email workflow for a static website: no third-party forms, cookies,
// local storage, analytics events or payments. No data is sent until the
// visitor explicitly sends the prepared message in their email application.
document.addEventListener('DOMContentLoaded',()=>{
  const form=document.getElementById('sponsor-enquiry');
  if(!form)return;
  const status=document.getElementById('enquiry-status');
  const estimate=document.getElementById('advertising-estimate');
  const placement=form.elements.namedItem('placement');
  const duration=form.elements.namedItem('duration');
  const selectedRate=()=>{
    const option=Array.from(document.querySelectorAll('.ad-rate-card')).find(card=>card.dataset.package===placement.value);
    const days=duration.value;
    if(!option||!['7','28'].includes(days)) return null;
    const amount=days==='7'?Number(option.dataset.price7):Number(option.dataset.price28);
    if(!Number.isInteger(amount)||amount<=0)return null;
    return {amount,days};
  };
  const updateEstimate=()=>{
    const rate=selectedRate();
    if(estimate)estimate.textContent=rate
      ? 'Published introductory price: £'+rate.amount+' for '+rate.days+' consecutive days. Subject to suitability, availability and any legally applicable VAT.'
      : 'Custom package: enquire for a quotation. No payment is taken here.';
  };
  // Allow a reader to choose the exact ad location straight from a news page.
  // Only public package names are accepted; nothing is submitted automatically.
  const params=new URLSearchParams(window.location.search);
  const selectedPlacement=params.get('placement');
  const selectedDuration=params.get('duration');
  const selectedCategory=params.get('category');
  if(['category','home','articles'].includes(selectedPlacement))placement.value=selectedPlacement;
  if(['7','28'].includes(selectedDuration))duration.value=selectedDuration;
  const categoryField=form.elements.namedItem('category');
  if(categoryField&&['Immigration','Business','UK News','Rule Changes','Traffic','Entertainment'].includes(selectedCategory)){
    categoryField.value=selectedCategory;
  }
  for(const control of [placement,duration])control.addEventListener('change',updateEstimate);
  document.querySelectorAll('[data-select-placement]').forEach(link=>link.addEventListener('click',()=>{
    placement.value=link.dataset.selectPlacement;
    duration.value='28';
    updateEstimate();
  }));
  updateEstimate();
  form.addEventListener('submit',event=>{
    event.preventDefault();
    if(!form.reportValidity())return;
    const fields=new FormData(form);
    const value=name=>String(fields.get(name)||'').trim();
    const subject='UK Live Brief advertising quote: '+value('organisation');
    const message=[
      'Hello UK Live Brief advertising team,',
      '',
      'I would like to enquire about a clearly labelled advertising placement.',
      '',
      'Organisation: '+value('organisation'),
      'Contact email: '+value('email'),
      'Organisation website: '+(value('website')||'Not supplied'),
      'Preferred placement: '+(placement.selectedOptions[0]?.textContent||value('placement')),
      'Campaign duration: '+(duration.selectedOptions[0]?.textContent||value('duration')),
      'Preferred category: '+(value('category')||'Not applicable'),
      'Published indicative placement price: '+(selectedRate()?'£'+selectedRate().amount+' for '+selectedRate().days+' days':'Custom quotation required'),
      'Business sector: '+(value('sector')||'Not supplied'),
      '',
      'What I would like to promote:',
      value('summary')||'Please contact me to discuss.',
      '',
      'Please confirm suitability, placement availability, any VAT, your final quotation and payment terms.',
      '',
      'I understand this is an enquiry, not an advertisement booking or payment.'
    ].join('\n');
    const url='mailto:adarshrjohn3@gmail.com?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(message);
    window.location.href=url;
    if(status)status.textContent='Your email app should open with a prepared message. Please review and send it. If it does not open, email adarshrjohn3@gmail.com directly.';
  });
});

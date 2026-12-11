'use strict';
// A private email workflow for a static website: no third-party forms, cookies,
// local storage, analytics events or payments. No data is sent until the
// visitor explicitly sends the prepared message in their email application.
document.addEventListener('DOMContentLoaded',()=>{
  const form=document.getElementById('sponsor-enquiry');
  if(!form)return;
  const status=document.getElementById('enquiry-status');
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
      'Preferred placement: '+value('placement'),
      'Campaign duration: '+value('duration'),
      'Business sector: '+(value('sector')||'Not supplied'),
      '',
      'What I would like to promote:',
      value('summary')||'Please contact me to discuss.',
      '',
      'Please confirm suitability, availability, your quotation and payment terms.',
      '',
      'I understand this is an enquiry, not an advertisement booking or payment.'
    ].join('\n');
    const url='mailto:adarshrjohn3@gmail.com?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(message);
    window.location.href=url;
    if(status)status.textContent='Your email app should open with a prepared message. Please review and send it. If it does not open, email adarshrjohn3@gmail.com directly.';
  });
});

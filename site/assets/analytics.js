(() => {
  'use strict';
  const owner = document.currentScript;
  const id = owner && owner.dataset.measurementId;
  if (!/^G-[A-Z0-9]{6,20}$/.test(id || '') ||
      location.protocol !== 'https:' ||
      !['www.uklivebrief.co.uk', 'uklivebrief.co.uk'].includes(location.hostname)) return;

  const key = 'uklivebrief.analytics.v1';
  const maxAge = 180 * 24 * 60 * 60 * 1000;
  const disable = 'ga-disable-' + id;
  window[disable] = true;
  let started = false;
  let localChoice = null;
  const advertising = {ad_storage:'denied', ad_user_data:'denied', ad_personalization:'denied'};
  const preference = () => {
    try {
      const record = JSON.parse(localStorage.getItem(key));
      if (record && Date.now() < record.until && ['accept','reject'].includes(record.choice)) {
        return record.choice;
      }
    } catch (_) { /* Fail closed if browser storage is unavailable. */ }
    return localChoice;
  };

  function begin() {
    if (started || preference() !== 'accept') return;
    started = true;
    window[disable] = false;
    window.dataLayer = window.dataLayer || [];
    function tag() { window.dataLayer.push(arguments); }
    const page = location.origin + location.pathname;
    let referrer = '';
    try {
      const origin = new URL(document.referrer);
      if (['http:', 'https:'].includes(origin.protocol)) referrer = origin.origin;
    } catch (_) { /* Empty or invalid referrer. */ }
    const pageFields = {page_location:page, page_referrer:referrer, page_title:document.title};
    tag('consent', 'default', {...advertising, analytics_storage:'denied'});
    tag('consent', 'update', {...advertising, analytics_storage:'granted'});
    tag('set', {...pageFields, url_passthrough:false});
    tag('js', new Date());
    tag('config', id, {
      ...pageFields,
      send_page_view:false,
      allow_google_signals:false,
      allow_ad_personalization_signals:false
    });
    tag('event','page_view',{...pageFields, send_to:id});
    const sdk = document.createElement('script');
    sdk.async = true;
    sdk.referrerPolicy = 'no-referrer';
    sdk.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
    document.head.append(sdk);
  }

  function clearAnalyticsCookies() {
    for (const pair of document.cookie.split(';')) {
      const name = pair.trim().split('=', 1)[0];
      if (!/^_ga(?:_[A-Z0-9]+)?$/i.test(name)) continue;
      const expired = name + '=; Max-Age=0; Path=/; Secure; SameSite=Lax';
      document.cookie = expired;
      document.cookie = expired + '; Domain=uklivebrief.co.uk';
      document.cookie = expired + '; Domain=' + location.hostname;
    }
  }

  const settings = document.createElement('button');
  settings.type = 'button';
  settings.className = 'analytics-settings';
  settings.textContent = 'Analytics settings';
  settings.setAttribute('aria-controls', 'analytics-choice');
  const panel = document.createElement('section');
  panel.id = 'analytics-choice';
  panel.className = 'analytics-choice';
  panel.setAttribute('aria-labelledby', 'analytics-heading');
  panel.innerHTML = '<h2 id="analytics-heading">Optional analytics</h2>' +
    '<p>May we use Google Analytics to count readers and see which stories are read? ' +
    'It uses cookies. Rejecting does not change what you can read.</p>' +
    '<p><a href="' + new URL('../privacy.html#website-analytics', owner.src).href + '">Read our analytics notice</a></p>' +
    '<div><button type="button" data-choice="accept">Accept analytics</button> ' +
    '<button type="button" data-choice="reject">Reject analytics</button></div>';
  const position = document.querySelector('footer .footer__links, footer .story-footer-links, footer .container, footer');
  if (position) position.append(settings);
  else document.body.append(settings);
  document.body.append(panel);
  function show(open) {
    panel.hidden = !open;
    settings.setAttribute('aria-expanded', String(open));
  }
  function rejectTracking() {
    window[disable] = true;
    if (!started) return;
    clearAnalyticsCookies();
    // Leave the SDK entirely on a fresh document rather than sending a denial ping.
    location.reload();
  }
  function sync() {
    const chosen = preference();
    if (chosen === 'accept') begin();
    else rejectTracking();
    show(!chosen);
  }
  settings.addEventListener('click', () => {
    show(panel.hidden);
    if (panel.hidden) settings.focus();
    else panel.querySelector('button').focus();
  });
  for (const button of panel.querySelectorAll('button[data-choice]')) {
    button.addEventListener('click', () => {
      const choice = button.dataset.choice;
      localChoice = null;
      try { localStorage.setItem(key, JSON.stringify({choice, until:Date.now() + maxAge})); }
      catch (_) { localChoice = choice; /* Storage blocked: choice applies only to this page. */ }
      if (choice === 'accept') begin();
      else rejectTracking();
      show(false);
      settings.focus();
    });
  }
  window.addEventListener('storage', event => {
    if (event.key !== key && event.key !== null) return;
    localChoice = null;
    sync();
  });
  window.addEventListener('pageshow', event => {
    if (event.persisted) sync();
  });
  sync();
})();

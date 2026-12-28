(() => {
  'use strict';
  const owner = document.currentScript;
  const id = owner && owner.dataset.measurementId;
  const metricoolHash = owner && owner.dataset.metricoolHash;
  const hasGA = /^G-[A-Z0-9]{6,20}$/.test(id || '');
  const hasMetricool = /^[a-f0-9]{32}$/.test(metricoolHash || '');
  if ((!hasGA && !hasMetricool) ||
      location.protocol !== 'https:' ||
      !['www.uklivebrief.co.uk', 'uklivebrief.co.uk'].includes(location.hostname)) return;

  // A new provider needs a new, informed choice; GA-only consent never enables Metricool.
  const key = hasMetricool ? 'uklivebrief.analytics.v2' : 'uklivebrief.analytics.v1';
  const maxAge = 180 * 24 * 60 * 60 * 1000;
  const disable = 'ga-disable-' + id;
  if (hasGA) window[disable] = true;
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

  // Only report public story slugs, controlled categories and fixed campaign labels.
  const storyId = path => /^\/stories\/([a-z0-9-]+)\.html$/.exec(path)?.[1] || '';
  const categories = new Set(['uk news','politics','immigration','business','rule changes','entertainment','traffic','trending','consumer','investigation','uk-news','rule-changes','weather','health','education']);
  const category = value => {
    const normalized = String(value || '').trim().toLowerCase();
    return categories.has(normalized) ? normalized.replace(/ /g,'-') : 'other';
  };
  const allowedSources = new Set(['facebook','instagram','whatsapp','linkedin','reddit','newsletter','x','twitter','email','threads']);
  const allowedMedia = new Set(['social','email','referral','organic_social']);
  const allowedCampaigns = new Set(['daily_news','breaking_news','weekly_digest','newsletter','editorial','launch']);
  function campaigns() {
    const q = new URLSearchParams(location.search);
    const result = {};
    for (const [param,field,allowed] of [
      ['utm_source','campaign_source',allowedSources],
      ['utm_medium','campaign_medium',allowedMedia],
      ['utm_campaign','campaign_name',allowedCampaigns]
    ]) {
      const value = q.get(param);
      if (allowed.has(value)) result[field] = value;
    }
    return result;
  }
  function readership(tag, pageFields) {
    const permitted = () => !window[disable] && preference() === 'accept';
    const emit = (name, fields = {}) => {
      if (!permitted()) return false;
      tag('event', name, {...pageFields,...fields,send_to:id});
      return true;
    };
    const article = storyId(location.pathname);
    const main = document.querySelector('.article-body') || document.querySelector('main');
    let section = 'other';
    if (article) {
      for (const script of document.querySelectorAll('script[type="application/ld+json"]')) {
        try {
          const data = JSON.parse(script.textContent);
          if (typeof data.articleSection === 'string') { section = category(data.articleSection); break; }
        } catch (_) {}
      }
      const fields = {article_id:article,article_category:section};
      emit('article_view',fields);
      let activeMs = 0;
      let previous = performance.now();
      let active = !document.hidden;
      const timer = setInterval(() => {
        const now = performance.now();
        if (active && !document.hidden && permitted()) activeMs += Math.min(now-previous,1500);
        previous = now;
        active = !document.hidden;
        if (activeMs >= 30000 && emit('article_engaged',fields)) clearInterval(timer);
        if (!permitted()) clearInterval(timer);
      },1000);
      document.addEventListener('visibilitychange', () => {
        previous = performance.now(); active = !document.hidden;
      });
      const reached = new Set();
      const measure = () => {
        if (!main || document.hidden || !permitted()) return;
        const rect = main.getBoundingClientRect();
        if (rect.height <= 0 || rect.top >= innerHeight || rect.bottom <= 0) return;
        const depth = Math.max(0,Math.min(100,(innerHeight-rect.top)/rect.height*100));
        for (const mark of [50,90]) {
          if (depth >= mark && !reached.has(mark) && emit('article_scroll',{...fields,scroll_depth:mark})) reached.add(mark);
        }
      };
      window.addEventListener('scroll',measure,{passive:true});
      window.addEventListener('resize',measure,{passive:true});
      measure();
    }
    function targetFields(link) {
      let url;
      try { url = new URL(link.href,location.origin); } catch (_) { return null; }
      if (url.origin !== location.origin) return null;
      const slug = storyId(url.pathname);
      const slide = link.closest('.latest-carousel__slide');
      const trend = url.pathname === '/categories/trending.html' || !!link.closest('#trending-today,.trending-page');
      const placement = slide ? 'carousel' : trend ? 'trending' : location.pathname === '/' || location.pathname === '/index.html' ? 'homepage' : 'other';
      const fields = {placement};
      if (slug) fields.article_id = slug;
      if (slide) {
        fields.slide_position = Number(slide.dataset.analyticsPosition) || 0;
        fields.article_category = category(slide.dataset.analyticsCategory);
        if (!slug && slide.dataset.analyticsTrendId) fields.trend_id = slide.dataset.analyticsTrendId;
      }
      return {url,slug,slide,trend,fields};
    }
    document.addEventListener('click',event => {
      if (!permitted() || !(event.target instanceof Element)) return;
      const link = event.target.closest('a[href]');
      if (!link) return;
      const data = targetFields(link);
      if (!data) return;
      const {url,slug,slide,trend,fields} = data;
      if (slide) emit('carousel_click',fields);
      if (trend) emit('trending_click',fields);
      if (slug && fields.placement === 'homepage') emit('headline_click',fields);
      if (url.pathname === '/advertise.html' || url.pathname === '/advertiser-next-steps.html') emit('advertise_click',{placement:fields.placement});
      if (url.pathname === '/subscribe.html') emit('subscribe_click',{placement:fields.placement});
    },{capture:true});
    const root = document.getElementById('latest-carousel');
    if (root && 'IntersectionObserver' in window) {
      const pending = new Map(), seen = new Set(), observed = new Set(), visible = new Set();
      const cancel = el => { clearTimeout(pending.get(el)); pending.delete(el); };
      function consider(el) {
        if (document.hidden || !permitted() || !visible.has(el) || pending.has(el)) return;
        const data = targetFields(el);
        if (!data) return;
        const key = data.slug || data.fields.trend_id;
        if (!key || seen.has(key)) return;
        pending.set(el,setTimeout(() => {
          pending.delete(el);
          if (document.hidden || !el.isConnected || !visible.has(el) || seen.has(key)) return;
          if (emit('carousel_impression',data.fields)) seen.add(key);
        },1000));
      }
      const observer = new IntersectionObserver(entries => {
        for (const entry of entries) {
          if (entry.isIntersecting && entry.intersectionRatio >= 0.5) { visible.add(entry.target); consider(entry.target); }
          else { visible.delete(entry.target); cancel(entry.target); }
        }
      },{threshold:[0,0.5,1]});
      function refresh() {
        for (const el of observed) if (!el.isConnected) { observer.unobserve(el); observed.delete(el); visible.delete(el); cancel(el); }
        for (const el of root.querySelectorAll('.latest-carousel__slide')) {
          if (!observed.has(el)) { observed.add(el); observer.observe(el); }
        }
      }
      new MutationObserver(refresh).observe(root,{childList:true,subtree:true});
      document.addEventListener('visibilitychange',() => {
        if (document.hidden) for (const el of pending.keys()) cancel(el);
        else for (const el of visible) consider(el);
      });
      refresh();
    }
  }

  function beginMetricool() {
    if (!hasMetricool || preference() !== 'accept') return;
    // Never pass arbitrary query strings to the external visit counter. Preserve
    // public campaign attribution only on recognised, safe campaign parameters.
    const allowed = {
      utm_source: /^(facebook|instagram|tiktok|youtube|threads|bluesky|linkedin|whatsapp|reddit|newsletter|x|twitter|email)$/,
      utm_medium: /^(social|email|referral|organic_social)$/,
      utm_campaign: /^(daily_news|breaking_news|weekly_digest|newsletter|editorial|launch|dec26_top10|animated_news)$/
    };
    for (const [name,value] of new URLSearchParams(location.search)) {
      if (!Object.hasOwn(allowed, name) || !allowed[name].test(value)) return;
    }
    if (location.hash && !/^#[a-zA-Z][a-zA-Z0-9_-]{0,59}$/.test(location.hash)) return;
    const sdk = document.createElement('script');
    sdk.async = true;
    sdk.referrerPolicy = 'no-referrer';
    sdk.src = 'https://tracker.metricool.com/resources/be.js';
    sdk.onload = () => {
      if (preference() === 'accept' && window.beTracker && typeof window.beTracker.t === 'function') {
        window.beTracker.t({hash:metricoolHash});
      }
    };
    document.head.append(sdk);
  }

  function begin() {
    if (started || preference() !== 'accept') return;
    started = true;
    beginMetricool();
    if (!hasGA) return;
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
      ...campaigns(),
      send_page_view:false,
      allow_google_signals:false,
      allow_ad_personalization_signals:false
    });
    tag('event','page_view',{...pageFields, send_to:id});
    readership(tag,pageFields);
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
    '<p>May we use ' + (hasGA && hasMetricool ? 'Google Analytics and Metricool' : hasGA ? 'Google Analytics' : 'Metricool') +
    ' to count readers and see which stories are read? ' + (hasGA ? 'Google Analytics uses cookies. ' : '') +
    (hasMetricool ? 'Metricool measures visits without cookies, using the visitor’s IP address to identify country and the page viewed. ' : '') +
    'Rejecting does not change what you can read.</p>' +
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
    if (hasGA) window[disable] = true;
    if (hasGA) clearAnalyticsCookies();
    if (!started) return;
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

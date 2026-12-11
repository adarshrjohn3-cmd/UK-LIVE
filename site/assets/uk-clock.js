/* UK Live Brief: accessible small UK clock with hours, minutes and seconds. */
(() => {
  'use strict';
  function mountClock() {
    if (document.getElementById('uk-live-clock')) return;
    let bar = document.querySelector('.utility__inner');
    if (!bar) {
      const header = document.querySelector('.site-header');
      if (!header) return;
      const utility = document.createElement('div');
      utility.className = 'utility utility--clock-only';
      bar = document.createElement('div');
      bar.className = 'container utility__inner';
      utility.append(bar);
      header.parentNode.insertBefore(utility, header);
    }
    const box = document.createElement('span');
    box.id = 'uk-live-clock';
    box.className = 'uk-live-clock';
    box.setAttribute('role', 'group');
    box.setAttribute('aria-label', 'Current United Kingdom time');
    const label = document.createElement('span');
    label.className = 'uk-live-clock__label';
    label.textContent = 'UK TIME';
    const display = document.createElement('time');
    display.className = 'uk-live-clock__value';
    display.setAttribute('aria-live', 'off');
    display.textContent = '--:--:--';
    const zone = document.createElement('span');
    zone.className = 'uk-live-clock__zone';
    box.append(label, display, zone);
    const date = bar.querySelector('.utility__date');
    if (date) bar.insertBefore(box, date);
    else bar.append(box);

    const clockFormatter = new Intl.DateTimeFormat('en-GB', {
      timeZone: 'Europe/London',
      hour: '2-digit', minute: '2-digit', second: '2-digit',
      hourCycle: 'h23'
    });
    const zoneFormatter = new Intl.DateTimeFormat('en-GB', {
      timeZone: 'Europe/London', timeZoneName: 'short'
    });
    function update() {
      const now = new Date();
      display.textContent = clockFormatter.format(now);
      zone.textContent = zoneFormatter.formatToParts(now)
        .find(part => part.type === 'timeZoneName')?.value || 'UK';
      const dateParts = Object.fromEntries(new Intl.DateTimeFormat('en-GB', {
        timeZone: 'Europe/London', year: 'numeric', month: '2-digit', day: '2-digit'
      }).formatToParts(now).filter(part => part.type !== 'literal')
        .map(part => [part.type, part.value]));
      display.dateTime = dateParts.year + '-' + dateParts.month + '-' +
        dateParts.day + 'T' + display.textContent;
    }
    update();
    setInterval(update, 1000);
    document.addEventListener('visibilitychange', () => {
      if (!document.hidden) update();
    });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountClock, {once: true});
  } else {
    mountClock();
  }
})();

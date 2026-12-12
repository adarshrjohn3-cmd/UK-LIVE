/* A single world clock: no duplicate standalone UK time box. */
(() => {
  'use strict';

  function mountClock() {
    if (document.getElementById('uk-world-clock')) return;

    const utility = document.querySelector('.utility');
    const header = document.querySelector('.site-header');
    const anchor = utility || header;
    if (!anchor) return;

    // Remove the obsolete box if an older script or injected markup left it behind.
    document.getElementById('uk-live-clock')?.remove();

    const world = document.createElement('section');
    world.id = 'uk-world-clock';
    world.className = 'world-clock-strip';
    world.setAttribute('aria-label', 'Live world clock for London, Dubai, Delhi and New York');

    const inner = document.createElement('div');
    inner.className = 'container world-clock-strip__inner';
    const heading = document.createElement('strong');
    heading.className = 'world-clock-strip__heading';
    heading.textContent = 'WORLD CLOCK';
    inner.append(heading);

    const zones = [
      ['LONDON', 'Europe/London'],
      ['DUBAI', 'Asia/Dubai'],
      ['DELHI', 'Asia/Kolkata'],
      ['NEW YORK', 'America/New_York']
    ];
    const clocks = zones.map(([city, timeZone]) => {
      const item = document.createElement('div');
      item.className = 'world-clock-strip__city';
      const name = document.createElement('span');
      name.className = 'world-clock-strip__name';
      name.textContent = city;
      const value = document.createElement('time');
      value.className = 'world-clock-strip__time';
      value.setAttribute('aria-live', 'off');
      value.textContent = '--:--:--';
      item.append(name, value);
      inner.append(item);

      const timeFormatter = new Intl.DateTimeFormat('en-GB', {
        timeZone, hour: '2-digit', minute: '2-digit', second: '2-digit',
        hourCycle: 'h23'
      });
      const dateFormatter = new Intl.DateTimeFormat('en-GB', {
        timeZone, year: 'numeric', month: '2-digit', day: '2-digit'
      });
      return {value, timeFormatter, dateFormatter, timeZone};
    });
    world.append(inner);
    anchor.insertAdjacentElement('afterend', world);

    function updateWorld() {
      const now = new Date();
      for (const {value, timeFormatter, dateFormatter, timeZone} of clocks) {
        value.textContent = timeFormatter.format(now);
        const fields = Object.fromEntries(dateFormatter.formatToParts(now)
          .filter(part => part.type !== 'literal')
          .map(part => [part.type, part.value]));
        value.dateTime = fields.year + '-' + fields.month + '-' +
          fields.day + 'T' + value.textContent;
        value.title = timeZone;
      }
    }

    updateWorld();
    setInterval(updateWorld, 1000);
    document.addEventListener('visibilitychange', () => {
      if (!document.hidden) updateWorld();
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountClock, {once: true});
  } else {
    mountClock();
  }
})();

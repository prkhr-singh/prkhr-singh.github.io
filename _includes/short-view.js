/* The wallpaper of /short/: which scene, in which season, at what time of day, and how it moves as you read.
   Everything comes from the visitor's own clock and time zone. Nothing is looked up, asked for or sent.
   _layouts/short.html puts this in the page's head, so the layout is settled before anything is drawn. */
(function (root) {
  /* Latitude and longitude of the city each time zone is named after, from the tz database. */
  var CITIES = (
    'London 52 0,Dublin 53 -6,Lisbon 39 -9,Madrid 40 -4,Paris 49 2,Brussels 51 4,Amsterdam 52 5,Berlin 52 13,' +
    'Zurich 47 9,Vienna 48 16,Rome 42 12,Prague 50 14,Warsaw 52 21,Budapest 48 19,Athens 38 24,Bucharest 44 26,' +
    'Helsinki 60 25,Stockholm 59 18,Oslo 60 11,Copenhagen 56 13,Kiev 50 31,Kyiv 50 31,Istanbul 41 29,Moscow 56 38,' +
    'New_York 41 -74,Toronto 44 -79,Chicago 42 -88,Denver 40 -105,Phoenix 33 -112,Los_Angeles 34 -118,' +
    'Vancouver 49 -123,Edmonton 54 -113,Halifax 45 -64,Anchorage 61 -150,Honolulu 21 -158,Mexico_City 19 -99,' +
    'Bogota 5 -74,Lima -12 -77,Santiago -33 -71,Sao_Paulo -24 -47,Buenos_Aires -35 -58,Montevideo -35 -56,' +
    'Caracas 10 -67,Panama 9 -80,Puerto_Rico 18 -66,Johannesburg -26 28,Cairo 30 31,Lagos 6 3,Nairobi -1 37,' +
    'Casablanca 34 -8,Accra 6 0,Algiers 37 3,Addis_Ababa 9 39,Dubai 25 55,Riyadh 25 47,Qatar 25 52,Kuwait 29 48,' +
    'Jerusalem 32 35,Tehran 36 51,Baghdad 33 44,Kolkata 23 88,Dhaka 24 90,Kathmandu 28 85,Colombo 7 80,Karachi 25 67,' +
    'Thimphu 27 90,Tashkent 41 69,Almaty 43 77,Yangon 17 96,Bangkok 14 101,Ho_Chi_Minh 11 107,Singapore 1 104,' +
    'Kuala_Lumpur 3 102,Jakarta -6 107,Manila 15 121,Hong_Kong 22 114,Taipei 25 122,Shanghai 31 121,Tokyo 36 140,' +
    'Seoul 38 127,Melbourne -38 145,Sydney -34 151,Hobart -43 147,Brisbane -27 153,Adelaide -35 139,Darwin -12 131,' +
    'Perth -32 116,Canberra -34 151,Auckland -37 175,Fiji -18 178,Reykjavik 64 -22,Calcutta 23 88,Katmandu 28 85,' +
    'Saigon 11 107,Rangoon 17 96'
  ).split(',');
  /* Any other zone: a latitude for its part of the world. */
  var REGIONS = { Africa: 5, America: 40, Antarctica: -70, Arctic: 78, Asia: 30, Atlantic: 35, Australia: -34, Europe: 50, Indian: -10, Pacific: -15 };

  /* January to December. The mango tree keeps north India's calendar, the gum tree south-east Australia's. */
  var CALENDAR = {
    painting: 'winter winter summer summer summer summer rains rains rains autumn autumn winter'.split(' '),
    ink: 'summer summer autumn autumn autumn winter winter winter spring spring spring summer'.split(' '),
    print: 'winter winter spring spring spring summer summer summer autumn autumn autumn winter'.split(' ')
  };

  /* zone: 'Australia/Melbourne', now: a Date, offset: minutes ahead of UTC. */
  function visit(zone, now, offset) {
    var region = zone.split('/')[0], city = zone.split('/').pop();
    var at = CITIES.filter(function (c) { return c.split(' ')[0] === city; })[0];
    var lat = at ? +at.split(' ')[1] : region in REGIONS ? REGIONS[region] : 40;
    var lon = at ? +at.split(' ')[2] : offset / 4;
    var local = new Date(now.getTime() + offset * 6e4), month = local.getUTCMonth();

    /* How far the sun is from noon, against how long the day is. */
    var rad = Math.PI / 180, day = (local - Date.UTC(local.getUTCFullYear(), 0, 1)) / 864e5;
    var tilt = -23.44 * rad * Math.cos(2 * Math.PI * (day + 10) / 365), b = 2 * Math.PI * (day - 80) / 364;
    var noon = 720 + offset - 4 * lon - (9.87 * Math.sin(2 * b) - 7.53 * Math.cos(b) - 1.5 * Math.sin(b));
    var cos = (Math.sin(-0.83 * rad) - Math.sin(lat * rad) * Math.sin(tilt)) / (Math.cos(lat * rad) * Math.cos(tilt));
    var half = 4 * Math.acos(Math.max(-1, Math.min(1, cos))) / rad;
    var minute = local.getUTCHours() * 60 + local.getUTCMinutes();
    var past = Math.abs((minute - noon + 2160) % 1440 - 720);
    /* Dusk, which is also dawn: from an hour before sunset to half an hour after it. */
    var hour = past < half - 60 ? 'day' : past < half + 30 ? 'dusk' : 'night';

    function season(scene) {
      if (scene !== 'print') return CALENDAR[scene][month];
      if (Math.abs(lat) < 23.5) return 'summer';
      var name = CALENDAR.print[lat < 0 ? (month + 6) % 12 : month];
      /* No snow for places that don't get it. */
      return name === 'winter' && Math.abs(lat) < 38 ? (month % 6 === 1 ? 'spring' : 'autumn') : name;
    }
    var scene = region === 'Australia' ? 'ink' : /^(Kolkata|Calcutta|Dhaka|Kathmandu|Katmandu|Karachi|Colombo|Thimphu)$/.test(city) ? 'painting' : 'print';
    return { scene: scene, hour: hour, season: season };
  }

  var SCENES = ['painting', 'ink', 'print'];
  function here() {
    var now = new Date(), zone = '';
    try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    return visit(zone, now, -now.getTimezoneOffset());
  }
  function saved() {
    try { var v = localStorage.getItem('view'); return v === 'plain' || SCENES.indexOf(v) >= 0 ? v : null; } catch (e) { return null; }
  }
  /* The scene for this place, unless the visitor asks their browser to save data. */
  function usual() { return navigator.connection && navigator.connection.saveData ? 'plain' : here().scene; }

  /* The page and the picture share one sky. After dark the page goes dark too, unless the visitor picked the light theme:
     then the picture stops at dusk. A dark page always has the night picture. */
  var picked = root.getAttribute('data-theme'), system = matchMedia('(prefers-color-scheme: dark)');
  function settle() {
    var view = root.getAttribute('data-view'), now = here(), night = now.hour === 'night', dark = picked ? picked === 'dark' : system.matches || night;
    if (view === 'plain') { if (!picked) root.removeAttribute('data-theme'); return ''; }
    if (!picked) root.setAttribute('data-theme', dark ? 'dark' : 'light');
    root.setAttribute('data-season', now.season(view));
    root.setAttribute('data-hour', dark ? 'night' : night ? 'dusk' : now.hour);
    return '/assets/short/' + [view, root.getAttribute('data-season'), root.getAttribute('data-hour')].join('-');
  }
  root.setAttribute('data-view', saved() || usual());
  settle();

  document.addEventListener('DOMContentLoaded', function () {
    var art = document.querySelector('.art'), buttons = document.querySelectorAll('.views button'), shown = '';
    var wide = matchMedia('(min-width: 900px)'), still = matchMedia('(prefers-reduced-motion: reduce)');
    function draw() {
      var file = settle(), left = 2;
      buttons.forEach(function (b) { b.setAttribute('aria-pressed', b.value === root.getAttribute('data-view')); });
      var picture = file && file + (wide.matches ? '' : '-small') + '.webp';
      if (picture === shown) return;
      shown = picture;
      art.classList.remove('on');
      if (file) [['--picture', picture], ['--drift', file + '-drift.webp']].forEach(function (part) {
        var img = new Image();
        img.onload = function () {
          if (picture !== shown) return;
          art.style.setProperty(part[0], 'url("' + part[1] + '")');
          if (!--left) { read = -1; follow(); art.classList.add('on'); }
        };
        img.src = part[1];
      });
    }

    /* How far down the page the reader is. It eases there, so a flick of the wheel becomes a glide. */
    var read = -1, frame = 0;
    function follow() {
      var room = root.scrollHeight - innerHeight, to = still.matches || room <= 0 ? .3 : Math.min(1, Math.max(0, scrollY / room));
      read = read < 0 || Math.abs(to - read) < .0005 ? to : read + (to - read) * .14;
      art.style.setProperty('--read', read.toFixed(4));
      frame = read === to ? 0 : requestAnimationFrame(follow);
    }
    function wake() { if (!frame && shown) frame = requestAnimationFrame(follow); }
    addEventListener('scroll', wake, { passive: true });
    addEventListener('resize', wake);

    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        root.setAttribute('data-view', b.value);
        /* Picking the usual scene goes back to following the visitor's place. */
        try { if (b.value === usual()) localStorage.removeItem('view'); else localStorage.setItem('view', b.value); } catch (e) {}
        draw();
      });
    });
    /* A page left open moves on with the day. */
    document.addEventListener('visibilitychange', function () { if (!document.hidden) draw(); });
    [wide, system].forEach(function (m) { if (m.addEventListener) m.addEventListener('change', draw); });
    draw();
  });
})(document.documentElement);

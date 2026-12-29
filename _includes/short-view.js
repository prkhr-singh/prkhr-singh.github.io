/* The picture beside the words on /short/: which scene, in which season, at what time of day.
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

  var ALT = {
    painting: 'Painting of a mango tree in a flowering field, with a small train passing',
    ink: 'Ink and wash picture of a gum tree, with a small train on the line',
    print: 'Block print of a windpump over striped fields, with a small train on a viaduct'
  };
  function here() {
    var now = new Date(), zone = '';
    try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    return visit(zone, now, -now.getTimezoneOffset());
  }
  function saved() {
    try { var v = localStorage.getItem('view'); return v === 'plain' || v in ALT ? v : null; } catch (e) { return null; }
  }
  /* The scene for this place, unless the visitor asks their browser to save data. */
  function usual() { return navigator.connection && navigator.connection.saveData ? 'plain' : here().scene; }

  root.setAttribute('data-view', saved() || usual());

  document.addEventListener('DOMContentLoaded', function () {
    var art = document.querySelector('.art'), buttons = document.querySelectorAll('.views button'), shown = '';
    function draw() {
      var view = root.getAttribute('data-view'), now = here(), file = '';
      buttons.forEach(function (b) { b.setAttribute('aria-pressed', b.value === view); });
      if (view !== 'plain') file = '/assets/short/' + view + '-' + now.season(view) + '-' + now.hour;
      if (file === shown) return;
      shown = file;
      art.textContent = '';
      if (!file) return;
      var picture = document.createElement('picture'), tall = document.createElement('source'), img = new Image();
      tall.media = '(min-width: 900px)';
      tall.srcset = file + '-tall.webp';
      img.alt = ALT[view];
      img.onload = function () { img.className = 'on'; };
      picture.append(tall, img);
      art.append(picture);
      img.src = file + '-wide.webp';
    }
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
    draw();
  });
})(document.documentElement);

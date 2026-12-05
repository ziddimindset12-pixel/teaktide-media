/* Teak & Tide motion layer (Dec 2026). Light CSS/canvas animation only.
   Loaded by app.js on every page. Everything degrades to the static page
   when JS is off or the visitor prefers reduced motion. */
(function () {
  "use strict";
  var RM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var doc = document.documentElement;
  doc.classList.add("mo");
  var DPR = Math.min(window.devicePixelRatio || 1, 2);
  var RAD = Math.PI / 180;

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function onView(el, cb, opts) {
    if (!("IntersectionObserver" in window)) { cb(true); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { cb(e.isIntersecting, io); }); }, opts || { threshold: 0.2 });
    io.observe(el); return io;
  }

  /* ---------- globe maths (orthographic projection) ---------- */
  function vec(lat, lon) { lat *= RAD; lon *= RAD; return [Math.cos(lat) * Math.cos(lon), Math.cos(lat) * Math.sin(lon), Math.sin(lat)]; }
  function toLL(v) { return [Math.asin(Math.max(-1, Math.min(1, v[2]))) / RAD, Math.atan2(v[1], v[0]) / RAD]; }
  function arc(a, b, n) {
    var A = vec(a[0], a[1]), B = vec(b[0], b[1]);
    var d = Math.acos(Math.max(-1, Math.min(1, A[0] * B[0] + A[1] * B[1] + A[2] * B[2]))), s = Math.sin(d), out = [];
    for (var i = 0; i <= n; i++) {
      var t = i / n, k1 = Math.sin((1 - t) * d) / s, k2 = Math.sin(t * d) / s;
      out.push(toLL([k1 * A[0] + k2 * B[0], k1 * A[1] + k2 * B[1], k1 * A[2] + k2 * B[2]]).concat([Math.sin(Math.PI * t)]));
    }
    out.dist = d / RAD; return out;
  }
  function proj(lat, lon, c) {
    var p = lat * RAD, l = (lon - c.lon) * RAD, p0 = c.lat * RAD;
    var cosc = Math.sin(p0) * Math.sin(p) + Math.cos(p0) * Math.cos(p) * Math.cos(l);
    return { x: Math.cos(p) * Math.sin(l), y: Math.cos(p0) * Math.sin(p) - Math.sin(p0) * Math.cos(p) * Math.cos(l), v: cosc };
  }
  function sizeCanvas(cv) {
    var r = cv.getBoundingClientRect(); var w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height || r.width));
    if (cv.width !== w * DPR || cv.height !== h * DPR) { cv.width = w * DPR; cv.height = h * DPR; }
    return { w: w, h: h };
  }

  var INDIA = [18.95, 72.95]; /* Nhava Sheva (JNPT) */
  var PORTS = {
    "New York": [40.7, -74.0], "Savannah": [32.08, -81.09], "Houston": [29.73, -95.27], "Los Angeles": [33.74, -118.27],
    "Vancouver": [49.29, -123.11], "Montreal": [45.5, -73.55], "Manzanillo": [19.05, -104.32], "Cartagena": [10.39, -75.51],
    "Callao": [-12.05, -77.15], "San Antonio": [-33.59, -71.62], "Santos": [-23.96, -46.33], "Buenos Aires": [-34.6, -58.37],
    "Felixstowe": [51.96, 1.35], "Dublin": [53.35, -6.2], "Rotterdam": [51.95, 4.14], "Antwerp": [51.26, 4.4],
    "Hamburg": [53.54, 9.97], "Le Havre": [49.48, 0.11], "Valencia": [39.45, -0.32], "Lisbon": [38.7, -9.15],
    "Genoa": [44.41, 8.92], "Koper": [45.55, 13.73], "Gothenburg": [57.69, 11.86], "Gdansk": [54.4, 18.67],
    "Piraeus": [37.94, 23.64], "Casablanca": [33.6, -7.62], "Alexandria": [31.2, 29.88], "Haifa": [32.82, 35.0],
    "Aqaba": [29.52, 35.0], "Jeddah": [21.48, 39.17], "Dammam": [26.43, 50.1], "Jebel Ali": [25.01, 55.06],
    "Hamad": [24.98, 51.6], "Shuwaikh": [29.35, 47.93], "Sohar": [24.5, 56.62], "Khalifa Bin Salman": [26.2, 50.7],
    "Mombasa": [-4.05, 39.67], "Durban": [-29.87, 31.03], "Lagos": [6.44, 3.38], "Singapore": [1.26, 103.84],
    "Port Klang": [3.0, 101.39], "Ho Chi Minh City": [10.77, 106.75], "Laem Chabang": [13.08, 100.88], "Busan": [35.1, 129.04],
    "Yokohama": [35.45, 139.65], "Sydney": [-33.86, 151.2], "Melbourne": [-37.82, 144.92], "Auckland": [-36.84, 174.77]
  };

  /* Sea lanes: waypoints so routes follow real shipping lanes (Suez, Gibraltar, Malacca, Cape, Panama) */
  var L = {
    south: [[14, 72.4], [7.2, 76.6], [5.6, 80.6]],
    malacca: [[6.3, 94.2], [5.4, 97.6], [3.5, 100.1], [2, 101.9], [1.2, 103.7]],
    suez: [[17, 68], [13.4, 52], [12.6, 43.4], [16, 41.5], [20, 38.6], [27.6, 33.9], [29.9, 32.55], [31.4, 32.3]],
    med: [[33.6, 28], [35.6, 20], [37.0, 11.8], [37.7, 6], [36.6, -1], [35.95, -5.7]],
    neu: [[36.7, -9.5], [43.4, -10], [48.4, -5.9], [50, -1.5], [50.9, 1.3], [51.4, 2.5]],
    atl: [[36, -13]],
    gulf: [[22.5, 62.5], [26.3, 56.7]],
    cape: [[5, 66], [-12, 55], [-27, 47]],
    capeW: [[-35.3, 25], [-34.9, 18]],
    pacific: [[5, 106], [15, 113], [21, 121.2]],
    panama: [[18.4, -64], [12.5, -73], [9.4, -79.9], [8.6, -79.5], [6, -80.6]]
  };
  function lane() { var out = []; for (var i = 0; i < arguments.length; i++) { var a = arguments[i]; out = out.concat(typeof a === "string" ? L[a] : a); } return out; }
  var LANES = {
    "New York": lane("suez", "med", "atl", [[40.2, -71]]), "Savannah": lane("suez", "med", "atl", [[31.9, -79.6]]),
    "Houston": lane("suez", "med", "atl", [[27, -72], [24.2, -81.3], [25.5, -87], [28.8, -94.3]]),
    "Montreal": lane("suez", "med", "atl", [[46.5, -50], [47.4, -59.9], [49.3, -64.8], [48.4, -69]]),
    "Cartagena": lane("suez", "med", "atl", [[18.4, -64], [12.5, -73]]),
    "Callao": lane("suez", "med", "atl", "panama", [[-5, -82]]), "San Antonio": lane("suez", "med", "atl", "panama", [[-5, -82], [-20, -74]]),
    "Manzanillo": lane("suez", "med", "atl", "panama", [[7, -82], [14, -95]]),
    "Los Angeles": lane("south", "malacca", "pacific", [[28, 131], [34, 142]]), "Vancouver": lane("south", "malacca", "pacific", [[28, 131], [34, 142], [46, -160]]),
    "Santos": lane("cape", "capeW"), "Buenos Aires": lane("cape", "capeW", [[-36, -53], [-35, -56.5]]),
    "Lagos": lane("cape", "capeW", [[-20, 6], [2, 3.5]]), "Durban": lane("cape", [[-30, 33]]), "Mombasa": [[10, 60], [0, 48]],
    "Felixstowe": lane("suez", "med", "neu", [[51.7, 1.8]]), "Dublin": lane("suez", "med", [[36.7, -9.5], [43.4, -10], [48.4, -5.9], [51.2, -6.4], [53.2, -5.7]]),
    "Rotterdam": lane("suez", "med", "neu"), "Antwerp": lane("suez", "med", "neu", [[51.45, 3.6]]),
    "Hamburg": lane("suez", "med", "neu", [[53.4, 4.5], [54, 8.2]]), "Le Havre": lane("suez", "med", [[36.7, -9.5], [43.4, -10], [48.4, -5.9], [50, -1.5]]),
    "Gothenburg": lane("suez", "med", "neu", [[53.4, 4.5], [57.5, 7.5], [57.9, 10.6]]),
    "Gdansk": lane("suez", "med", "neu", [[53.4, 4.5], [57.5, 7.5], [57.9, 10.6], [56.1, 12.6], [55.3, 13], [54.9, 16]]),
    "Valencia": lane("suez", [[33.6, 28], [35.6, 20], [37.0, 11.8], [38.2, 1]]), "Lisbon": lane("suez", "med", [[36.7, -9.3]]),
    "Casablanca": lane("suez", "med", [[35.2, -7.2]]), "Genoa": lane("suez", [[33.6, 28], [35.6, 20], [37.0, 11.8], [37.6, 11.3], [39.5, 11], [42.5, 10]]),
    "Koper": lane("suez", [[33.6, 28], [35.6, 20], [39.3, 19.1], [42.5, 16], [44.8, 13.2]]),
    "Piraeus": lane("suez", [[34.8, 27.2], [36.4, 25.6]]), "Alexandria": lane("suez", [[31.6, 30.6]]), "Haifa": lane("suez", [[32.3, 33.9]]),
    "Aqaba": lane([[17, 68], [13.4, 52], [12.6, 43.4], [16, 41.5], [20, 38.6], [27.9, 34.5]]), "Jeddah": lane([[17, 68], [13.4, 52], [12.6, 43.4], [17, 40.6]]),
    "Jebel Ali": lane("gulf", [[26.1, 55.4]]), "Sohar": [[22.5, 62.5]], "Hamad": lane("gulf", [[26.6, 53], [25.6, 52.2]]),
    "Khalifa Bin Salman": lane("gulf", [[26.6, 53], [27, 51.5]]), "Dammam": lane("gulf", [[26.6, 53], [27, 51.5], [26.7, 50.4]]),
    "Shuwaikh": lane("gulf", [[26.6, 53], [27.5, 51], [29.2, 48.6]]),
    "Singapore": lane("south", "malacca"), "Port Klang": lane("south", [[6.3, 94.2], [5.4, 97.6], [3.5, 100.1]]),
    "Ho Chi Minh City": lane("south", "malacca", [[1.6, 104.6], [6, 106], [9.8, 107.2]]),
    "Laem Chabang": lane("south", "malacca", [[1.6, 104.6], [8, 102.6], [12.5, 100.7]]),
    "Busan": lane("south", "malacca", "pacific", [[29, 126], [33.6, 128.6]]), "Yokohama": lane("south", "malacca", "pacific", [[28, 131], [33.3, 138], [34.8, 139.9]]),
    "Melbourne": lane("south", [[-10, 100], [-36, 114.5], [-36.3, 132], [-39.4, 143.4], [-38.3, 144.7]]),
    "Sydney": lane("south", [[-10, 100], [-36, 114.5], [-36.3, 132], [-39.5, 145.6], [-38.5, 149.6], [-34.2, 151.4]]),
    "Auckland": lane("south", [[-10, 100], [-36, 114.5], [-36.3, 132], [-39.5, 145.6], [-38.5, 149.6], [-34.6, 156], [-34, 173.4], [-35.6, 174.9], [-36.6, 175]])
  };
  function seaPath(name) {
    var pts = [INDIA].concat(LANES[name] || []).concat([PORTS[name]]), out = [], dist = 0;
    for (var i = 0; i < pts.length - 1; i++) {
      var seg = arc(pts[i], pts[i + 1], 2); var n = Math.max(2, Math.ceil(seg.dist / 1.5));
      seg = arc(pts[i], pts[i + 1], n); dist += seg.dist; if (i) seg.shift(); out = out.concat(seg);
    }
    for (var j = 0; j < out.length; j++) out[j][2] = Math.sin(Math.PI * j / (out.length - 1));
    out.dist = dist; out.name = name; return out;
  }

  /* ---------- 1. hero globe: routes from India to the whole world ---------- */
  function heroGlobe() {
    var old = $(".hero svg.globe"); if (!old) return;
    var cv = document.createElement("canvas");
    cv.className = "globe globe-live"; cv.setAttribute("aria-hidden", "true");
    old.parentNode.replaceChild(cv, old);
    var ctx = cv.getContext("2d"); if (!ctx) return;
    var routes = Object.keys(PORTS).map(function (k, i) { var a = seaPath(k); a.off = (i * 0.137) % 1; a.lift = 0.015; a.speed = 4 + a.dist / 18; return a; });
    var c = { lat: -12, lon: 72 }, running = false, last = 0, t0 = performance.now();

    function draw(now) {
      var S = sizeCanvas(cv), W = S.w, H = S.h, R = Math.min(W, H) * 0.46, cx = W / 2, cy = H / 2;
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.clearRect(0, 0, W, H);
      var g = ctx.createRadialGradient(cx - R * 0.35, cy - R * 0.4, R * 0.1, cx, cy, R);
      g.addColorStop(0, "rgba(255,255,255,0.95)"); g.addColorStop(1, "rgba(233,223,201,0.55)");
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R, 0, 7); ctx.fill();
      ctx.lineWidth = 1; ctx.strokeStyle = "rgba(196,146,74,0.55)"; ctx.stroke();
      /* graticule */
      ctx.strokeStyle = "rgba(168,116,44,0.22)"; ctx.lineWidth = 0.8;
      function line(pts) { var on = false; ctx.beginPath(); pts.forEach(function (q) { var p = proj(q[0], q[1], c); if (p.v > 0) { var X = cx + p.x * R, Y = cy - p.y * R; if (on) ctx.lineTo(X, Y); else ctx.moveTo(X, Y); on = true; } else on = false; }); ctx.stroke(); }
      for (var lo = -180; lo < 180; lo += 30) { var m = []; for (var la = -90; la <= 90; la += 5) m.push([la, lo]); line(m); }
      for (var la2 = -60; la2 <= 60; la2 += 30) { var pr = []; for (var lo2 = -180; lo2 <= 180; lo2 += 5) pr.push([la2, lo2]); line(pr); }
      /* routes */
      var T = (now - t0) / 1000;
      routes.forEach(function (a) {
        var on = false; ctx.beginPath();
        for (var i = 0; i < a.length; i++) {
          var q = a[i], p = proj(q[0], q[1], c), h = 1 + a.lift * q[2];
          if (p.v > -0.05) { var X = cx + p.x * R * h, Y = cy - p.y * R * h; if (on) ctx.lineTo(X, Y); else ctx.moveTo(X, Y); on = true; } else on = false;
        }
        ctx.strokeStyle = "rgba(168,116,44,0.6)"; ctx.lineWidth = 1.2; ctx.stroke();
        var k = Math.floor((((T / a.speed) + a.off) % 1) * (a.length - 1)), s = a[k], ps = proj(s[0], s[1], c), hs = 1 + a.lift * s[2];
        if (ps.v > 0) { ctx.fillStyle = "#0c3326"; ctx.beginPath(); ctx.arc(cx + ps.x * R * hs, cy - ps.y * R * hs, 2.1, 0, 7); ctx.fill(); }
        var e = a[a.length - 1], pe = proj(e[0], e[1], c);
        if (pe.v > 0) { ctx.fillStyle = "#c4924a"; ctx.beginPath(); ctx.arc(cx + pe.x * R, cy - pe.y * R, 2.6, 0, 7); ctx.fill(); }
      });
      var pi = proj(INDIA[0], INDIA[1], c);
      if (pi.v > 0) {
        var X = cx + pi.x * R, Y = cy - pi.y * R, ph = (T % 2) / 2;
        ctx.strokeStyle = "rgba(224,123,31," + (0.7 * (1 - ph)) + ")"; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(X, Y, 4 + ph * 14, 0, 7); ctx.stroke();
        ctx.fillStyle = "#e07b1f"; ctx.beginPath(); ctx.arc(X, Y, 4.2, 0, 7); ctx.fill(); ctx.strokeStyle = "#fff"; ctx.lineWidth = 1.5; ctx.stroke();
      }
    }
    function loop(now) {
      if (!running) return;
      if (now - last > 30) { c.lon = 72 + 85 * Math.sin(((now - t0) / 1000) * Math.PI * 2 / 60); draw(now); last = now; } /* sways east-west once a minute, India always in view */
      requestAnimationFrame(loop);
    }
    function start() { if (running || RM) return; running = true; requestAnimationFrame(loop); }
    function stop() { running = false; }
    draw(performance.now());
    if (RM) return;
    onView(cv, function (v) { if (v && !document.hidden) start(); else stop(); }, { threshold: 0 });
    document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else if (cv.getBoundingClientRect().top < innerHeight) start(); });
    window.addEventListener("resize", function () { draw(performance.now()); });
  }

  /* ---------- 7. sea route on country guides ---------- */
  var ROUTE_MAP = [
    [/to-usa|usa-buyers/, ["New York", "Los Angeles"]], [/to-canada|au-canada/, ["Montreal", "Vancouver"]],
    [/to-uk|uk-buyers/, ["Felixstowe"]], [/to-ireland/, ["Dublin"]], [/to-germany|nach-deutschland/, ["Hamburg"]],
    [/to-netherlands|naar-nederland/, ["Rotterdam"]], [/to-belgium|en-belgique/, ["Antwerp"]], [/to-france|en-france/, ["Le Havre"]],
    [/to-italy|in-italia/, ["Genoa"]], [/to-spain|a-espana/, ["Valencia"]], [/to-sweden/, ["Gothenburg"]], [/do-polski/, ["Gdansk"]],
    [/nach-oesterreich/, ["Hamburg", "Koper"]], [/in-die-schweiz/, ["Rotterdam", "Genoa"]], [/european-buyers/, ["Rotterdam", "Hamburg"]],
    [/para-portugal/, ["Lisbon"]], [/o-brasil/, ["Santos"]], [/a-chile/, ["San Antonio"]], [/a-colombia/, ["Cartagena"]], [/a-peru/, ["Callao"]],
    [/au-maroc/, ["Casablanca"]], [/to-egypt/, ["Alexandria"]], [/to-jordan/, ["Aqaba"]], [/to-israel/, ["Haifa"]],
    [/to-saudi-arabia/, ["Jeddah", "Dammam"]], [/to-uae|uae-buyers/, ["Jebel Ali"]], [/to-qatar/, ["Hamad"]], [/to-kuwait/, ["Shuwaikh"]],
    [/to-oman/, ["Sohar"]], [/to-bahrain/, ["Khalifa Bin Salman"]], [/to-south-africa/, ["Durban"]], [/to-singapore/, ["Singapore"]],
    [/to-malaysia/, ["Port Klang"]], [/to-vietnam/, ["Ho Chi Minh City"]], [/to-japan|nihon/, ["Yokohama"]], [/ko\/indo-suip/, ["Busan"]],
    [/australian-buyers/, ["Sydney", "Melbourne"]], [/to-new-zealand/, ["Auckland"]]
  ];
  var ROUTE_T = { en: "Sea route from India", es: "Ruta marítima desde la India", fr: "Route maritime depuis l’Inde", de: "Seeweg ab Indien",
    ar: "الطريق البحري من الهند", pt: "Rota marítima a partir da Índia", it: "Rotta marittima dall’India", nl: "Zeeroute vanuit India",
    ja: "インドからの海上ルート", ko: "인도발 해상 운송 경로", pl: "Trasa morska z Indii" };
  function routeFigure() {
    var path = location.pathname, dest = null;
    if (!/import|importar|importer|importare|importeren|yunyu|suip|buyers/.test(path)) return;
    for (var i = 0; i < ROUTE_MAP.length; i++) if (ROUTE_MAP[i][0].test(path)) { dest = ROUTE_MAP[i][1]; break; }
    var art = $("[data-view].on .article") || $(".article"); if (!dest || !art) return;
    var h2 = $("h2", art); if (!h2) return;
    var langEl = art.closest("[lang]"), lang = ((langEl && langEl.getAttribute("lang")) || doc.lang || "en").slice(0, 2);
    var fig = document.createElement("figure"); fig.className = "sea-route";
    fig.innerHTML = '<canvas aria-hidden="true"></canvas><figcaption><b></b><span></span></figcaption>';
    $("b", fig).textContent = ROUTE_T[lang] || ROUTE_T.en;
    $("span", fig).textContent = "Nhava Sheva / Mundra → " + dest.join(" · ");
    h2.parentNode.insertBefore(fig, h2);
    var cv = $("canvas", fig), ctx = cv.getContext("2d"); if (!ctx) return;
    var routes = dest.map(function (k) { return seaPath(k); });
    var sum = [0, 0, 0], all = []; routes.forEach(function (a) { all = all.concat(a); }); all.forEach(function (p) { var v = vec(p[0], p[1]); sum[0] += v[0]; sum[1] += v[1]; sum[2] += v[2]; });
    var n = Math.hypot(sum[0], sum[1], sum[2]); var mid = toLL([sum[0] / n, sum[1] / n, sum[2] / n]);
    var c = { lat: Math.max(-60, Math.min(60, mid[0])), lon: mid[1] };
    var C = vec(c.lat, c.lon), span = 0; all.forEach(function (p) { var v = vec(p[0], p[1]); span = Math.max(span, Math.acos(Math.max(-1, Math.min(1, v[0] * C[0] + v[1] * C[1] + v[2] * C[2]))) / RAD); });
    var t0 = performance.now(), running = false, last = 0;
    function draw(now) {
      var S = sizeCanvas(cv), W = S.w, H = S.h, cx = W / 2, cy = H / 2;
      var R = Math.min((Math.min(H * 0.44, W * 0.46)) / Math.sin(Math.min(88, span + 6) * RAD), W * 2.2);
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.clearRect(0, 0, W, H);
      ctx.save(); ctx.beginPath(); ctx.arc(cx, cy, R, 0, 7); ctx.clip();
      var g = ctx.createRadialGradient(cx - R * 0.3, cy - R * 0.4, R * 0.05, cx, cy, R); g.addColorStop(0, "#175a43"); g.addColorStop(1, "#082519");
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = "rgba(226,181,111,0.16)"; ctx.lineWidth = 0.8;
      function line(pts) { var on = false; ctx.beginPath(); pts.forEach(function (q) { var p = proj(q[0], q[1], c); if (p.v > 0) { var X = cx + p.x * R, Y = cy - p.y * R; if (on) ctx.lineTo(X, Y); else ctx.moveTo(X, Y); on = true; } else on = false; }); ctx.stroke(); }
      for (var lo = -180; lo < 180; lo += 15) { var m = []; for (var la = -90; la <= 90; la += 3) m.push([la, lo]); line(m); }
      for (var la2 = -75; la2 <= 75; la2 += 15) { var pr = []; for (var lo2 = -180; lo2 <= 180; lo2 += 3) pr.push([la2, lo2]); line(pr); }
      ctx.restore();
      var T = (now - t0) / 1000;
      ctx.font = "600 13px Jost, system-ui, sans-serif"; ctx.textBaseline = "middle";
      routes.forEach(function (a, j) {
        ctx.setLineDash([5, 6]); ctx.lineDashOffset = -T * 14; ctx.strokeStyle = "#e2b56f"; ctx.lineWidth = 1.8; ctx.beginPath();
        var on = false;
        a.forEach(function (q) { var p = proj(q[0], q[1], c), h = 1; if (p.v > 0) { var X = cx + p.x * R * h, Y = cy - p.y * R * h; if (on) ctx.lineTo(X, Y); else ctx.moveTo(X, Y); on = true; } else on = false; });
        ctx.stroke(); ctx.setLineDash([]);
        var k = Math.floor((((T / 9) + j * 0.5) % 1) * (a.length - 1)), s = a[k], ps = proj(s[0], s[1], c), hs = 1;
        if (ps.v > 0) { ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(cx + ps.x * R * hs, cy - ps.y * R * hs, 3.4, 0, 7); ctx.fill(); }
        var e = PORTS[a.name], pe = proj(e[0], e[1], c);
        if (pe.v > 0) {
          var X = cx + pe.x * R, Y = cy - pe.y * R;
          ctx.fillStyle = "#e2b56f"; ctx.beginPath(); ctx.arc(X, Y, 4.5, 0, 7); ctx.fill();
          var tw = ctx.measureText(a.name).width, right = j % 2 ? true : X + 10 + tw < W - 6, LX = right ? X + 10 : X - 10 - tw;
          var LY = j % 2 ? Y + 14 : Y - 12; LY = Math.max(10, Math.min(H - 10, LY));
          ctx.fillStyle = "#fff"; ctx.fillText(a.name, Math.max(6, Math.min(W - 6 - tw, LX)), LY);
        }
      });
      var pi = proj(INDIA[0], INDIA[1], c);
      if (pi.v > 0) {
        var IX = cx + pi.x * R, IY = cy - pi.y * R, ph = (T % 2) / 2;
        ctx.strokeStyle = "rgba(255,153,51," + (0.8 * (1 - ph)) + ")"; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(IX, IY, 5 + ph * 14, 0, 7); ctx.stroke();
        ctx.fillStyle = "#ff9933"; ctx.beginPath(); ctx.arc(IX, IY, 5, 0, 7); ctx.fill(); ctx.strokeStyle = "#fff"; ctx.lineWidth = 1.6; ctx.stroke();
        ctx.fillStyle = "#fff"; var lbl = "India"; var lw = ctx.measureText(lbl).width;
        ctx.fillText(lbl, IX + 10 + lw < W - 6 ? IX + 10 : IX - 10 - lw, IY + 14);
      }
    }
    function loop(now) { if (!running) return; if (now - last > 30) { draw(now); last = now; } requestAnimationFrame(loop); }
    draw(performance.now());
    if (RM) return;
    onView(cv, function (v) { if (v && !document.hidden) { if (!running) { running = true; requestAnimationFrame(loop); } } else running = false; }, { threshold: 0 });
    window.addEventListener("resize", function () { draw(performance.now()); });
  }

  /* ---------- 3. counting numbers ---------- */
  function fmt(n, dec) { return n.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }); }
  function countUp() {
    $$("[data-count]").forEach(function (el) {
      var to = parseFloat(el.getAttribute("data-count")), suf = el.getAttribute("data-suffix") || "";
      if (RM) { el.textContent = fmt(to, 0) + suf; return; }
      el.textContent = "0" + suf;
      onView(el, function (v, io) {
        if (!v) return; io.disconnect();
        var t0 = performance.now();
        (function tick(t) { var p = Math.min(1, (t - t0) / 1400), e = 1 - Math.pow(1 - p, 3); el.textContent = fmt(to * e, 0) + suf; if (p < 1) requestAnimationFrame(tick); })(t0);
      }, { threshold: 0.6 });
    });
  }

  /* ---------- 4. reveal on scroll ---------- */
  function reveal() {
    if (RM || !("IntersectionObserver" in window)) return;
    var sel = ".block .sec-head, .card, .hk-card, .ctry, .grid3 > *, .fd-box, .ck-banner, .cta-band .wrap, .sea-route, .faq-item, details.faq";
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    $$(sel).forEach(function (el) {
      if (el.getBoundingClientRect().top < innerHeight * 0.92) return; /* already on screen: leave it alone */
      var sib = el.parentNode ? Array.prototype.indexOf.call(el.parentNode.children, el) : 0;
      el.classList.add("rv"); el.style.transitionDelay = Math.min(sib, 4) * 0.08 + "s"; io.observe(el);
    });
  }

  /* ---------- 5. category slider on phones (homepage) ---------- */
  function catSlider() {
    var g = $("#home-cats"); if (!g) return;
    var nav = document.createElement("div"); nav.className = "cat-nav";
    nav.innerHTML = '<button type="button" aria-label="Previous category">‹</button><span class="cat-dots"></span><button type="button" aria-label="Next category">›</button>';
    g.parentNode.insertBefore(nav, g.nextSibling);
    var cards = $$(".card", g), dots = $(".cat-dots", nav);
    dots.innerHTML = cards.map(function () { return "<i></i>"; }).join("");
    function idx() { var w = cards[0].getBoundingClientRect().width + 14; return Math.round(g.scrollLeft / w); }
    function go(i) { i = (i + cards.length) % cards.length; g.scrollTo({ left: cards[i].offsetLeft - cards[0].offsetLeft, behavior: RM ? "auto" : "smooth" }); }
    var bt = $$("button", nav); bt[0].onclick = function () { stopAuto(); go(idx() - 1); }; bt[1].onclick = function () { stopAuto(); go(idx() + 1); };
    function mark() { var i = idx(); $$("i", dots).forEach(function (d, j) { d.classList.toggle("on", j === i); }); }
    g.addEventListener("scroll", function () { window.requestAnimationFrame(mark); }, { passive: true }); mark();
    var timer = null, live = false;
    function stopAuto() { clearInterval(timer); timer = null; }
    function isSlider() { return getComputedStyle(g).display === "flex"; }
    if (!RM) {
      onView(g, function (v) { live = v; if (v && isSlider() && !timer) timer = setInterval(function () { if (live) go(idx() + 1); }, 3800); if (!v) stopAuto(); }, { threshold: 0.5 });
      ["touchstart", "pointerdown", "wheel"].forEach(function (ev) { g.addEventListener(ev, stopAuto, { passive: true }); });
    }
  }

  /* ---------- 8. category art: frame for zoom and light sweep ---------- */
  function catArt() {
    $$(".card > svg.art").forEach(function (svg) {
      var w = document.createElement("span"); w.className = "art-frame";
      svg.parentNode.insertBefore(w, svg); w.appendChild(svg);
    });
  }

  /* ---------- 6. how it works: line fills step by step ---------- */
  function steps() {
    $$("ol.route").forEach(function (ol) {
      if (RM || ol.getBoundingClientRect().top < innerHeight * 0.85) { ol.classList.add("in"); return; }
      ol.classList.add("rv-steps");
      onView(ol, function (v, io) { if (v) { ol.classList.add("in"); io.disconnect(); } }, { threshold: 0.3 });
    });
  }

  /* ---------- 9. calculator results count to the new number ---------- */
  function toolNumbers() {
    if (RM) return;
    $$('[id$="-out"]:not(#t-out)').forEach(function (box) {
      var prev = [], busy = false;
      var mo = new MutationObserver(function () {
        if (busy) return;
        var nodes = [], tw = document.createTreeWalker(box, NodeFilter.SHOW_TEXT, null), n;
        while ((n = tw.nextNode())) if (/\d/.test(n.nodeValue)) nodes.push(n);
        var jobs = [];
        nodes.forEach(function (node, i) {
          var txt = node.nodeValue, m = txt.match(/-?\d[\d,]*(\.\d+)?/);
          if (!m) return;
          var to = parseFloat(m[0].replace(/,/g, "")), dec = m[1] ? m[1].length - 1 : 0, from = prev[i] == null ? 0 : prev[i];
          prev[i] = to;
          if (from === to || Math.abs(to) < 1 || m[0].replace(/,/g, "").length === 4 && /^(19|20)\d\d$/.test(m[0])) return;
          jobs.push({ node: node, pre: txt.slice(0, m.index), post: txt.slice(m.index + m[0].length), from: from, to: to, dec: dec, comma: m[0].indexOf(",") > -1 || Math.abs(to) >= 1000 });
        });
        prev.length = nodes.length;
        if (!jobs.length) return;
        var t0 = performance.now();
        (function tick(t) {
          var p = Math.min(1, (t - t0) / 550), e = 1 - Math.pow(1 - p, 3); busy = true;
          jobs.forEach(function (j) { var v = j.from + (j.to - j.from) * e; j.node.nodeValue = j.pre + (j.comma ? fmt(v, j.dec) : v.toFixed(j.dec)) + j.post; });
          busy = false; mo.takeRecords();
          if (p < 1) requestAnimationFrame(tick);
        })(t0);
      });
      mo.observe(box, { childList: true, subtree: true, characterData: true });
    });
  }

  /* ---------- extras: header shadow, reading bar, hero wave light ---------- */
  function header() {
    var h = $("header"); if (!h) return;
    var f = function () { h.classList.toggle("scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", f, { passive: true }); f();
  }
  function readBar() {
    var art = $("[data-view].on .article") || $(".article"); if (!art || art.textContent.length < 2500) return;
    var bar = document.createElement("div"); bar.className = "read-bar"; bar.setAttribute("aria-hidden", "true"); document.body.appendChild(bar);
    var f = function () { var r = art.getBoundingClientRect(), p = Math.max(0, Math.min(1, -r.top / Math.max(1, r.height - innerHeight))); bar.style.transform = "scaleX(" + p + ")"; };
    window.addEventListener("scroll", f, { passive: true }); window.addEventListener("resize", f); f();
  }
  function waveLight() {
    if (RM) return;
    var p = $(".hero .waves path[stroke]"); if (!p) return;
    var q = p.cloneNode(); q.setAttribute("stroke", "#fff8e6"); q.setAttribute("stroke-width", "3"); q.setAttribute("class", "wave-glint");
    p.parentNode.appendChild(q);
  }


  /* ---------- form success: check mark draws itself ---------- */
  function formSuccess() {
    ["f-status", "ck-status", "sr-box"].forEach(function (id) {
      var box = document.getElementById(id); if (!box) return;
      var mo = new MutationObserver(function () {
        if (!/thank you/i.test(box.textContent) || box.querySelector(".ok-check")) return;
        var tick = document.createElement("span"); tick.className = "ok-check"; tick.setAttribute("aria-hidden", "true");
        tick.innerHTML = '<svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="23"/><path d="M15 27l7 7 15-16"/></svg>';
        box.insertBefore(tick, box.firstChild); mo.takeRecords();
      });
      mo.observe(box, { childList: true, subtree: true, characterData: true });
    });
  }

  /* ---------- case study timeline: line draws down, dots appear ---------- */
  function caseTimeline() {
    $$("ol.timeline").forEach(function (ol) {
      if (RM || ol.getBoundingClientRect().top < innerHeight * 0.8) return;
      ol.classList.add("rv-tl");
      onView(ol, function (v, io) { if (v) { ol.classList.add("in"); io.disconnect(); } }, { threshold: 0.3 });
    });
  }

  /* ---------- order timeline planner: bars grow like a real schedule ---------- */
  function planBars() {
    var box = document.getElementById("t-out"); if (!box) return;
    function build() {
      var lis = $$("ol.tl li", box); if (!lis.length || lis[0].querySelector(".gbar")) return;
      var lo = 0, hi = 0, rows = lis.map(function (li) {
        var m = li.textContent.match(/(\d+)\s*[–-]\s*(\d+)\s*days/); var a = m ? +m[1] : 0, b = m ? +m[2] : 0;
        var r = { li: li, start: lo, end: hi + b }; lo += a; hi += b; return r;
      });
      rows.forEach(function (r, i) {
        var bar = document.createElement("span"); bar.className = "gbar"; bar.setAttribute("aria-hidden", "true");
        var fill = document.createElement("i");
        fill.style.left = (100 * r.start / hi) + "%"; fill.style.width = RM ? (100 * (r.end - r.start) / hi) + "%" : "0";
        bar.appendChild(fill); r.li.appendChild(bar);
        if (!RM) setTimeout(function () { fill.style.width = (100 * (r.end - r.start) / hi) + "%"; }, 60 + i * 90);
      });
    }
    var mo = new MutationObserver(function () { mo.disconnect(); build(); mo.observe(box, { childList: true }); });
    build(); mo.observe(box, { childList: true });
  }

  function init() {
    heroGlobe(); routeFigure(); catArt(); countUp(); steps(); catSlider(); toolNumbers(); header(); readBar(); waveLight(); formSuccess(); caseTimeline(); planBars(); reveal();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();

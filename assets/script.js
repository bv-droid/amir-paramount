/* ==========================================================================
   AMIR PARAMOUNT — площадка, которая строится при скролле

   Страница зафиксирована. На старте пятно пустое: только разбивочная сетка.
   Скролл собирает на нём объект — объект за объектом, — потом разбирает его
   и на том же месте строит следующий: завод -> логистический узел ->
   каркас -> квартал. Меняются объекты, подписи и фон.

   Камера почти не ездит: она лишь уводит объект в сторону, противоположную
   подписи, чтобы объект не тонул под подложкой текста.

   Плавность даётся не переходами CSS, а инерцией: камера каждый кадр
   подтягивается к цели долей расстояния. Поэтому движение мягко
   разгоняется и мягко встаёт, а рывки скролла сглаживаются.

   Скролл не перехватывается: ход даёт пустой высокий блок, поэтому
   работают клавиатура, трекпад, тач и полоса прокрутки.
   ========================================================================== */
(function () {
  'use strict';

  function toArray(nl) { return Array.prototype.slice.call(nl); }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function mix(a, b, t) {
    return { x: lerp(a.x, b.x, t), y: lerp(a.y, b.y, t), s: lerp(a.s, b.s, t),
             dx: lerp(a.dx || 0, b.dx || 0, t), dy: lerp(a.dy || 0, b.dy || 0, t) };
  }
  function isMobile() { return window.matchMedia('(max-width: 767px)').matches; }
  // мягкий разгон и мягкая остановка на каждой площадке
  function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  // сглаживание краёв: линейное проявление подписи читается как рубленое
  function smooth(t) { return t * t * (3 - 2 * t); }

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var body    = document.body;
  var ACT_NAMES = { '1': 'Замысел', '2': 'Инженерия', '3': 'Построенное' };

  var cam    = document.querySelector('.cam');
  var caps   = toArray(document.querySelectorAll('.cap'));
  var sites  = toArray(document.querySelectorAll('.site'));
  var scroll = document.querySelector('.scroll');
  var rail   = document.querySelector('.rail__fill');
  var hint   = document.querySelector('.hint');
  var label  = document.querySelector('.nav__act');
  var W      = window.AP_WAYPOINTS || [];

  if (!cam || !caps.length || !scroll || W.length < 4) return;

  /* --- Маршрут строится из разметки подписей ------------------------------
     У каждой подписи в data-cap-site написано, какая площадка под ней стоит;
     пусто — чистое размеченное пятно. Крупность НЕ подбирается на глаз:
     генератор считает её из фактического габарита и отдаёт в AP_WAYPOINTS.
     Соседние подписи с одной площадкой дают одну точку — камера не дёргается
     там, где объект не меняется. */
  var BY = {};
  for (var q = 0; q < W.length; q++) BY[W[q].n] = W[q];
  var PLOT = BY.plot || W[0];
  var STOPS = caps.map(function (c) {
    var w = BY[c.dataset.capSite || ''] || PLOT;
    // подпись справа -> объект уводим влево, и наоборот. Иначе объект тонет
    // под собственной подложкой текста.
    var side = c.classList.contains('cap--right') ? -1
             : c.classList.contains('cap--left')  ?  1 : 0;
    return { x: w.x, y: w.y, s: w.s, dx: side * 0.17 };
  });

  /* --- Какая площадка собрана прямо сейчас -------------------------------- */
  var siteNow = null;
  function setSite(name) {
    name = name || '';
    if (siteNow === name) return;
    siteNow = name;
    for (var i = 0; i < sites.length; i++) {
      sites[i].classList.toggle('is-on', sites[i].dataset.site === name);
    }
  }

  scroll.style.height = (caps.length * 100) + 'svh';

  /* --- Камера ------------------------------------------------------------- */
  var target = STOPS[0];
  var cur = null;
  var raf = 0;

  /* Крупность посчитана генератором под полный кадр 1600x900. Но SVG
     разворачивается по slice, и на узком экране видна лишь часть кадра:
     при 390px это 416 юнитов из 1600 — четверть. Без поправки площадка
     обрезается. Считаем, сколько кадра реально видно, и ужимаем камеру. */
  function frameK() {
    var cover = Math.max(window.innerWidth / 1600, window.innerHeight / 900);
    var visW = window.innerWidth / cover, visH = window.innerHeight / cover;
    return Math.min(visW / 1600, visH / 900);
  }

  function apply(c) {
    // точку (c.x, c.y) выводим в кадр 1600x900, сместив на доли dx/dy
    var s = c.s * frameK();
    var tx = 800 + (c.dx || 0) * 1600 - c.x * s;
    var ty = 450 + (c.dy || 0) * 900 - c.y * s;
    cam.setAttribute('transform',
      'translate(' + tx.toFixed(2) + ' ' + ty.toFixed(2) + ') scale(' + s.toFixed(4) + ')');
  }

  function tick() {
    var k = reduced ? 1 : 0.085;             // доля расстояния за кадр = инерция
    cur.x = lerp(cur.x, target.x, k);
    cur.y = lerp(cur.y, target.y, k);
    cur.s = lerp(cur.s, target.s, k);
    cur.dx = lerp(cur.dx || 0, target.dx || 0, k);
    cur.dy = lerp(cur.dy || 0, target.dy || 0, k);
    apply(cur);
    var done = Math.abs(target.x - cur.x) < 0.05 &&
               Math.abs(target.y - cur.y) < 0.05 &&
               Math.abs(target.s - cur.s) < 0.0004 &&
               Math.abs((target.dx || 0) - (cur.dx || 0)) < 0.0004 &&
               Math.abs((target.dy || 0) - (cur.dy || 0)) < 0.0004;
    raf = done ? 0 : window.requestAnimationFrame(tick);   // кадры не жжём впустую
  }

  function fly() {
    if (!cur) { cur = { x: target.x, y: target.y, s: target.s,
                        dx: target.dx || 0, dy: target.dy || 0 }; apply(cur); return; }
    if (!raf) raf = window.requestAnimationFrame(tick);
  }

  function setAct(n) {
    if (!n || body.dataset.act === n) return;
    body.dataset.act = n;
    if (label) label.textContent = '0' + n + ' · ' + (ACT_NAMES[n] || '');
  }

  /* --- Прогресс скролла -> кадр маршрута ---------------------------------- */
  function update() {
    var travel = scroll.offsetHeight - window.innerHeight;
    var p = travel > 0 ? clamp(window.pageYOffset / travel, 0, 1) : 0;
    var last = caps.length - 1;
    var seg = p * last;
    var i = clamp(Math.floor(seg), 0, last - 1);
    var t = ease(clamp(seg - i, 0, 1));

    target = mix(STOPS[i], STOPS[i + 1], t);
    /* На телефоне подпись занимает низ экрана, а увод вбок смысла не имеет:
       колонок нет. Поэтому уводим камеру ВВЕРХ и ужимаем — объект живёт над
       текстом, а не под ним. */
    if (isMobile()) { target.dx = 0; target.dy = -0.19; target.s *= 1.28; }
    fly();

    for (var k = 0; k < caps.length; k++) {
      var o = smooth(clamp(1 - Math.abs(seg - k) / 0.62, 0, 1));
      caps[k].style.setProperty('--o', o.toFixed(3));
      caps[k].classList.toggle('is-live', o > .5);
    }

    var idx = clamp(Math.round(seg), 0, last);   // не k: выше уже занят циклом
    setAct(caps[idx].dataset.capAct);
    setSite(caps[idx].dataset.capSite);
    // подпись студии — только на финальном экране
    body.classList.toggle('at-end', idx === last);
    if (rail) rail.parentNode.style.setProperty('--pp', p.toFixed(4));
    if (hint) hint.style.setProperty('--hint', p > 0.015 ? 0 : 1);
  }

  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () { ticking = false; update(); });
  }

  function init() {
    update();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', update);
    window.addEventListener('load', update);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

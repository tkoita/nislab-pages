/* NISLab cursor sparkle — 入口ごとにちがうカーソルとキラキラ
   （nisk.doshisha.ac.jp のアドベントカレンダーの「雪のカーソル」にならったもの）

   使い方：body の最後に <script src="assets/cursor.js" data-theme="logic"> を置く
     logic   … しくみで知る（story1）：4色（IoT・CLOUD・AI・CROWD）のノードが線でつながっていく．カーソルは光るノード
     story   … 物語で知る（story2）：雨の光のすじと金の波紋．クリックで「発見」のロックオン．カーソルはドローンの照準
     journey … 4年間で知る（story3）：星がまたたきながら舞い上がる．クリックで翼のように広がる．カーソルは彗星
     soft    … 入口のページ（index.html）の地の部分：小さな光が雪のように舞い落ちる（カーソルはふつうのまま）
   data-theme がなければファイル名（story1〜3）から決める．
   入口のページでは data-cursor="logic" などを付けた要素の上で，その入口の演出とカーソルに切り替わる（入る前のお試し）．

   ・マウス：動かすとキラキラ，クリックでぱっと広がる．スマホ・タブレット：タップした所でぱっと広がる
   ・「視差効果を減らす／動きを減らす」設定（prefers-reduced-motion）では，キラキラは出さず，カーソルの形だけ変える
   ・ページの中身にはさわらない（canvas を pointer-events:none で一番上に重ねるだけ）．粒がないときは描画も止まる
   ★ このファイルに閉じタグの文字列を書かないこと */
(function () {
  'use strict';
  if (window.__nlCursor) return;
  window.__nlCursor = 1;

  var me = document.currentScript;
  var num = (location.pathname.match(/story(\d)/) || [])[1];
  var BASE = (me && me.dataset.theme) || { 1: 'logic', 2: 'story', 3: 'journey' }[num] || 'soft';
  var reduceQ = matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------------- カーソルの形（32×32 の SVG．中心が指す点） ---------------- */
  var HALO = 'stroke="#06102a" stroke-opacity=".55"';
  var svg = function (body) {
    return 'data:image/svg+xml,' + encodeURIComponent(
      '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">' + body + '</svg>');
  };
  var node = function (big) {
    var R = big ? 6.6 : 5.6, s = big ? 2.9 : 2.2, o = big ? 4.6 : 5.6, e = 32 - o;
    var sat = [[o, o, '#31CB97'], [e, o, '#3981E7'], [e, e, '#EBC145'], [o, e, '#EF7F3B']];
    var m = R * .7, i0 = 16 - m, i1 = 16 + m;
    var b = '<g fill="none" stroke-linecap="round" ' + HALO + ' stroke-width="4"><path d="M' + o + ' ' + o + 'L' + i0 + ' ' + i0 + 'M' + e + ' ' + e + 'L' + i1 + ' ' + i1 +
            'M' + e + ' ' + o + 'L' + i1 + ' ' + i0 + 'M' + o + ' ' + e + 'L' + i0 + ' ' + i1 + '"/><circle cx="16" cy="16" r="' + R + '"/></g>';
    sat.forEach(function (q) { var sx = q[0] < 16 ? i0 : i1, sy = q[1] < 16 ? i0 : i1; b += '<path d="M' + sx + ' ' + sy + 'L' + q[0] + ' ' + q[1] + '" stroke="' + q[2] + '" stroke-width="1.7" stroke-linecap="round"/>'; });
    sat.forEach(function (q) { b += '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + s + '" fill="' + q[2] + '" ' + HALO + ' stroke-width="1"/>'; });
    b += '<circle cx="16" cy="16" r="' + R + '" fill="' + (big ? '#8FD3EA' : '#06102a') + '" fill-opacity="' + (big ? '.45' : '.4') + '" stroke="#8FD3EA" stroke-width="1.9"/>';
    b += '<circle cx="16" cy="16" r="' + (big ? 2.8 : 2.2) + '" fill="#fff"/>';
    return svg(b);
  };
  var scope = function (lock) {
    var a = lock ? 8 : 4.5, c = 32 - a, l = lock ? 5 : 6.5, col = lock ? '#EBC145' : '#5CC8FF';
    var d = 'M' + a + ' ' + (a + l) + 'V' + a + 'H' + (a + l) + 'M' + (c - l) + ' ' + a + 'H' + c + 'V' + (a + l) +
            'M' + c + ' ' + (c - l) + 'V' + c + 'H' + (c - l) + 'M' + (a + l) + ' ' + c + 'H' + a + 'V' + (c - l);
    return svg('<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="' + d + '" ' + HALO + ' stroke-width="4.4"/>' +
      '<path d="' + d + '" stroke="' + col + '" stroke-width="2.1"/></g>' +
      '<circle cx="16" cy="16" r="' + (lock ? 6 : 5) + '" fill="#EBC145" fill-opacity=".3"/>' +
      '<circle cx="16" cy="16" r="' + (lock ? 2.8 : 2.3) + '" fill="' + (lock ? '#fff' : '#EBC145') + '" ' + HALO + ' stroke-width="1"/>');
  };
  var comet = function (big) {
    var r = big ? 11 : 9, q = r * .16, s = function (x, y, r, q) {
      return 'M' + x + ' ' + (y - r) + 'Q' + (x + q) + ' ' + (y - q) + ' ' + (x + r) + ' ' + y + 'Q' + (x + q) + ' ' + (y + q) + ' ' + x + ' ' + (y + r) +
             'Q' + (x - q) + ' ' + (y + q) + ' ' + (x - r) + ' ' + y + 'Q' + (x - q) + ' ' + (y - q) + ' ' + x + ' ' + (y - r) + 'Z';
    };
    return svg('<defs><linearGradient id="t" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#EF7F3B" stop-opacity="0"/><stop offset="1" stop-color="#FFC45E"/></linearGradient>' +
      '<radialGradient id="g"><stop offset="0" stop-color="#FFF6D8"/><stop offset=".55" stop-color="#FFD36B"/><stop offset="1" stop-color="#EF7F3B"/></radialGradient></defs>' +
      '<path d="M3 29L12.5 19.5" stroke="url(#t)" stroke-width="3.2" stroke-linecap="round"/>' +
      '<path d="' + s(16, 16, r, q) + '" fill="url(#g)" ' + HALO + ' stroke-width="1.4"/>' +
      (big ? '<path d="' + s(26, 6, 3.6, .7) + '" fill="#FFF3C9" ' + HALO + ' stroke-width=".8"/>' : '') +
      '<circle cx="16" cy="16" r="' + (big ? 2.3 : 1.9) + '" fill="#fff"/>');
  };
  var CUR = {
    logic: [node(false), node(true)],
    story: [scope(false), scope(true)],
    journey: [comet(false), comet(true)]
  };
  var curN = function (t) { return 'url("' + CUR[t][0] + '") 16 16, auto'; };
  var curP = function (t) { return 'url("' + CUR[t][1] + '") 16 16, pointer'; };
  var CLICKABLE = 'a,button,summary,select,label[for],[role="button"],[onclick],input[type="submit"],input[type="button"],input[type="checkbox"],input[type="radio"]';
  var TEXTY = 'input:not([type="submit"]):not([type="button"]):not([type="checkbox"]):not([type="radio"]):not([type="range"]),textarea,[contenteditable="true"]';

  var css = '.nl-cur{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:2147483600}';
  if (CUR[BASE]) css += 'html,body{cursor:' + curN(BASE) + '}' + CLICKABLE + '{cursor:' + curP(BASE) + '}';
  ['logic', 'story', 'journey'].forEach(function (t) {
    css += '[data-cursor="' + t + '"],[data-cursor="' + t + '"] *{cursor:' + curP(t) + '}';
  });
  css += TEXTY + '{cursor:text}';
  var st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);

  var themeOf = function (el) {
    var h = el && el.closest ? el.closest('[data-cursor]') : null;
    return h ? h.getAttribute('data-cursor') : BASE;
  };
  /* ページの CSS で cursor:pointer になっている所（大きな見出し画面など）も，その入口の指先カーソルにそろえる */
  document.addEventListener('pointerover', function (e) {
    var el = e.target;
    if (e.pointerType === 'touch' || !el || el.nodeType !== 1 || el.__nlc) return;
    el.__nlc = 1;
    var t = themeOf(el);
    if (CUR[t] && getComputedStyle(el).cursor === 'pointer') el.style.cursor = curP(t);
  }, { passive: true });

  /* ---------------- キラキラ ---------------- */
  var cv, ctx, W = 0, H = 0, parts = [], raf = 0, last = 0, MAX = 280;
  var rnd = function (a, b) { return a + Math.random() * (b - a); };
  var pick = function (a) { return a[Math.random() * a.length | 0]; };
  var LC = ['#31CB97', '#3981E7', '#EBC145', '#EF7F3B', '#8FD3EA'];
  var SC = ['#9fc4ff', '#5CC8FF', '#dbeaff'];
  var JC = ['#FFE7A8', '#EBC145', '#FF9A4A', '#EF7F3B', '#F5EFC4'];
  var FC = ['#ffffff', '#8FD3EA', '#F5EFC4', '#bfe9f7'];

  var sprites = {};
  var glow = function (c) {
    if (sprites[c]) return sprites[c];
    var s = document.createElement('canvas'); s.width = s.height = 64;
    var g = s.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    gr.addColorStop(0, c); gr.addColorStop(.35, c + '88'); gr.addColorStop(1, c + '00');
    g.fillStyle = gr; g.fillRect(0, 0, 64, 64);
    return (sprites[c] = s);
  };
  var add = function (p) {
    p.age = p.age || 0;
    parts.push(p);
    if (parts.length > MAX) parts.splice(0, parts.length - MAX);
  };
  var size = function () {
    if (!cv) return;
    var d = Math.min(window.devicePixelRatio || 1, 2);
    W = innerWidth; H = innerHeight;
    cv.width = Math.round(W * d); cv.height = Math.round(H * d);
    ctx.setTransform(d, 0, 0, d, 0, 0);
  };
  var ensure = function () {
    if (cv) return true;
    if (!document.body) return false;
    cv = document.createElement('canvas');
    cv.className = 'nl-cur';
    cv.setAttribute('aria-hidden', 'true');
    document.body.appendChild(cv);
    ctx = cv.getContext('2d');
    size();
    addEventListener('resize', size, { passive: true });
    return true;
  };

  var star4 = function (x, y, r, rot, fill) {
    var q = r * .16;
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
    ctx.beginPath();
    ctx.moveTo(0, -r); ctx.quadraticCurveTo(q, -q, r, 0); ctx.quadraticCurveTo(q, q, 0, r);
    ctx.quadraticCurveTo(-q, q, -r, 0); ctx.quadraticCurveTo(-q, -q, 0, -r);
    ctx.fillStyle = fill; ctx.fill();
    ctx.restore();
  };
  var easeOut = function (k) { return 1 - Math.pow(1 - k, 3); };

  var T = {
    /* しくみ：つなぐ */
    logic: {
      step: 11,
      spawn: function (x, y) {
        add({ k: 'node', x: x + rnd(-8, 8), y: y + rnd(-8, 8), vx: rnd(-.35, .35), vy: rnd(-.35, .35), r: rnd(2.2, 4), c: pick(LC), life: rnd(1200, 1900) });
      },
      burst: function (x, y, s) {
        var n = Math.round(12 * s);
        for (var i = 0; i < n; i++) {
          var a = i / n * 6.283 + rnd(-.2, .2), v = rnd(1.8, 3.8) * s;
          add({ k: 'node', x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, drag: .94, r: rnd(2.6, 4.4), c: LC[i % 4], life: rnd(1300, 2000) });
        }
        add({ k: 'ring', x: x, y: y, r0: 4, r1: 30 * s, c: '#8FD3EA', w: 1.6, life: 700 });
      }
    },
    /* 物語：さがす */
    story: {
      step: 9,
      spawn: function (x, y) {
        var vy = rnd(2, 3.2);
        add({ k: 'drop', x: x + rnd(-14, 14), y: y + rnd(-8, 4), vy: vy, len: rnd(12, 22), c: pick(SC), life: rnd(700, 1100) });
        if ((this.d = (this.d || 0) + 9) >= 120) { this.d = 0; add({ k: 'ring', x: x, y: y, r0: 3, r1: rnd(22, 32), c: '#EBC145', w: 2.1, life: 1000 }); }
      },
      burst: function (x, y, s) {
        for (var i = 0; i < 3; i++) add({ k: 'ring', x: x, y: y, r0: 4, r1: 40 * s, c: '#EBC145', w: 2, life: 1100, age: -i * 190 });
        if (s >= 1) add({ k: 'lock', x: x, y: y, life: 1150 });
        var n = Math.round(12 * s);
        for (var j = 0; j < n; j++) add({ k: 'splash', x: x, y: y, vx: rnd(-2.2, 2.2) * s, vy: rnd(-3.4, -1.2) * s, r: rnd(1.3, 2.5), c: pick(SC), life: rnd(650, 950) });
      }
    },
    /* 4年間：羽ばたく */
    journey: {
      step: 9,
      spawn: function (x, y) {
        add({ k: 'star', x: x + rnd(-7, 7), y: y + rnd(-7, 7), vx: rnd(-.5, .5), vy: rnd(-1.4, -.35), r: rnd(4, 9) * (Math.random() < .12 ? 1.7 : 1), c: pick(JC), rot: rnd(0, .8), vr: rnd(-.05, .05), ph: rnd(0, 6.28), life: rnd(800, 1400) });
        if (Math.random() < .6) add({ k: 'dot', x: x + rnd(-9, 9), y: y + rnd(-9, 9), vx: rnd(-.3, .3), vy: rnd(-.9, -.2), r: rnd(.9, 2), c: pick(JC), life: rnd(900, 1500) });
      },
      burst: function (x, y, s) {
        var n = Math.round(10 * s);
        [-1, 1].forEach(function (side) {
          for (var i = 0; i < n; i++) {
            var t = (i + .5) / n, a = side < 0 ? Math.PI + t * 1.25 : -t * 1.25;
            var v = (1.6 + 3.2 * (1 - Math.abs(t - .45))) * s * rnd(.85, 1.15);
            add({ k: 'star', x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, drag: .95, r: rnd(4.5, 9.5), c: pick(JC), rot: rnd(0, .8), vr: rnd(-.06, .06), ph: rnd(0, 6.28), life: rnd(1000, 1500) });
          }
        });
        add({ k: 'star', x: x, y: y, vx: 0, vy: -.6, r: 16 * s, c: '#FFE7A8', rot: 0, vr: .02, ph: 0, life: 900 });
      }
    },
    /* 入口のページの地：雪のように */
    soft: {
      step: 16,
      spawn: function (x, y) {
        add({ k: 'flake', x: x + rnd(-5, 5), y: y + rnd(-3, 3), vx: rnd(-.3, .3), vy: rnd(.35, 1), r: rnd(2.2, 4), c: pick(FC), rot: rnd(0, .8), ph: rnd(0, 6.28), life: rnd(1300, 2100) });
      },
      burst: function (x, y, s) {
        var n = Math.round(10 * s);
        for (var i = 0; i < n; i++) {
          var a = i / n * 6.283, v = rnd(1, 2.4) * s;
          add({ k: 'flake', x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, drag: .93, r: rnd(2, 3.8), c: pick(FC), rot: rnd(0, .8), ph: rnd(0, 6.28), life: rnd(1200, 1800) });
        }
      }
    }
  };

  var mx = -1e4, my = -1e4, mt = 0, curT = BASE;

  var frame = function (now) {
    raf = 0;
    var f = Math.min(3, Math.max(.2, (now - (last || now)) / 16.67)), dt = f * 16.67;
    last = now;
    ctx.clearRect(0, 0, W, H);
    var nodes = [];
    for (var i = parts.length - 1; i >= 0; i--) {
      var p = parts[i];
      p.age += dt;
      if (p.age >= p.life) { parts.splice(i, 1); continue; }
      if (p.age < 0) continue;
      if (p.drag) { var dr = Math.pow(p.drag, f); p.vx *= dr; p.vy *= dr; }
      if (p.k === 'drop') { p.vy += .05 * f; p.vx = -.43 * p.vy; }
      else if (p.k === 'splash') p.vy += .13 * f;
      else if (p.k === 'star' && !p.drag) { p.vx *= Math.pow(.985, f); p.vy -= .004 * f; }
      else if (p.k === 'flake') p.vx += Math.sin(p.age / 300 + p.ph) * .018 * f;
      if (p.vx !== undefined) { p.x += p.vx * f; p.y += p.vy * f; }
      if (p.vr) p.rot += p.vr * f;
      if (p.k === 'node') nodes.push(p);
    }

    /* しくみ：近いノードどうし，カーソルとノードを線でつなぐ */
    var fade = function (p) { var k = p.age / p.life; return Math.min(1, k * 7) * Math.pow(1 - k, 1.2); };
    if (nodes.length) {
      ctx.lineWidth = 1.1;
      var cursorOn = now - mt < 500 && curT === 'logic';
      for (var a = 0; a < nodes.length; a++) {
        var A = nodes[a], fa = fade(A);
        for (var b = a + 1; b < nodes.length; b++) {
          var B = nodes[b], dx = A.x - B.x, dy = A.y - B.y, d2 = dx * dx + dy * dy;
          if (d2 > 5776) continue;
          ctx.globalAlpha = (1 - Math.sqrt(d2) / 76) * Math.min(fa, fade(B)) * .75;
          ctx.strokeStyle = A.c;
          ctx.beginPath(); ctx.moveTo(A.x, A.y); ctx.lineTo(B.x, B.y); ctx.stroke();
        }
        if (cursorOn) {
          var ex = A.x - mx, ey = A.y - my, e2 = ex * ex + ey * ey;
          if (e2 < 8100) {
            ctx.globalAlpha = (1 - Math.sqrt(e2) / 90) * fa * .6;
            ctx.strokeStyle = '#8FD3EA';
            ctx.beginPath(); ctx.moveTo(mx, my); ctx.lineTo(A.x, A.y); ctx.stroke();
          }
        }
      }
    }

    for (var j = 0; j < parts.length; j++) {
      var q = parts[j];
      if (q.age < 0) continue;
      var k = q.age / q.life, al;
      switch (q.k) {
        case 'node':
          al = fade(q);
          ctx.globalAlpha = al * .55; ctx.drawImage(glow(q.c), q.x - q.r * 4, q.y - q.r * 4, q.r * 8, q.r * 8);
          ctx.globalAlpha = al; ctx.fillStyle = q.c; ctx.beginPath(); ctx.arc(q.x, q.y, q.r, 0, 6.283); ctx.fill();
          ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(q.x, q.y, q.r * .42, 0, 6.283); ctx.fill();
          break;
        case 'ring':
          var rr = q.r0 + (q.r1 - q.r0) * easeOut(k);
          ctx.globalAlpha = Math.pow(1 - k, 1.3) * .9; ctx.strokeStyle = q.c; ctx.lineWidth = q.w * (1 - k) + .5;
          ctx.beginPath(); ctx.arc(q.x, q.y, rr, 0, 6.283); ctx.stroke();
          break;
        case 'drop':
          al = Math.min(1, k * 6) * (1 - k);
          var v = Math.hypot(q.vx, q.vy) || 1, tx = q.x - q.vx / v * q.len, ty = q.y - q.vy / v * q.len;
          var lg = ctx.createLinearGradient(tx, ty, q.x, q.y);
          lg.addColorStop(0, q.c + '00'); lg.addColorStop(1, q.c);
          ctx.globalAlpha = al; ctx.strokeStyle = lg; ctx.lineWidth = 1.9;
          ctx.beginPath(); ctx.moveTo(tx, ty); ctx.lineTo(q.x, q.y); ctx.stroke();
          ctx.globalAlpha = al * .9; ctx.drawImage(glow(q.c), q.x - 5.5, q.y - 5.5, 11, 11);
          break;
        case 'splash':
          al = 1 - k;
          ctx.globalAlpha = al * .6; ctx.drawImage(glow(q.c), q.x - q.r * 3, q.y - q.r * 3, q.r * 6, q.r * 6);
          ctx.globalAlpha = al; ctx.fillStyle = q.c; ctx.beginPath(); ctx.arc(q.x, q.y, q.r, 0, 6.283); ctx.fill();
          break;
        case 'lock':
          var lk = Math.min(1, k / .45), s = 30 - 16 * easeOut(lk), l = 7, locked = k > .45;
          ctx.globalAlpha = k < .78 ? 1 : (1 - k) / .22;
          ctx.strokeStyle = locked ? '#EBC145' : '#5CC8FF'; ctx.lineWidth = 2.2; ctx.lineCap = 'round';
          ctx.beginPath();
          [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(function (c) {
            var cx = q.x + c[0] * s, cy = q.y + c[1] * s;
            ctx.moveTo(cx - c[0] * l, cy); ctx.lineTo(cx, cy); ctx.lineTo(cx, cy - c[1] * l);
          });
          ctx.stroke();
          if (locked) {
            ctx.font = '800 12px "M PLUS 1","Hiragino Sans","Noto Sans JP",sans-serif';
            ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
            ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(6,16,42,.75)'; ctx.strokeText('発見', q.x, q.y - s - 5);
            ctx.fillStyle = '#EBC145'; ctx.fillText('発見', q.x, q.y - s - 5);
          }
          break;
        case 'star':
          var tw = Math.pow(Math.sin(k * Math.PI), .8) * (.72 + .28 * Math.sin(q.age / 85 + q.ph)), r = q.r * tw;
          if (r < .3) break;
          ctx.globalAlpha = Math.min(1, tw * 1.3) * .5; ctx.drawImage(glow(q.c), q.x - r * 2.2, q.y - r * 2.2, r * 4.4, r * 4.4);
          ctx.globalAlpha = Math.min(1, tw * 1.3);
          star4(q.x, q.y, r, q.rot, q.c);
          star4(q.x, q.y, r * .5, q.rot, '#fff');
          break;
        case 'dot':
          ctx.globalAlpha = Math.sin(k * Math.PI) * .9; ctx.fillStyle = q.c;
          ctx.beginPath(); ctx.arc(q.x, q.y, q.r, 0, 6.283); ctx.fill();
          break;
        case 'flake':
          var fk = Math.min(1, k * 6) * (1 - k), fr = q.r * (.55 + .45 * (1 - k));
          ctx.globalAlpha = fk * .45; ctx.drawImage(glow(q.c), q.x - fr * 2.4, q.y - fr * 2.4, fr * 4.8, fr * 4.8);
          ctx.globalAlpha = fk; star4(q.x, q.y, fr, q.rot, q.c);
          break;
      }
    }
    ctx.globalAlpha = 1;
    if (parts.length) raf = requestAnimationFrame(frame);
    else { last = 0; ctx.clearRect(0, 0, W, H); }
  };
  var kick = function () { if (!raf && parts.length) raf = requestAnimationFrame(frame); };

  var acc = 0, px = null, py = null;
  var onMove = function (e) {
    if (e.pointerType === 'touch' || reduceQ.matches || !ensure()) return;
    var x = e.clientX, y = e.clientY, t = themeOf(e.target);
    mx = x; my = y; mt = performance.now();
    if (t !== curT) {
      if (px !== null && t !== BASE && T[t]) T[t].burst(x, y, .5);
      curT = t; acc = 0;
    }
    var th = T[t];
    if (!th) return;
    if (px === null) { px = x; py = y; }
    var dx = x - px, dy = y - py, d = Math.hypot(dx, dy);
    if (d > 260) { px = x; py = y; th.spawn(x, y); kick(); return; }
    acc += d;
    var n = 0;
    while (acc >= th.step && n < 8) {
      acc -= th.step; n++;
      var u = d ? 1 - acc / d : 1;
      th.spawn(px + dx * u, py + dy * u);
    }
    px = x; py = y;
    kick();
  };
  var onDown = function (e) {
    if (reduceQ.matches || !ensure()) return;
    var th = T[themeOf(e.target)];
    if (!th) return;
    th.burst(e.clientX, e.clientY, e.pointerType === 'touch' ? .75 : 1);
    kick();
  };
  addEventListener('pointermove', onMove, { passive: true });
  addEventListener('pointerdown', onDown, { passive: true });
  addEventListener('pointerout', function (e) { if (!e.relatedTarget) px = null; }, { passive: true });
  addEventListener('blur', function () { px = null; });
})();

/* 研究室紹介ページの閲覧ログ（情報システム応用．2026-12-15，小板）
   記録シート「研究室紹介ページの閲覧ログ」の Apps Script（Code.gs）へ，20秒ごとにまとめて送る．
   ・滞在：画面に出ていて，90秒以内に操作（スクロール・タップ・キー）か動画の再生があった時間だけを数える
   ・区切りごとの滞在：画面の真ん中（上から45%の線）にある区切りに，1秒ずつ足す
   ・どこまで読んだか（いちばん下まで行った割合の最大），クリック（行き先と文字），写真スライドを手で送ったか
   ・紹介動画：再生・一時停止・最後まで・見た秒数・どこまで見たか
   ・最初の画面のデザイン（Type No.），端末（スマホ・タブレット・PC），画面の幅
   ・学籍番号（入口で入れたもの．参考），セッション（タブごと），ブラウザごとの番号（ページをまたいでつなぐ）
   IP アドレスは記録しない．
   ★ このファイルに閉じタグの文字列を書かないこと */
(function(){
  var URL = window.NLTRACK_URL || 'https://script.google.com/macros/s/AKfycby2CTo44f09yqucrQEU0YCzsu1WWBLCopecAYGpxI8fAtaUkBvERk-rjSLEf35vsia3/exec';
  if (!URL || URL.indexOf('@@') === 0) URL = '';
  var T0 = Date.now(), IDLE = 90000, EVERY = 20000;
  // ページ名．v2/ などのフォルダにあるページは「v2/index」のようにフォルダ名を付けて，元のページと分ける（2026-12-17）
  var SEGS = location.pathname.split('/'), FILE = (SEGS.pop() || 'index.html').replace(/\.html$/, '') || 'index', DIR = SEGS.pop() || '';
  var PAGE = (DIR && DIR !== 'nislab-pages' ? DIR + '/' : '') + FILE;
  function ls(k, v){ try { if (v === undefined) return localStorage.getItem(k) || ''; localStorage.setItem(k, v); } catch(e) { return ''; } }
  function ss(k, v){ try { if (v === undefined) return sessionStorage.getItem(k) || ''; sessionStorage.setItem(k, v); } catch(e) { return ''; } }
  function rid(){ return Date.now().toString(36) + Math.random().toString(36).slice(2, 7); }
  var VID = ls('nltrack-vid') || (function(){ var v = rid(); ls('nltrack-vid', v); return v; })();
  var SES = ss('nltrack-ses') || (function(){ var v = rid(); ss('nltrack-ses', v); return v; })();
  function sid(){ return ls('viewlog-sid-ouyou'); }
  var coarse = matchMedia('(pointer: coarse)').matches, short = Math.min(screen.width, screen.height);
  var DEV = coarse ? (short < 600 ? 'スマホ' : 'タブレット') : 'PC';
  function design(){ var t = document.getElementById('nl-top'); return t && t.dataset.design ? 'Type No.' + ('0' + t.dataset.design).slice(-2) : ''; }
  function txt(e, n){ return String((e && (e.getAttribute && (e.getAttribute('aria-label') || e.getAttribute('title')))) || (e && e.textContent) || '').replace(/\s+/g, ' ').trim().slice(0, n || 40); }

  // ---------------- 区切り ----------------
  var parts = [];
  function add(el, key){ if (el && key && !parts.some(function(p){ return p.el === el; })) parts.push({el: el, key: key}); }
  function head(el){ var h = el.querySelector('h1,h2,h3'); return h ? txt(h, 16) : ''; }
  function findParts(){
    parts = [];
    // data-part の付いた区切り（v2 のページ）．入口のカードも1つずつ数える
    var marked = document.querySelectorAll('[data-part]');
    if (marked.length){
      marked.forEach(function(el){ add(el, el.getAttribute('data-part')); });
      document.querySelectorAll('a.portal').forEach(function(a){ add(a, '入口:' + (a.dataset.kind || a.getAttribute('href'))); });
      return;
    }
    if (PAGE === 'index'){
      add(document.querySelector('header.hero'), 'トップ');
      add(document.querySelector('main'), '3つの入口');
      document.querySelectorAll('a.portal').forEach(function(a){ add(a, '入口:' + (a.dataset.kind || a.getAttribute('href'))); });
      add(document.querySelector('footer'), 'フッター');
      return;
    }
    var top = document.getElementById('nl-top');
    if (top){
      add(top, '研究室紹介');
      var v = top.querySelector('video[controls]') || top.querySelector('video[src*="long"]');
      var mv = v && (v.closest('section') || v.parentElement);
      if (mv) add(mv, '紹介動画');
    }
    document.querySelectorAll('.nl-story section[id]').forEach(function(s){ add(s, s.id + (head(s) ? ':' + head(s) : '')); });
    add(document.querySelector('.nl-story .ox'), 'ブログとリンク');
    add(document.querySelector('.nl-story .oxQ'), 'ブログ写真');
    add(document.querySelector('.nl-story .oxL3'), 'リンク');
    add(document.querySelector('.nl-story .oxO'), 'オープンラボ');
    add(document.querySelector('.nl-story .oxMem'), '先輩たち');
  }
  function partAt(y){   // y の線を含む区切りのうち，いちばん小さいもの
    var best = null, bh = 1e9;
    parts.forEach(function(p){
      var r = p.el.getBoundingClientRect();
      if (r.height > 0 && r.top <= y && r.bottom >= y && r.height < bh){ best = p; bh = r.height; }
    });
    return best ? best.key : '';
  }
  function partOf(el){
    var best = null, bh = 1e9;
    parts.forEach(function(p){ if (p.el.contains(el)){ var h = p.el.getBoundingClientRect().height; if (h < bh){ best = p; bh = h; } } });
    return best ? best.key : '';
  }

  // ---------------- ためる ----------------
  var q = [], stay = 0, secs = {}, maxScroll = 0, sentScroll = 0, lastAct = Date.now(), vw = 0, vmax = 0;
  function ev(type, key, val, extra){ q.push([Date.now() - T0, type, String(key || '').slice(0, 80), String(val === undefined ? '' : val).slice(0, 200), String(extra || '').slice(0, 120)]); }
  ['scroll', 'pointerdown', 'keydown', 'touchstart', 'wheel', 'mousemove'].forEach(function(n){
    window.addEventListener(n, function(){ lastAct = Date.now(); }, {passive: true, capture: true});
  });
  var playing = false;
  setInterval(function(){
    if (document.visibilityState !== 'visible') return;
    if (!playing && Date.now() - lastAct > IDLE) return;
    if (document.documentElement.classList.contains('vg-locked')) return;
    stay += 1;
    var k = partAt(innerHeight * 0.45);
    if (k) secs[k] = (secs[k] || 0) + 1;
    var de = document.documentElement, h = Math.max(de.scrollHeight - innerHeight, 1);
    maxScroll = Math.max(maxScroll, Math.round(Math.min(1, (scrollY || de.scrollTop) / h) * 100));
  }, 1000);

  // クリック
  document.addEventListener('click', function(e){
    var el = e.target && e.target.closest && e.target.closest('a, button, summary, [role="button"], video');
    if (!el || el.closest('.vg-gate')) return;
    var to = el.tagName === 'A' ? (el.getAttribute('href') || '') : el.tagName.toLowerCase();
    var label = txt(el.querySelector('.tt') || el.querySelector('b, strong') || el, 40);
    if (el.classList.contains('vg-badge') || (el.parentElement && el.parentElement.classList.contains('vg-badge'))) label = '学籍番号を変える';
    ev('クリック', partOf(el), to, label);
    if (el.tagName === 'A' && !/^#/.test(to) && el.target !== '_blank') flush(true);   // ほかのページへ移る前に送る
  }, true);
  // 写真スライドを手で送った
  var dragX = null;
  document.addEventListener('pointerdown', function(e){ var m = e.target.closest && e.target.closest('.oxQ'); dragX = m ? e.clientX : null; }, true);
  document.addEventListener('pointerup', function(e){ if (dragX !== null && Math.abs(e.clientX - dragX) > 24) ev('写真スライドを送った', 'ブログ写真', Math.round(e.clientX - dragX) + 'px'); dragX = null; }, true);
  // 入口
  // 入口：場所＝入力欄／ポップアップ（index で入口を押したとき）／ページ（story を開いたとき）／催促（とじてから出た2回目以降）／札／変える．
  //       値＝出た・入れた・覚えていた番号で開いた・名簿にない番号・とじた・あとで・入れずに進んだ
  window.addEventListener('nl-gate', function(e){ var d = e.detail || {}; ev('入口', d.where || '', {shown: '出た', open: '入れた', auto: '覚えていた番号で開いた', ng: '名簿にない番号', closed: 'とじた', later: 'あとで', skip: '入れずに進んだ'}[d.st] || d.st, (d.st === 'open' || d.st === 'auto') ? (d.sid || '').slice(-4) : ''); });

  // 紹介動画
  function hookVideo(v){
    if (!v || v.__nlt) return; v.__nlt = 1;
    var last = null;
    v.addEventListener('play', function(){ playing = true; last = v.currentTime; ev('動画', '紹介動画', '再生', Math.round(v.currentTime) + '秒から'); });
    v.addEventListener('pause', function(){ playing = false; ev('動画', '紹介動画', '一時停止', Math.round(v.currentTime) + '秒'); });
    v.addEventListener('ended', function(){ playing = false; ev('動画', '紹介動画', '最後まで', Math.round(v.duration || 0) + '秒'); });
    v.addEventListener('timeupdate', function(){
      var t = v.currentTime;
      if (last !== null && !v.paused){ var d = t - last; if (d > 0 && d < 2) vw += d; }
      last = t; vmax = Math.max(vmax, t);
    });
    v.addEventListener('seeked', function(){ last = v.currentTime; });
  }

  // ---------------- 送る ----------------
  function flush(keep){
    if (stay > 0){ ev('滞在', '', stay, ''); stay = 0; }
    Object.keys(secs).forEach(function(k){ ev('区切り', k, secs[k], ''); });
    secs = {};
    if (maxScroll > sentScroll){ ev('読んだ深さ', '', maxScroll + '%', ''); sentScroll = maxScroll; }
    if (vw >= 1){ ev('動画を見た', '紹介動画', Math.round(vw), 'どこまで ' + Math.round(vmax) + '秒'); vw = 0; }
    if (!q.length || !URL) { if (!URL) q = q.slice(-300); return; }
    var body = JSON.stringify({ses: SES, vid: VID, sid: sid(), page: PAGE, dev: DEV, w: innerWidth, h: innerHeight, design: design(), ua: navigator.userAgent.slice(0, 120), ev: q.splice(0, 150)});
    try {
      fetch(URL, {method: 'POST', mode: 'no-cors', keepalive: !!keep, headers: {'Content-Type': 'text/plain;charset=utf-8'}, body: body}).catch(function(){});
    } catch(e) {
      try { navigator.sendBeacon(URL, new Blob([body], {type: 'text/plain'})); } catch(x) {}
    }
    if (q.length && !keep) setTimeout(function(){ flush(false); }, 300);
  }
  setInterval(function(){ flush(false); }, EVERY);
  document.addEventListener('visibilitychange', function(){ if (document.visibilityState === 'hidden'){ ev('隠した', '', '', ''); flush(true); } else ev('戻った', '', '', ''); });
  window.addEventListener('pagehide', function(){ ev('閉じた', '', Math.round((Date.now() - T0) / 1000) + '秒後', ''); flush(true); });

  function start(){
    findParts();
    ev('開いた', '', document.referrer ? document.referrer.replace(/^https?:\/\/[^/]+/, '').slice(0, 80) : '', (screen.width + 'x' + screen.height));
    document.querySelectorAll('video[controls], video[src*="long"]').forEach(hookVideo);
    setTimeout(function(){ findParts(); document.querySelectorAll('video[controls], video[src*="long"]').forEach(hookVideo); }, 2500);   // 最初の画面は後から入る
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.NLTRACK = {ev: ev, flush: flush};
})();

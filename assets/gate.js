/* 学籍番号の入口（情報システム応用．tkoita/Net 共通/live/viewgate.js と同じ見た目・動き）
   ・学籍番号を入れるまで，ページの中身は見えない（入口の画面が上にかぶさる）．入れた番号はこのブラウザが覚える
   ・受講生名簿（情報システム応用_出席簿.xlsx）にある番号だけ開く．公開ページなので，名簿は番号そのものではなく
     「SALT＋学籍番号」の SHA-256 の先頭20桁だけを持つ．T001〜T003 はためし用にいつでも開く
   ・閲覧情報の記録は assets/track.js（専用の記録シート「研究室紹介ページの閲覧ログ」へ送る）
   ★ このファイルに閉じタグの文字列を書かないこと */
(function(){
  var COURSE = 'ouyou', KEY = 'viewlog-sid-' + COURSE, SALT = 'nislab-pages|ouyou|';
  var TEST = ['T001', 'T002', 'T003'];
  var H = ["047dd2d6362931eb7c73", "0aea5354f136fa453f3e", "0ee20d8664d721b5c951", "11ba91fccc21f7287f21", "11c734a29a3c0740cd0b", "15c326ce1bea426198cf", "1c1854c12052732f9e00", "1c3dd8664be78043483c", "1caaefc95ba370d31391", "236f0f18f5802af69c73", "23950e15c0b8874a3d8b", "2fa9d544f693cabf842b", "306a2491337e5068eade", "32c6eab77b1978b6d73a", "33ba9de0f59a5024ae7b", "39cc1a725769b4cf023e", "3aa568f412a921b7e652", "4240073fbb2c5a19ea2e", "455dfcb327021e471c37", "48cdc2cb00c28927df6d", "491d3a1c9b274d090643", "492d2c89c75c972bf61a", "4b83bd48f8a7379a7be4", "51b5dd6b0f83bb3114c2", "57292ddd4622997028a6", "5afa9c0333a48d18d4ab", "5f2a18a29ce011957c72", "6023979030538911f1cc", "62b76ebab47faf695d93", "64130bdb71240dabc1ab", "64924dcb6c002bfbedda", "684be67067b466b08c12", "70611fb8b94ed11d3df9", "770c273d2deb45631ebe", "77c79922d2da693e613d", "80713da799d76b032951", "836c2a5adb2b7d1b9c41", "856746716195b717de9d", "8a9308d21937a714ff4c", "8f86a84686729b3313f6", "9517383bcab3b1a9c1ec", "980830f5c0e0dab52927", "9a2d7e6d278f19923fdf", "9f4d3dcd2a21d74e0f2b", "9f9d66e981881cbd4c4d", "a195965bd3cf6305a374", "a29119060cd3d67b9a61", "a399c89c50137f1c7b48", "a666120eef64c0022f54", "aad57e300ea99afdf964", "aad9c7f468cd10bb2fcb", "b09b810933ecd07419d6", "b5ae2ca1a7a81975b0a6", "ba107293d55f029f7873", "bae74c764205b908a5bd", "bb087b53adc3abbee592", "bbad853d8cf62c301fc9", "bf1ad67c691280a48992", "c28115c4e0540b3c0df7", "c893c6ed27fdf1718684", "cc3eb1486fb33d6bb2d2", "cd2ab16143117f9e90fe", "cf4fbd156dc090401cd4", "d2289259fba8e53f1586", "d528b7c11c367f6ea28b", "d5f19a0df23bac1f1bba", "d75526fb364e8c20b4b8", "d7f4d8e1b47c1f6242e7", "d8a97ac60a3c580bd67c", "e22441e2b07ea2f73ea3", "e5a9dc0496223de9f8cd", "f38c73e1bdf5f2dacadd", "f3bf414571daea9ccb0e", "f7410da9948ac3444541"];
  function store(k, v){ try { if (v === undefined) return localStorage.getItem(k) || ''; localStorage.setItem(k, v); } catch(e) { return ''; } }
  function norm(x){
    return String(x || '').replace(/[０-９Ａ-Ｚａ-ｚ]/g, function(c){ return String.fromCharCode(c.charCodeAt(0) - 0xFEE0); })
      .toUpperCase().replace(/[^0-9A-Z]/g, '');
  }
  function okForm(s){ return /^\d{8,10}$/.test(s) || /^T\d{3}$/.test(s); }
  function hex(buf){ var a = new Uint8Array(buf), s = ''; for (var i = 0; i < a.length; i++) s += ('0' + a[i].toString(16)).slice(-2); return s; }
  function known(s){
    if (TEST.indexOf(s) >= 0) return Promise.resolve(true);
    if (!/^\d{8,10}$/.test(s)) return Promise.resolve(false);
    try {
      return crypto.subtle.digest('SHA-256', new TextEncoder().encode(SALT + s))
        .then(function(b){ return H.indexOf(hex(b).slice(0, 20)) >= 0; });
    } catch(e) { return Promise.resolve(false); }
  }
  var sid = norm(store(KEY)), gate = null;
  function tell(st){ try { window.dispatchEvent(new CustomEvent('nl-gate', {detail: {st: st, sid: sid}})); } catch(e) {} }
  function open_(){
    tell('open');
    document.documentElement.classList.remove('vg-locked');
    if (gate){ gate.parentNode.removeChild(gate); gate = null; }
    badge();
  }
  function lock(msg){
    document.documentElement.classList.add('vg-locked');
    if (gate) return;
    tell('shown');
    gate = document.createElement('div');
    gate.className = 'vg-gate';
    gate.innerHTML =
      '<form class="vg-card" autocomplete="off">' +
      '<div class="vg-t">学籍番号を入れてください</div>' +
      '<p class="vg-d">情報システム応用の受講生のためのページです．学籍番号を入れると開きます．</p>' +
      '<label class="vg-l">学籍番号</label>' +
      '<input class="vg-in" inputmode="numeric" placeholder="1116240000" aria-label="学籍番号">' +
      '<button type="button" class="vg-go">ページを開く</button>' +
      '<p class="vg-msg"></p>' +
      '<p class="vg-note">入れた番号は，このブラウザが覚えます（次からは入れなくても開きます）．<span class="vg-rec">このページの閲覧情報を記録します．</span></p>' +
      '</form>';
    document.body.appendChild(gate);
    var f = gate.querySelector('form'), inp = gate.querySelector('.vg-in'), m = gate.querySelector('.vg-msg'), b = gate.querySelector('.vg-go');
    if (msg) m.textContent = msg;
    setTimeout(function(){ try { inp.focus(); } catch(e) {} }, 50);
    f.addEventListener('submit', function(ev){ ev.preventDefault(); });
    inp.addEventListener('keydown', function(ev){ if (ev.key === 'Enter'){ ev.preventDefault(); go(); } });
    b.addEventListener('click', go);
    function go(){
      if (b.disabled) return;
      var s = norm(inp.value);
      if (!okForm(s)){ m.textContent = '学籍番号（数字だけ）を入れてください'; return; }
      b.disabled = true; m.textContent = '確かめています…';
      known(s).then(function(ok){
        b.disabled = false;
        if (ok){ sid = s; store(KEY, s); m.textContent = ''; open_(); }
        else { m.textContent = 'この学籍番号は 情報システム応用 の名簿にありません．打ち間違いがないか確かめてください'; tell('ng'); }
      });
    }
  }
  // 左下の小さな札（下4桁と「変える」）
  function badge(){
    var old = document.querySelector('.vg-badge');
    if (old) old.parentNode.removeChild(old);
    var e = document.createElement('div');
    e.className = 'vg-badge';
    e.innerHTML = '学籍番号 下4桁 <b>' + sid.slice(-4) + '</b> <button type="button">変える</button>';
    e.querySelector('button').addEventListener('click', function(){
      store(KEY, ''); sid = '';
      e.parentNode.removeChild(e);
      lock();
    });
    document.body.appendChild(e);
  }
  if (sid && okForm(sid)) known(sid).then(function(ok){ if (ok) open_(); else { store(KEY, ''); sid = ''; lock(); } });
  else lock();
})();

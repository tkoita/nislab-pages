/* NISLab alive 3D
   [data-3d]                 … ロゴ画像（またはそれを包む要素）や「NISLab」の文字を，厚みのある立体にして，
                               呼吸するように揺らし，指やマウスに合わせて傾ける
   [data-3d-colors="#a,#b"]  … 厚みの色（手前→奥．複数なら帯状にくり返す）
   [data-3d-amp="1"]         … 揺れの大きさの倍率
   sparkle.js の後に読み込む（光の帯ごと立体にするため） */
{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const css = document.createElement('style');
  css.textContent = `
  .d3i{position:relative;transform-style:preserve-3d;will-change:transform}
  .d3f{position:relative;transform-style:preserve-3d}
  .d3l{position:absolute;inset:0;pointer-events:none;user-select:none;text-shadow:none!important;-webkit-text-fill-color:currentColor}
  .d3l .g::before,.d3l .g::after{display:none!important}
  .d3l *{color:inherit!important;background:none!important;text-shadow:none!important;-webkit-text-fill-color:currentColor!important}`;
  document.head.appendChild(css);

  const lum = c => { const m = c.match(/\d+(\.\d+)?/g); if (!m) return 0; const [r, g, b] = m.map(Number); return (0.299 * r + 0.587 * g + 0.114 * b) / 255; };
  const pageDark = (() => {
    for (const el of [document.body, document.documentElement]) {
      const bg = getComputedStyle(el).backgroundColor;
      if (bg && !/rgba\(0, 0, 0, 0\)|transparent/.test(bg)) return lum(bg) < .5;
    }
    return true;
  })();
  const mix = (a, b, k) => {
    const p = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
    const A = p(a), B = p(b);
    return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * k).toString(16).padStart(2, '0')).join('');
  };

  const items = [];
  for (let E of document.querySelectorAll('[data-3d]')) {
    if (E.tagName === 'IMG') {
      const o = document.createElement('span');
      o.className = E.className; o.style.cssText = E.style.cssText;
      o.style.display = o.style.display || 'inline-block';
      for (const a of ['data-3d', 'data-3d-colors', 'data-3d-amp']) if (E.hasAttribute(a)) o.setAttribute(a, E.getAttribute(a));
      E.removeAttribute('class'); E.removeAttribute('style'); E.removeAttribute('data-3d');
      E.style.cssText = 'display:block;width:100%;height:auto';
      E.replaceWith(o); o.appendChild(E); E = o;
    }
    const img = E.querySelector('img');
    const isImg = !!img;
    const inner = document.createElement('span');
    inner.className = 'd3i';
    inner.style.display = isImg ? 'block' : 'inline-block';
    const face = document.createElement('span');
    face.className = 'd3f';
    face.style.display = isImg ? 'block' : 'inline';
    while (E.firstChild) face.appendChild(E.firstChild);
    inner.appendChild(face); E.appendChild(inner);
    E.style.perspective = 'none';

    const cs = getComputedStyle(E);
    const clip = cs.webkitBackgroundClip === 'text' || cs.backgroundClip === 'text';
    if (clip) {
      face.style.backgroundImage = cs.backgroundImage;
      face.style.webkitBackgroundClip = 'text'; face.style.backgroundClip = 'text';
      face.style.color = 'transparent'; face.style.webkitTextFillColor = 'transparent';
      face.style.display = 'inline-block';
      E.style.backgroundImage = 'none';
    }

    const N = isImg ? 12 : 14;
    const size = isImg ? (img.getBoundingClientRect().width || 200) : parseFloat(cs.fontSize);
    const step = isImg ? Math.max(.8, size * .0075) : Math.max(.8, size * .011);
    const given = (E.dataset['3dColors'] || '').split(',').map(s => s.trim()).filter(Boolean);
    const near = pageDark ? '#4a7fe6' : '#9aa3b5', far = pageDark ? '#071230' : '#4c5466';
    for (let k = N; k >= 1; k--) {
      let L;
      if (isImg) {
        L = img.cloneNode(false);
        L.removeAttribute('class'); L.removeAttribute('id'); L.alt = '';
        L.style.cssText = `position:absolute;inset:0;width:100%;height:100%;max-width:none;margin:0;translate:none;rotate:none;scale:none;animation:none;
          filter:brightness(${(.55 - .3 * k / N).toFixed(2)}) saturate(1.3);transform:translateZ(${(-k * step).toFixed(2)}px)`;
      } else {
        L = document.createElement('span');
        L.className = 'd3l';
        L.innerHTML = face.innerHTML;
        const col = given.length > 1 ? given[Math.floor((k - 1) / Math.ceil(N / given.length)) % given.length]
          : given.length === 1 ? mix(given[0], far, k / N * .7) : mix(near, far, k / N);
        L.style.color = col;
        L.style.transform = `translateZ(${(-k * step).toFixed(2)}px)`;
      }
      L.setAttribute('aria-hidden', 'true');
      inner.insertBefore(L, face);
    }
    face.style.transform = 'translateZ(0.5px)';
    items.push({ E, inner, isImg, ph: Math.random() * 6.28, amp: +(E.dataset['3dAmp'] || 1), vis: true, rx: 0, ry: 0 });
  }

  let px = 0, py = 0, tx = 0, ty = 0;
  const pt = (x, y) => { tx = (x / innerWidth) * 2 - 1; ty = (y / innerHeight) * 2 - 1; };
  addEventListener('pointermove', e => pt(e.clientX, e.clientY), { passive: true });
  addEventListener('touchmove', e => { const t = e.touches[0]; if (t) pt(t.clientX, t.clientY); }, { passive: true });
  addEventListener('touchend', () => { tx = ty = 0; });
  addEventListener('pointerleave', () => { tx = ty = 0; });

  const io = new IntersectionObserver(es => { for (const e of es) { const it = items.find(i => i.E === e.target); if (it) it.vis = e.isIntersecting; } });
  for (const it of items) io.observe(it.E);

  const apply = (it, t) => {
    const s = it.isImg ? 1 : .75, a = it.amp;
    const idleX = Math.sin(t / 1900 + it.ph) * 14 * s * a;
    const idleY = Math.sin(t / 1300 + it.ph * 1.7) * 24 * s * a;
    const rx = idleX - py * 16 * a, ry = idleY + px * 26 * a;
    const bob = Math.sin(t / 1100 + it.ph) * (it.isImg ? 6 : 4) * a;
    const breath = 1 + Math.sin(t / 900 + it.ph) * .025 * a;
    it.inner.style.transform = `perspective(900px) translateY(${bob.toFixed(2)}px) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg) scale(${breath.toFixed(4)})`;
  };
  if (reduce) { for (const it of items) it.inner.style.transform = 'perspective(900px) rotateX(10deg) rotateY(-16deg)'; }
  else {
    const frame = t => {
      px += (tx - px) * .06; py += (ty - py) * .06;
      for (const it of items) if (it.vis) apply(it, t);
      requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  }
}

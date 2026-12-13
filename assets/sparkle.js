/* NISLab sparkle accents
   [data-sparkle="#fff,#8fd3ea"]  … その要素の上に，またたく星（4本の光条）と漂う光の粒を描く
   [data-sparkle-n="40"]          … 星の数（省略可）
   [data-shine]                   … 中の画像の形に沿って，光の帯が数秒おきに横切る */
{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const css = document.createElement('style');
  css.textContent = `
  span.nb{display:inline-block}
  .spk-c{position:absolute!important;inset:0;margin:0!important;width:100%;height:100%;pointer-events:none;z-index:2}
  [data-shine]{position:relative;display:inline-block;line-height:0}
  [data-shine] .spk-sh{position:absolute!important;inset:0;pointer-events:none;
    -webkit-mask-size:100% 100%;mask-size:100% 100%;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;
    background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.95) 48%,rgba(255,255,255,0) 60%) no-repeat;
    background-size:250% 100%;background-position:150% 0;mix-blend-mode:screen;
    animation:spk-sweep 5.5s cubic-bezier(.45,.05,.3,1) 1.2s infinite}
  @keyframes spk-sweep{0%{background-position:150% 0}38%,100%{background-position:-60% 0}}
  @media (prefers-reduced-motion:reduce){[data-shine] .spk-sh{display:none}}`;
  document.head.appendChild(css);

  for (const w of document.querySelectorAll('[data-shine]')) {
    const img = w.querySelector('img');
    if (!img) continue;
    const sh = document.createElement('span');
    sh.className = 'spk-sh';
    const u = `url("${img.getAttribute('src')}")`;
    sh.style.webkitMaskImage = u; sh.style.maskImage = u;
    if (w.dataset.shine === 'light') sh.style.mixBlendMode = 'overlay';
    w.appendChild(sh);
  }

  const fields = [];
  for (const el of document.querySelectorAll('[data-sparkle]')) {
    if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
    const c = document.createElement('canvas');
    c.className = 'spk-c';
    c.setAttribute('aria-hidden', 'true');
    el.appendChild(c);
    const cols = (el.dataset.sparkle || '#ffffff').split(',').map(s => s.trim());
    const n = +el.dataset.sparkleN || 34;
    fields.push({ el, c, ctx: c.getContext('2d'), cols, n, stars: [], dust: [], w: 0, h: 0, vis: true });
  }

  const rnd = (a, b) => a + Math.random() * (b - a);
  const newStar = (f, t, born) => ({
    x: rnd(0, f.w), y: rnd(0, f.h), r: rnd(3, 11) * (Math.random() < .12 ? 2 : 1),
    col: f.cols[Math.floor(Math.random() * f.cols.length)],
    t0: born ? t - rnd(0, 3000) : t + rnd(0, 2500), life: rnd(1400, 3200), rot: rnd(0, .6)
  });
  const newDust = f => ({ x: rnd(0, f.w), y: rnd(0, f.h), r: rnd(.6, 1.8), vy: rnd(-.12, -.02), vx: rnd(-.05, .05),
    a: rnd(.15, .6), ph: rnd(0, 6.28), col: f.cols[Math.floor(Math.random() * f.cols.length)] });

  const size = f => {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    f.w = f.el.clientWidth; f.h = f.el.clientHeight;
    f.c.width = Math.round(f.w * dpr); f.c.height = Math.round(f.h * dpr);
    f.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const t = performance.now();
    f.stars = Array.from({ length: f.n }, () => newStar(f, t, true));
    f.dust = Array.from({ length: Math.round(f.n * 1.4) }, () => newDust(f));
  };

  const drawStar = (ctx, s, k) => {
    const r = s.r * k, a = Math.min(1, k * 1.3);
    ctx.save(); ctx.translate(s.x, s.y); ctx.rotate(s.rot);
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, r * 1.6);
    g.addColorStop(0, s.col); g.addColorStop(1, 'transparent');
    ctx.globalAlpha = a * .45; ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(0, 0, r * 1.6, 0, 6.283); ctx.fill();
    ctx.globalAlpha = a; ctx.fillStyle = '#fff';
    ctx.beginPath();
    const q = r * .14;
    ctx.moveTo(0, -r); ctx.quadraticCurveTo(q, -q, r, 0); ctx.quadraticCurveTo(q, q, 0, r);
    ctx.quadraticCurveTo(-q, q, -r, 0); ctx.quadraticCurveTo(-q, -q, 0, -r); ctx.fill();
    ctx.restore();
  };

  const frame = t => {
    for (const f of fields) {
      if (!f.vis || !f.w) continue;
      const ctx = f.ctx; ctx.clearRect(0, 0, f.w, f.h);
      ctx.globalCompositeOperation = 'lighter';
      for (const d of f.dust) {
        if (!reduce) { d.x += d.vx; d.y += d.vy; if (d.y < -4) { d.y = f.h + 4; d.x = rnd(0, f.w); } }
        ctx.globalAlpha = d.a * (.6 + .4 * Math.sin(t / 700 + d.ph));
        ctx.fillStyle = d.col; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 6.283); ctx.fill();
      }
      for (let i = 0; i < f.stars.length; i++) {
        const s = f.stars[i], p = (t - s.t0) / s.life;
        if (p < 0) continue;
        if (p > 1) { f.stars[i] = newStar(f, t, false); continue; }
        drawStar(ctx, s, reduce ? .7 : Math.sin(p * Math.PI) ** 2);
      }
      ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
    }
    if (!reduce) requestAnimationFrame(frame);
  };

  const io = new IntersectionObserver(es => { for (const e of es) { const f = fields.find(x => x.el === e.target); if (f) f.vis = e.isIntersecting; } });
  const ro = new ResizeObserver(es => { for (const e of es) { const f = fields.find(x => x.el === e.target); if (f) size(f); } });
  for (const f of fields) { size(f); io.observe(f.el); ro.observe(f.el); }
  requestAnimationFrame(frame);
}

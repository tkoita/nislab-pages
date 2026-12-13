/* NISLab typing
   ページ内の「ネットワーク情報システム研究室」を自動で見つけ，
   日本語入力のように「ねっとわーく → ネットワーク」と打ち込んで変換する動きにする．
   点滅するカーソル付き．打ち終わると少し止まり，消して打ち直す（くり返し）． */
{
  const FINAL = 'ネットワーク情報システム研究室';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const css = document.createElement('style');
  css.textContent = `
  .tw-g{display:inline-block;white-space:nowrap}
  .tw-k{text-decoration:underline;text-decoration-thickness:.06em;text-underline-offset:.16em}
  .tw-c{background:rgba(120,170,255,.38);border-radius:.08em;transition:background .25s}
  .tw-cur{display:inline-block;width:.09em;height:1.02em;margin-left:.06em;vertical-align:-.14em;background:currentColor;border-radius:.03em;box-shadow:0 0 .35em currentColor}
  .tw-cur.blink{animation:tw-blink 1.05s steps(1) infinite}
  @keyframes tw-blink{50%{opacity:0}}`;
  document.head.appendChild(css);

  // 打鍵の単位：かなで打って，変換して確定する
  const words = [
    { kana: 'ねっとわーく', out: 'ネットワーク', g: 0 },
    { kana: 'じょうほう', out: '情報', g: 1 },
    { kana: 'しすてむ', out: 'システム', g: 1 },
    { kana: 'けんきゅうしつ', out: '研究室', g: 2 },
  ];

  const targets = [...document.querySelectorAll('h1,h2,p,strong,div,span')].filter(el =>
    el.textContent.replace(/\s/g, '') === FINAL &&
    ![...el.children].some(c => c.textContent.replace(/\s/g, '') === FINAL));

  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const jit = (a, b) => a + Math.random() * (b - a);

  for (const el of targets) {
    const useBr = !!el.querySelector('br');
    const h = el.getBoundingClientRect().height;
    el.setAttribute('aria-label', FINAL);
    el.style.minHeight = h + 'px';
    el.innerHTML = '';
    const box = document.createElement('span');
    box.setAttribute('aria-hidden', 'true');
    el.appendChild(box);
    const groups = [0, 1, 2].map(i => {
      const g = document.createElement('span'); g.className = 'tw-g';
      box.appendChild(g);
      if (useBr && i < 2) box.appendChild(document.createElement('br'));
      return g;
    });
    const cur = document.createElement('span'); cur.className = 'tw-cur';

    const showFinal = () => {
      groups.forEach(g => g.textContent = '');
      for (const w of words) groups[w.g].textContent += w.out;
      groups[2].appendChild(cur); cur.classList.add('blink');
    };
    if (reduce) { showFinal(); continue; }

    const run = async () => {
      const delay = (parseFloat(getComputedStyle(el).animationDelay) || 0) * 1000;
      await sleep(delay + 450);
      for (;;) {
        cur.classList.remove('blink');
        for (const w of words) {
          const g = groups[w.g];
          const done = document.createTextNode('');
          const pend = document.createElement('span'); pend.className = 'tw-k';
          g.append(done, pend, cur);
          for (const ch of w.kana) { pend.textContent += ch; await sleep(jit(38, 85)); }
          await sleep(jit(90, 160));
          pend.className = 'tw-c'; pend.textContent = w.out;      // 変換
          await sleep(jit(130, 200));
          pend.className = ''; done.textContent = w.out; pend.remove(); // 確定
          g.appendChild(cur);
          await sleep(jit(40, 90));
        }
        cur.classList.add('blink');
        await sleep(5200);
        cur.classList.remove('blink');
        // 素早く消す
        for (let i = 2; i >= 0; i--) {
          const g = groups[i];
          while (g.textContent.length) {
            const nodes = [...g.childNodes].filter(n => n !== cur);
            const t = nodes[nodes.length - 1];
            if (t.nodeType === 3) { t.textContent = t.textContent.slice(0, -1); if (!t.textContent) t.remove(); }
            else t.remove();
            g.appendChild(cur);
            await sleep(26);
          }
          if (i > 0) groups[i - 1].appendChild(cur);
        }
        groups[0].appendChild(cur);
        await sleep(650);
      }
    };
    groups[0].appendChild(cur); cur.classList.add('blink');
    const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); run(); } });
    io.observe(el);
  }
}

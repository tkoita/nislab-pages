/* NISLab type number
   .tno … 研究室名の下に置く「Type No.XX」．ときどき文字がくずれて，また元にもどる */
{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const css = document.createElement('style');
  css.textContent = `
  .tno{display:block!important;margin:.9em auto 0!important;padding:0!important;font:600 clamp(11px,1.25vw,14px)/1.4 ui-monospace,"SF Mono",Menlo,Consolas,monospace!important;
    letter-spacing:.42em!important;text-indent:.42em;color:currentColor!important;-webkit-text-fill-color:currentColor!important;background:none!important;
    opacity:.6;text-transform:none!important;white-space:nowrap;text-shadow:0 0 12px currentColor;user-select:none}
  .tno::before,.tno::after{content:"";display:inline-block;width:1.6em;height:1px;background:currentColor;opacity:.5;vertical-align:middle;margin:0 .9em .15em}
  .tno::after{margin-left:.48em}`;
  document.head.appendChild(css);
  const G = '0123456789ABCDEF#%$&?/\\<>';
  for (const el of document.querySelectorAll('.tno')) {
    const fin = el.textContent;
    el.setAttribute('aria-label', fin);
    const run = () => {
      let f = 0;
      const tick = () => {
        f++;
        let s = '';
        for (let i = 0; i < fin.length; i++) s += (fin[i] === ' ' || i < f / 2.4) ? fin[i] : G[Math.random() * G.length | 0];
        el.textContent = s;
        if (f / 2.4 < fin.length) requestAnimationFrame(tick); else el.textContent = fin;
      };
      tick();
    };
    if (!reduce) {
      setTimeout(run, 1100);
      setInterval(() => { if (!document.hidden) run(); }, 9000 + Math.random() * 4000);
    }
  }
}

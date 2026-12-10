const { chromium } = require('playwright');
const F = 'file:///home/user/design-soul/evals/site-reviews/cerbos/after/index.html';
const OUT = '/home/user/design-soul/evals/site-reviews/cerbos/design-soul/walk/';
(async () => {
  const b = await chromium.launch(); const log = [];
  // 1. keyboard at desktop
  let p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(e.message));
  const failed = []; p.on('requestfailed', r => failed.push(r.url()));
  await p.goto(F); await p.waitForTimeout(1000);
  const seq = [];
  for (let i = 0; i < 40; i++) { await p.keyboard.press('Tab'); seq.push(await p.evaluate(() => { const a = document.activeElement; const cs = getComputedStyle(a); return (a.textContent || a.getAttribute('aria-label') || a.id || a.tagName).trim().slice(0, 28) + ' |outline ' + cs.outlineStyle + ' ' + cs.outlineWidth; })); }
  log.push('TAB ORDER (desktop):\n' + seq.join('\n'));
  // playground by keyboard
  await p.focus('#role-user'); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(400);
  log.push('after ArrowRight on role: ' + await p.textContent('#result'));
  await p.focus('#act-read'); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(400);
  log.push('after ArrowRight on action: ' + await p.textContent('#result'));
  await p.focus('#role-admin'); await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(400);
  log.push('role back to user, action create: ' + await p.textContent('#result'));
  await p.screenshot({ path: OUT + 'deny-state.png', clip: { x: 0, y: 1550, width: 1440, height: 800 } }).catch(()=>{});
  log.push('console errors: ' + JSON.stringify(errs)); log.push('failed requests: ' + JSON.stringify(failed));
  // links
  const links = await p.$$eval('a', as => as.map(a => a.href));
  log.push('links: ' + links.length + ' unique ' + new Set(links).size + '; non-https: ' + JSON.stringify(links.filter(h => !h.startsWith('https://'))));
  await p.close();
  // 2. widths 320, 390 overflow; menu
  for (const w of [320, 390]) {
    p = await b.newPage({ viewport: { width: w, height: 800 } }); await p.goto(F); await p.waitForTimeout(800);
    const ov = await p.evaluate(() => document.documentElement.scrollWidth); log.push(`width ${w}: scrollWidth ${ov}`);
    await p.click('.menu summary'); await p.waitForTimeout(200); log.push(`menu open at ${w}: ` + await p.evaluate(() => [...document.querySelectorAll('.menu ul a')].filter(a => a.getBoundingClientRect().height > 0).length) + ' links visible');
    const small = await p.evaluate(() => [...document.querySelectorAll('a,button,summary,label')].filter(e => { const r = e.getBoundingClientRect(); return r.height > 0 && r.height < 24; }).map(e => e.textContent.trim().slice(0, 20)));
    log.push(`targets under 24px at ${w}: ` + JSON.stringify(small));
    if (w === 390) await p.screenshot({ path: OUT + 'menu-open-390.png' });
    await p.close();
  }
  // 3. reduced motion + missing images + 200% text
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
  p = await ctx.newPage(); await p.route('**/*.svg', r => r.abort()); await p.goto(F); await p.waitForTimeout(800);
  await p.check('#act-create'); await p.waitForTimeout(50); log.push('reduced motion, create as user, 50ms later: ' + await p.textContent('#result'));
  await p.screenshot({ path: OUT + 'no-images-1440.png' });
  await p.evaluate(() => document.documentElement.style.fontSize = '200%'); await p.waitForTimeout(300);
  log.push('200% text scrollWidth: ' + await p.evaluate(() => document.documentElement.scrollWidth));
  await p.screenshot({ path: OUT + 'text-200-1440.png' });
  await ctx.close();
  // 4. no script
  const c2 = await b.newContext({ javaScriptEnabled: false, viewport: { width: 1440, height: 900 } }); p = await c2.newPage(); await p.goto(F); await p.waitForTimeout(500);
  log.push('no-JS result text: ' + await p.textContent('#result'));
  await c2.close();
  require('fs').writeFileSync(OUT + 'walk.txt', log.join('\n'));
  console.log(log.join('\n')); await b.close();
})();

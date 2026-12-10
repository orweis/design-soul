// Task walk (scripted, not a person). Usage: node walk2.js
const { chromium } = require('playwright');
const URL = 'file:///home/user/design-soul/evals/site-reviews/opa/after2/index.html';
const OUT = '/home/user/design-soul/evals/site-reviews/opa/design-soul-2/work/';
(async () => {
  const b = await chromium.launch();
  const log = [];
  // 1. keyboard at desktop
  let p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [];
  p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
  p.on('pageerror', (e) => errs.push(String(e)));
  p.on('requestfailed', (r) => { if (r.url().startsWith('file:')) errs.push('failed ' + r.url()); });
  await p.goto(URL, { waitUntil: 'networkidle' });
  const seq = [];
  for (let i = 0; i < 14; i++) {
    await p.keyboard.press('Tab');
    seq.push(await p.evaluate(() => { const a = document.activeElement; const cs = getComputedStyle(a); return (a.textContent || a.getAttribute('aria-label') || a.tagName).trim().slice(0, 32) + ' | outline ' + cs.outlineStyle + ' ' + cs.outlineColor; }));
  }
  log.push('Tab order (first 14):\n  ' + seq.join('\n  '));
  // tabs by keyboard
  await p.focus('#tab-api'); await p.keyboard.press('ArrowRight');
  log.push('ArrowRight on API tab -> selected: ' + await p.evaluate(() => document.querySelector('[role=tab][aria-selected=true]').textContent) + '; visible panel: ' + await p.evaluate(() => [...document.querySelectorAll('[data-panel]')].filter((x) => !x.hidden).map((x) => x.id).join()));
  await p.keyboard.press('End');
  log.push('End -> ' + await p.evaluate(() => document.querySelector('[role=tab][aria-selected=true]').textContent));
  await p.evaluate(() => document.querySelector('.tabs').scrollIntoView()); await p.screenshot({ path: OUT + 'walk2-tabs.png' });
  // survey close
  await p.click('.notice-close');
  log.push('Survey closed: ' + await p.evaluate(() => document.getElementById('survey').hidden));
  log.push('Console/page errors: ' + (errs.length ? errs.join('; ') : 'none'));
  await p.close();
  // 2. widths
  for (const w of [320, 390]) {
    p = await b.newPage({ viewport: { width: w, height: 844 } });
    await p.goto(URL, { waitUntil: 'networkidle' });
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    const fold = await p.evaluate(() => { const r = (s) => document.querySelector(s).getBoundingClientRect().bottom; return { h1: r('h1'), lede: r('.lede'), btn: r('.btn--primary') }; });
    log.push(`${w}px: scrollWidth ${sw}; bottoms h1 ${fold.h1|0} lede ${fold.lede|0} primary ${fold.btn|0} (viewport 844)`);
    if (w === 390) { await p.click('.nav-toggle'); await p.screenshot({ path: OUT + 'walk2-menu.png' }); log.push('390 menu opens: ' + await p.evaluate(() => getComputedStyle(document.querySelector('.nav-links')).display)); }
    await p.close();
  }
  // 1280x800 fold
  p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  await p.goto(URL, { waitUntil: 'networkidle' });
  log.push('1280x800 primary bottom: ' + (await p.evaluate(() => document.querySelector('.btn--primary').getBoundingClientRect().bottom) | 0));
  await p.close();
  // 3. images blocked
  const c = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await c.route(/\.(webp|png|svg)$/, (r) => r.abort());
  p = await c.newPage(); await p.goto(URL, { waitUntil: 'load' }).catch(() => {});
  await p.screenshot({ path: OUT + 'walk2-noimg.png' });
  await c.close();
  // 4. reduced motion and no JS
  const rm = await b.newContext({ reducedMotion: 'reduce', javaScriptEnabled: false, viewport: { width: 1440, height: 900 } });
  p = await rm.newPage(); await p.goto(URL, { waitUntil: 'networkidle' });
  log.push('No JS: panels visible ' + await p.evaluate(() => [...document.querySelectorAll('[data-panel]')].filter((x) => x.offsetHeight > 0).length) + '/4; tablist hidden ' + await p.evaluate(() => document.querySelector('.tabs').hidden) + '; nav links shown at desktop ' + await p.evaluate(() => getComputedStyle(document.querySelector('.nav-links')).display));
  await rm.close();
  const rm2 = await b.newContext({ reducedMotion: 'reduce', viewport: { width: 390, height: 844 } });
  p = await rm2.newPage(); await p.goto(URL, { waitUntil: 'networkidle' });
  log.push('Reduced motion: first output opacity ' + await p.evaluate(() => getComputedStyle(document.querySelector('.code--output')).opacity));
  await rm2.close();
  // 5. 200% text
  p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto(URL, { waitUntil: 'networkidle' });
  await p.addStyleTag({ content: 'html{font-size:200%}' });
  await p.screenshot({ path: OUT + 'walk2-200.png' });
  log.push('200% text: scrollWidth ' + await p.evaluate(() => document.documentElement.scrollWidth));
  await p.close();
  await b.close();
  console.log(log.join('\n'));
})();

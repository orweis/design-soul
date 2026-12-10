const { chromium } = require('playwright');
const url = 'file:///home/user/design-soul/evals/site-reviews/lingscars/after2/index.html';
(async () => {
  const b = await chromium.launch(); const out = [];
  // 390 touch: budget under 250
  let ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  let p = await ctx.newPage(); const errs = []; p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('requestfailed', r => errs.push('failed ' + r.url()));
  await p.goto(url); await p.waitForTimeout(800);
  await p.selectOption('select[name=budget]', '250'); await p.tap('.go'); await p.waitForTimeout(400);
  out.push('390 <=250: ' + await p.textContent('#result') + ' | ' + (await p.$$eval('.offer:not([hidden]) .o-name', e => e.map(x => x.textContent))).join(', '));
  await p.selectOption('#f-make', 'Audi'); await p.tap('.go'); await p.waitForTimeout(300);
  out.push('Audi <=250: ' + await p.textContent('#result') + ' | link ' + await p.getAttribute('#result a:last-child', 'href'));
  const small = await p.$$eval('a,button,select,summary,label', els => els.filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height && r.height < 24 && getComputedStyle(e).visibility !== 'hidden'; }).map(e => e.tagName + ':' + (e.textContent || '').trim().slice(0, 30)));
  out.push('targets under 24px at 390: ' + small.length + ' ' + small.slice(0, 8).join(' | '));
  await p.screenshot({ path: 'walk-390-empty.png' });
  out.push('console/failed: ' + errs.length + ' ' + errs.slice(0, 3).join(' | '));
  await ctx.close();
  // keyboard at 1440
  ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); p = await ctx.newPage(); await p.goto(url); await p.waitForTimeout(500);
  const stops = [];
  for (let i = 0; i < 24; i++) { await p.keyboard.press('Tab'); stops.push(await p.evaluate(() => { const a = document.activeElement; const cs = getComputedStyle(a); const lab = a.closest('label'); const ow = lab ? getComputedStyle(lab).outlineStyle : cs.outlineStyle; return (a.tagName + ':' + (a.textContent || a.value || a.name || '').trim().slice(0, 18)) + (ow === 'none' && cs.outlineStyle === 'none' ? '[NO RING]' : ''); })); }
  out.push('tab order: ' + stops.join(' > '));
  // van goes to live van page
  await p.check('input[value=van]', { force: true });
  const [nav] = await Promise.all([p.waitForRequest(r => r.url().includes('van-lease-deals'), { timeout: 3000 }).catch(() => null), p.click('.go')]);
  out.push('van search goes to: ' + (nav ? nav.url() : 'none'));
  await ctx.close();
  // 320, reduced motion, images blocked, 200% text
  ctx = await b.newContext({ viewport: { width: 320, height: 700 }, reducedMotion: 'reduce' }); p = await ctx.newPage();
  await p.route('**/*.webp', r => r.abort()); await p.goto(url); await p.waitForTimeout(500);
  out.push('320 scrollWidth (images blocked, reduced motion): ' + await p.evaluate(() => document.documentElement.scrollWidth));
  out.push('ticker animation under reduced motion: ' + await p.$eval('.tick-track', e => getComputedStyle(e).animationName + ' ' + getComputedStyle(e).animationDuration));
  await p.evaluate(() => document.documentElement.style.fontSize = '200%'); await p.waitForTimeout(300);
  out.push('320 at 200% text scrollWidth: ' + await p.evaluate(() => document.documentElement.scrollWidth));
  await p.screenshot({ path: 'walk-320-noimg-200.png' });
  await ctx.close();
  // ticker pause button
  ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); p = await ctx.newPage(); await p.goto(url);
  await p.click('.tick-btn'); out.push('pause: ' + await p.textContent('.tick-btn') + ' / ' + await p.$eval('.tick-track', e => getComputedStyle(e).animationPlayState));
  for (const w of [1280, 1920]) { await p.setViewportSize({ width: w, height: w === 1280 ? 800 : 1080 }); out.push(w + ' scrollWidth ' + await p.evaluate(() => document.documentElement.scrollWidth) + '; Get deals bottom ' + Math.round(await p.$eval('.go', e => e.getBoundingClientRect().bottom))); }
  await b.close(); console.log(out.join('\n'));
})();

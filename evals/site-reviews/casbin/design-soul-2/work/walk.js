const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const url = process.argv[2];
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
  const p = await c.newPage(); await p.route('**/plexus-*', r => r.abort());
  await p.goto(url); await p.waitForTimeout(3500);
  console.log('rotor after 3.5s reduced:', await p.textContent('#rotor'));
  await p.screenshot({ path: 'walk-noimg-reduced.png' });
  const p2 = await b.newPage({ viewport: { width: 1440, height: 900 }, javaScriptEnabled: false });
  const c2 = await b.newContext({ javaScriptEnabled: false, viewport: { width: 390, height: 844 } }); const q = await c2.newPage();
  await q.goto(url); console.log('nojs storeys visible:', await q.$$eval('.storey:not([hidden])', e => e.length), 'call:', (await q.textContent('#call-code')).trim().slice(0,40));
  const c3 = await b.newContext({ viewport: { width: 720, height: 900 } }); const z = await c3.newPage(); await z.goto(url);
  await z.evaluate(() => document.documentElement.style.fontSize = '200%'); await z.waitForTimeout(300);
  console.log('200% text scrollWidth', await z.evaluate(() => document.documentElement.scrollWidth));
  await b.close();
})();

const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const url = process.argv[2], out = process.argv[3];
  let p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto(url); await p.waitForTimeout(800);
  await p.click('label[for=m-rbac]'); await p.waitForTimeout(600);
  await p.screenshot({ path: out + '-rbac.png' });
  await p.hover('button[data-name="Rust"]'); await p.evaluate(() => document.querySelector('.langs').scrollIntoView()); await p.waitForTimeout(300);
  await p.screenshot({ path: out + '-rust.png' });
  await p.emulateMedia({ colorScheme: 'dark' }); await p.evaluate(() => window.scrollTo(0, 1500)); await p.waitForTimeout(300);
  await p.screenshot({ path: out + '-dark.png' });
  const p2 = await b.newPage({ viewport: { width: 320, height: 700 } });
  await p2.goto(url); await p2.waitForTimeout(500);
  console.log('320 scrollWidth', await p2.evaluate(() => document.documentElement.scrollWidth));
  await p2.screenshot({ path: out + '-320.png' });
  const p3 = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p3.goto(url.replace('index.html', '404.html')); await p3.waitForTimeout(500);
  await p3.screenshot({ path: out + '-404.png' });
  // keyboard: tab through first 14 stops
  const p4 = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p4.goto(url); const seen = [];
  for (let i = 0; i < 40; i++) { await p4.keyboard.press('Tab'); seen.push(await p4.evaluate(() => { const e = document.activeElement; return (e.textContent || e.getAttribute('aria-label') || e.id || e.tagName).trim().slice(0, 24); })); }
  console.log(seen.join(' | '));
  const errs = []; const p5 = await b.newPage(); p5.on('pageerror', e => errs.push(e.message)); p5.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p5.goto(url); await p5.waitForTimeout(800); console.log('errors', JSON.stringify(errs));
  await b.close();
})();

// task walk: tap targets, overflow, focus order, 200% text, long title, no image
const { chromium } = require('playwright');
const url = process.argv[2], out = process.argv[3];
(async () => {
  const b = await chromium.launch();
  const res = {};
  for (const w of [320, 390, 1280, 1440]) {
    const ctx = await b.newContext({ viewport: { width: w, height: w < 500 ? 844 : 800 } });
    const p = await ctx.newPage();
    await p.route('**/googletagmanager.com/**', r => r.abort());
    await p.goto(url);
    const r = await p.evaluate(() => {
      const small = [];
      for (const a of document.querySelectorAll('a')) {
        for (const rc of a.getClientRects()) { if (rc.height < 24 && rc.width > 0) small.push([a.textContent.trim().slice(0, 30), Math.round(rc.height)]); }
      }
      const wm = document.querySelector('.wm').getBoundingClientRect();
      const lis = [...document.querySelectorAll('.reg li')];
      const inFold = lis.filter(l => l.getBoundingClientRect().bottom <= innerHeight).length;
      return { scrollW: document.documentElement.scrollWidth, small, wmH: Math.round(wm.height), linksInFold: inFold };
    });
    res[w] = r;
    if (w === 390) {
      await p.addStyleTag({ content: 'html{font-size:200%} body,body *{font-size:200% !important}' });
      res['390@200%'] = await p.evaluate(() => document.documentElement.scrollWidth);
    }
    if (w === 1280) {
      const order = [];
      for (let i = 0; i < 22; i++) { await p.keyboard.press('Tab'); order.push(await p.evaluate(() => { const e = document.activeElement; const cs = getComputedStyle(e); return (e.textContent.trim() || e.querySelector('img')?.alt || '').slice(0, 25) + ' | outline ' + cs.outlineStyle + ' ' + cs.outlineWidth; })); }
      res.tabOrder = order;
    }
    await ctx.close();
  }
  // long title + missing image at 320
  const ctx = await b.newContext({ viewport: { width: 320, height: 700 } });
  const p = await ctx.newPage();
  await p.route('**/*.gif', r => r.abort());
  await p.route('**/googletagmanager.com/**', r => r.abort());
  await p.goto(url);
  await p.evaluate(() => { const a = document.querySelector('.reg a'); a.textContent = a.textContent + ' ' + a.textContent + ' Supercalifragilisticexpialidocious-Unbroken-Document-Title-2026'; });
  res.longTitle320 = await p.evaluate(() => document.documentElement.scrollWidth);
  await p.evaluate(() => document.querySelector('.ad').scrollIntoView());
  await p.screenshot({ path: out + '-noimage-320.png' });
  await b.close();
  console.log(JSON.stringify(res, null, 1));
})();

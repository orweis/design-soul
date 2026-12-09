// usage: node capture.js <url-or-file-url> <outPrefix>   writes <prefix>-desktop-fold.png, -desktop-full.png, -mobile-fold.png, -text.txt
const { chromium } = require('playwright');
(async () => {
  const [url, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const blocked = new Set();
  for (const [name, vp] of [['desktop', {width:1440,height:900}], ['mobile', {width:390,height:844}]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: name==='mobile'?2:1, ignoreHTTPSErrors: false,
      userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36' });
    const p = await ctx.newPage();
    p.on('requestfailed', r => { try { blocked.add(new URL(r.url()).host); } catch {} });
    try { await p.goto(url, { waitUntil: 'load', timeout: 45000 }); } catch (e) { console.log('goto', name, e.message.split('\n')[0]); }
    await p.waitForTimeout(3500);
    // dismiss common cookie banners
    for (const t of ['Accept all','Accept All','Accept','I agree','Got it','Allow all','OK']) {
      try { const el = p.getByRole('button', { name: t, exact: true }).first(); if (await el.isVisible({timeout:300})) { await el.click({timeout:1000}); break; } } catch {}
    }
    await p.waitForTimeout(800);
    await p.screenshot({ path: `${out}-${name}-fold.png` });
    if (name==='desktop') {
      // scroll to trigger lazy content then full page (capped)
      await p.evaluate(async () => { for (let y=0; y<document.body.scrollHeight && y<12000; y+=700) { window.scrollTo(0,y); await new Promise(r=>setTimeout(r,150)); } window.scrollTo(0,0); });
      await p.waitForTimeout(800);
      const h = Math.min(await p.evaluate(() => document.documentElement.scrollHeight), 9000);
      await p.screenshot({ path: `${out}-desktop-full.png`, clip: {x:0,y:0,width:1440,height:h}, fullPage: true });
      const text = await p.evaluate(() => document.body.innerText.slice(0, 20000));
      require('fs').writeFileSync(`${out}-text.txt`, (await p.title()) + '\n' + p.url() + '\n\n' + text);
    }
    await ctx.close();
  }
  console.log(out, 'failed-hosts:', [...blocked].join(' '));
  await b.close();
})();

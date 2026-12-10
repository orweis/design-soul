const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const u = 'file:///home/user/design-soul/evals/site-reviews/opa/design-soul-2/work/masked/index.html';
  const o = '/home/user/design-soul/evals/site-reviews/opa/design-soul-2/readback/';
  for (const [n, vp] of [['masked-desktop', {width:1440,height:900}], ['masked-mobile', {width:390,height:844}]]) {
    const p = await b.newPage({ viewport: vp }); await p.goto(u, { waitUntil: 'networkidle' }); await p.waitForTimeout(500);
    await p.screenshot({ path: o + n + '.png' }); if (n === 'masked-desktop') await p.screenshot({ path: o + 'masked-full.png', fullPage: true }); await p.close();
  }
  await b.close();
})();

const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
await p.goto('file:///home/user/design-soul/evals/site-reviews/lingscars/after2/index.html'); await p.waitForTimeout(600);
console.log(await p.evaluate(() => ['h1','.go','.poster.p1 img'].map(s => s + ' ' + JSON.stringify(document.querySelector(s).getBoundingClientRect().toJSON(), ['top','bottom'])).join('\n')));
await p.screenshot({ path: '/home/user/design-soul/evals/site-reviews/lingscars/design-soul-2/work/f1280.png' }); await b.close(); })();

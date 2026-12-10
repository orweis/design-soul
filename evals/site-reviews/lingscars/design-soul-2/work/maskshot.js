const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const u = 'file:///home/user/design-soul/evals/site-reviews/lingscars/design-soul-2/work/masked/index.html'; const d = '/home/user/design-soul/evals/site-reviews/lingscars/design-soul-2/readback/';
let p = await b.newPage({ viewport: { width: 1440, height: 900 } }); await p.goto(u); await p.waitForTimeout(1200); await p.screenshot({ path: d + 'masked-desktop.png' });
await p.screenshot({ path: d + 'masked-desktop-full.png', fullPage: true });
p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 })).newPage(); await p.goto(u); await p.waitForTimeout(1200); await p.screenshot({ path: d + 'masked-mobile.png' });
await b.close(); })();

const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
await p.goto(process.argv[2]); await p.click('.nav-links details summary'); await p.waitForTimeout(200); await p.screenshot({ path: process.argv[3], clip: { x: 0, y: 0, width: 900, height: 450 } }); await b.close(); })();

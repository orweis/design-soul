// usage: node shot.js <file-or-url> <out.png> <width> <height> [full]
const { chromium } = require('playwright');
(async()=>{const [u,o,w,h,f]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h}});await p.goto(u.startsWith('http')||u.startsWith('file')?u:'file://'+u);await p.waitForTimeout(1200);await p.screenshot({path:o,fullPage:!!f});await b.close();})();

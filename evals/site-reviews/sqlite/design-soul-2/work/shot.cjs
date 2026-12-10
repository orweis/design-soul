const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
const [f,w,h,out]=process.argv.slice(2);
const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file://'+require('path').resolve(f));await p.waitForTimeout(800);
await p.screenshot({path:out});await b.close();})();

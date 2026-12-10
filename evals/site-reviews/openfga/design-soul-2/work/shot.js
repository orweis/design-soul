const { chromium } = require('playwright');
(async()=>{const [url,out,w,h]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w||800,height:+h||400}});await p.goto(url);await p.waitForTimeout(800);await p.screenshot({path:out});await b.close();})();

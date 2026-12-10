const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
for (const f of ['A-open','A-mid','B-open','B-mid']){await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.screenshot({path:f+'.png'});}
await b.close()})();

const { chromium } = require('playwright');
(async()=>{const [url,out]=process.argv.slice(2);const b=await chromium.launch();
for (const [w,h,n,s] of [[1440,900,'masked-desktop',1],[390,844,'masked-mobile',2]]){const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:s});const p=await c.newPage();await p.goto(url,{waitUntil:'load'});await p.waitForTimeout(1500);await p.screenshot({path:`${out}/${n}.png`});if(n==='masked-desktop')await p.screenshot({path:`${out}/masked-desktop-full.png`,fullPage:true});await c.close();}
await b.close();})();

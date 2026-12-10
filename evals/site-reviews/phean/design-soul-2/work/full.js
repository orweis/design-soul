const { chromium } = require('playwright');
(async () => {
  const [file, out, w] = process.argv.slice(2);
  const b = await chromium.launch(); const c = await b.newContext({viewport:{width:+w||1440,height:900}}); const p = await c.newPage();
  await p.goto('file://'+file,{waitUntil:'load'}); await p.waitForTimeout(800);
  await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}scrollTo(0,0);});
  await p.waitForTimeout(800);
  await p.screenshot({path:out, fullPage:true}); await b.close();
})();

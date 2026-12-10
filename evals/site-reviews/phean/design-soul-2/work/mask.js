const { chromium } = require('playwright');
(async () => {
  const f='/home/user/design-soul/evals/site-reviews/phean/design-soul-2/readback/masked.html', o='/home/user/design-soul/evals/site-reviews/phean/design-soul-2/readback/';
  const b=await chromium.launch();
  for (const [n,vp,s] of [['desktop',{width:1440,height:900},1],['mobile',{width:390,height:844},2]]) {
    const c=await b.newContext({viewport:vp,deviceScaleFactor:s}); const p=await c.newPage(); await p.goto('file://'+f); await p.waitForTimeout(1500);
    await p.screenshot({path:o+`masked-${n}.png`});
    if(n==='desktop'){ await p.addStyleTag({content:'.tl-fig img{filter:blur(4px)}'}); await p.screenshot({path:o+'masked-desktop-full.png',fullPage:true}); }
    await c.close(); }
  await b.close();
})();

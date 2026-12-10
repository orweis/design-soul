// node shot.js <file> <outdir>  -> 1440.png, 390.png (first screen)
const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [n, vp, s] of [['1440',{width:1440,height:900},1],['390',{width:390,height:844},2]]) {
    const c = await b.newContext({viewport:vp, deviceScaleFactor:s}); const p = await c.newPage();
    await p.goto('file://'+file,{waitUntil:'load'}); await p.waitForTimeout(1500);
    await p.screenshot({path:`${out}/${n}.png`}); await c.close();
  }
  await b.close();
})();

const { chromium } = require('playwright');
(async () => {
  const file='/home/user/design-soul/evals/site-reviews/phean/after2/index.html';
  const b = await chromium.launch(); const errs=[];
  for (const [n,vp] of [['d',{width:1440,height:900}],['m',{width:390,height:844}]]) {
    const c = await b.newContext({viewport:vp}); const p = await c.newPage();
    p.on('console',m=>{if(m.type()==='error')errs.push(n+': '+m.text())}); p.on('pageerror',e=>errs.push(n+' pageerror: '+e.message));
    await p.goto('file://'+file,{waitUntil:'load'}); await p.waitForTimeout(800);
    await p.keyboard.press('1'); await p.waitForTimeout(1000); await p.screenshot({path:`state-ship-${n}.png`});
    console.log(n,'focused after ship:', await p.evaluate(()=>document.activeElement.textContent));
    await p.keyboard.press('Enter'); await p.waitForTimeout(900);
    console.log(n,'state after enter:', await p.evaluate(()=>document.querySelector('.hero').dataset.state));
    await p.click('[data-answer="hold"]'); await p.waitForTimeout(1000); await p.screenshot({path:`state-hold-${n}.png`});
    await c.close();
  }
  for (const w of [320,1920,1280]) { const c=await b.newContext({viewport:{width:w,height:w==1280?800:1080}}); const p=await c.newPage(); await p.goto('file://'+file); await p.waitForTimeout(600);
    console.log(w,'scrollWidth',await p.evaluate(()=>document.documentElement.scrollWidth));
    if(w!=320) await p.screenshot({path:`w${w}.png`}); await c.close(); }
  // reduced motion + no js
  const c=await b.newContext({viewport:{width:1440,height:900},javaScriptEnabled:false}); const p=await c.newPage(); await p.goto('file://'+file); await p.waitForTimeout(500); await p.screenshot({path:'nojs.png'}); await c.close();
  console.log('errors',errs); await b.close();
})();

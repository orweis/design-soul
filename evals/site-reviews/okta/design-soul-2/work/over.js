const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();for (const w of [320,375]){const p=await b.newPage({viewport:{width:w,height:800}});await p.goto(process.argv[2]);await p.waitForTimeout(800); await p.evaluate(()=>document.querySelector('details.menu').open=true);
const r=await p.evaluate((w)=>[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>w+1}).map(e=>e.tagName+'.'+e.className+' '+e.textContent.slice(0,20)+' '+Math.round(e.getBoundingClientRect().right)).slice(0,10),w);console.log(w,r);}
await b.close();})();

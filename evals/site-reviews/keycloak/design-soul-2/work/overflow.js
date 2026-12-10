const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:320,height:700}});
await p.goto(process.argv[2]);await p.waitForTimeout(800);
const r=await p.evaluate(()=>[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>320.5).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right)).slice(0,15));
console.log(r.join('\n'));await b.close();})();

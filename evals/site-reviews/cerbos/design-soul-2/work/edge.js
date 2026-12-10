const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:375,height:800}});await p.goto('file:///home/user/design-soul/evals/site-reviews/cerbos/after2/index.html');await p.waitForTimeout(800);
const r=await p.evaluate(()=>[...document.querySelectorAll('p,li,h2,h3,dd,dt,td,th')].filter(e=>{const x=e.getBoundingClientRect();return x.width>0&&(x.left<15||x.right>360)}).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().left)+'-'+Math.round(e.getBoundingClientRect().right)+' '+e.textContent.slice(0,40)));
console.log(r.join('\n'));
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);console.log('scrollWidth',sw);await b.close();})();

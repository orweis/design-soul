const { chromium } = require('playwright');
const U='file:///home/user/design-soul/evals/site-reviews/openfga/after2/index.html';
(async()=>{const b=await chromium.launch();
let p=await (await b.newContext({viewport:{width:1440,height:900},javaScriptEnabled:false})).newPage();await p.goto(U);await p.waitForTimeout(800);await p.screenshot({path:'nojs-1440.png'});
for (const w of [320,375,390,1280,1920]){const c=await b.newContext({viewport:{width:w,height:800}});const q=await c.newPage();const errs=[];q.on('pageerror',e=>errs.push(e.message));q.on('console',m=>{if(m.type()==='error')errs.push(m.text())});await q.goto(U);await q.waitForTimeout(1500);
const o=await q.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,btn:document.querySelector('.btn-p').getBoundingClientRect().bottom}));console.log(w,JSON.stringify(o),errs.join('|'));if(w===1280||w===1920)await q.screenshot({path:'w'+w+'.png'});await c.close();}
// keyboard
const c=await b.newContext({viewport:{width:1440,height:900}});const q=await c.newPage();await q.goto(U);await q.waitForTimeout(800);const seq=[];
for(let i=0;i<14;i++){await q.keyboard.press('Tab');seq.push(await q.evaluate(()=>{const a=document.activeElement;const cs=getComputedStyle(a);return (a.textContent||a.getAttribute('aria-label')||a.tagName).trim().slice(0,30)+(cs.outlineStyle!=='none'?' [ring]':' [NO RING]')}));}
console.log(seq.join(' / '));
// reduced motion + 200% text
const r=await (await b.newContext({viewport:{width:1440,height:900},reducedMotion:'reduce'})).newPage();await r.goto(U);await r.waitForTimeout(500);console.log('reduce pause:',await r.evaluate(()=>document.getElementById('pause').textContent+' disabled='+document.getElementById('pause').disabled));
await r.evaluate(()=>document.documentElement.style.fontSize='200%');await r.waitForTimeout(300);console.log('200%',await r.evaluate(()=>document.documentElement.scrollWidth));await r.screenshot({path:'text200.png'});
await b.close();})();

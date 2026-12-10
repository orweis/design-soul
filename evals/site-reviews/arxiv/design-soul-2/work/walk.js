const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const f='file:///home/user/design-soul/evals/site-reviews/arxiv/';
for (const w of [320,390,1280,1440]){const p=await b.newPage({viewport:{width:w,height:800}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(f+'after2/index.html');const r=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,links:document.querySelectorAll('a[href]').length,h1:document.querySelector('h1').getBoundingClientRect().bottom,tile8:document.querySelectorAll('.tiles li')[7].getBoundingClientRect().bottom}));console.log(w,JSON.stringify(r),errs.join('|'));await p.close();}
const p=await b.newPage();await p.goto(f+'after/index.html');console.log('round1 links',await p.evaluate(()=>document.querySelectorAll('a[href]').length));
const q=await b.newPage({viewport:{width:1280,height:800}});await q.goto(f+'after2/index.html');
for(let i=0;i<6;i++){await q.keyboard.press('Tab');console.log(await q.evaluate(()=>{const a=document.activeElement;const s=getComputedStyle(a);return a.tagName+' '+(a.textContent||a.placeholder||'').trim().slice(0,30)+' outline:'+s.outlineStyle+' '+s.outlineColor}))}
await q.emulateMedia({reducedMotion:'reduce'});
await b.close();})();

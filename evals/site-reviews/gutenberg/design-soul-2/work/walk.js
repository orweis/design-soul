const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch(); const url='file:///home/user/design-soul/evals/site-reviews/gutenberg/after2/index.html';
 for (const w of [320,390,1280]){ const p=await b.newPage({viewport:{width:w,height:800}}); await p.goto(url); await p.waitForTimeout(500);
  const r=await p.evaluate(()=>({sw:document.documentElement.scrollWidth, inp:document.querySelector('#q').getBoundingClientRect().bottom, last:document.querySelector('.book.last').getBoundingClientRect().bottom}));
  console.log(w,JSON.stringify(r)); await p.close();}
 const p=await b.newPage({viewport:{width:1440,height:900}}); const errs=[]; p.on('console',m=>{if(m.type()==='error')errs.push(m.text())}); p.on('pageerror',e=>errs.push(e.message));
 await p.goto(url); const stops=[];
 for(let i=0;i<16;i++){await p.keyboard.press('Tab'); stops.push(await p.evaluate(()=>{const e=document.activeElement; const cs=getComputedStyle(e); return (e.textContent||e.placeholder||e.getAttribute('aria-label')||'').trim().slice(0,25)+'|'+cs.outlineStyle+cs.outlineWidth}));}
 console.log(stops.join('\n'));
 await p.focus('#q'); await p.keyboard.type('Pride and Prejudice'); 
 const [req]=await Promise.all([p.waitForRequest(r=>r.url().includes('search'),{timeout:5000}).catch(()=>null), p.keyboard.press('Enter')]);
 console.log('submit:', req&&req.url()); console.log('errors:',errs);
 // images blocked
 const q=await b.newPage({viewport:{width:390,height:800}}); await q.route('**/*.{webp,jpg}',r=>r.abort()); await q.goto(url); await q.waitForTimeout(400); await q.screenshot({path:'noimg-390.png'});
 const rm=await b.newPage({viewport:{width:1440,height:900},reducedMotion:'reduce'}); await rm.goto(url); await rm.hover('.book.last a'); console.log('rm transform', await rm.evaluate(()=>getComputedStyle(document.querySelector('.book.last img')).transform));
 await b.close();})();

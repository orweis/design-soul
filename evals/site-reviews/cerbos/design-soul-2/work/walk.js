const { chromium } = require('playwright');
const U='file:///home/user/design-soul/evals/site-reviews/cerbos/after2/index.html';
(async()=>{const b=await chromium.launch();const out=[];
// console + failed requests
let p=await b.newPage({viewport:{width:1440,height:900}});const errs=[];p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('requestfailed',r=>errs.push('failed '+r.url()));
await p.goto(U);await p.waitForTimeout(1500);out.push('console/failed: '+JSON.stringify(errs));
// keyboard walk
let stops=[],noFocus=0;for(let i=0;i<140;i++){await p.keyboard.press('Tab');const f=await p.evaluate(()=>{const e=document.activeElement;if(!e||e===document.body)return null;const cs=getComputedStyle(e);const r=e.getBoundingClientRect();return {t:(e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,30),o:cs.outlineStyle+' '+cs.outlineWidth,h:Math.round(r.height),w:Math.round(r.width)}});if(!f)break;stops.push(f);if(f.o.startsWith('none'))noFocus++;}
out.push('tab stops: '+stops.length+', without outline: '+noFocus+', first 8: '+stops.slice(0,8).map(s=>s.t).join(' | '));
const small=stops.filter(s=>s.h<24).map(s=>s.t+' '+s.w+'x'+s.h);out.push('targets under 24px tall: '+small.length+' '+small.slice(0,8).join('; '));
await p.close();
// reduced motion
p=await b.newPage({viewport:{width:1440,height:900},reducedMotion:'reduce'});await p.goto(U);await p.waitForTimeout(800);
out.push('reduced motion train animation: '+await p.evaluate(()=>getComputedStyle(document.querySelector('.train')).animationName));
await p.screenshot({path:'walk-reduced.png'});await p.close();
// widths
for(const w of [320,390]){p=await b.newPage({viewport:{width:w,height:800}});await p.goto(U);await p.waitForTimeout(500);out.push(w+' scrollWidth '+await p.evaluate(()=>document.documentElement.scrollWidth));
 await p.click('.menu summary');await p.waitForTimeout(200);if(w===390)await p.screenshot({path:'walk-menu-390.png'});await p.close();}
// images blocked
const ctx=await b.newContext({viewport:{width:1440,height:900}});await ctx.route(/\.(webp|png|svg)$/,r=>r.abort());p=await ctx.newPage();await p.goto(U);await p.waitForTimeout(800);await p.screenshot({path:'walk-noimg.png'});await ctx.close();
// 200% text
p=await b.newPage({viewport:{width:1440,height:900}});await p.goto(U);await p.addStyleTag({content:'html{font-size:200%}'});await p.waitForTimeout(500);out.push('200% scrollWidth '+await p.evaluate(()=>document.documentElement.scrollWidth));await p.screenshot({path:'walk-200.png'});await p.close();
// no JS
const c2=await b.newContext({javaScriptEnabled:false,viewport:{width:1440,height:900}});p=await c2.newPage();await p.goto(U);out.push('no-JS h1: '+await p.textContent('h1'));await c2.close();
console.log(out.join('\n'));require('fs').writeFileSync('walk.txt',out.join('\n'));await b.close();})();

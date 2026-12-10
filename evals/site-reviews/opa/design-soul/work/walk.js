const { chromium } = require('playwright');
const URL='file:///home/user/design-soul/evals/site-reviews/opa/after/index.html';
(async()=>{const b=await chromium.launch();const out=[];
// console + failed requests
let p=await b.newPage({viewport:{width:1440,height:900}});const errs=[];p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('requestfailed',r=>errs.push('failed '+r.url()));
await p.goto(URL);await p.waitForTimeout(1500);out.push('console/failed: '+JSON.stringify(errs));
// keyboard walk
const seq=[];for(let i=0;i<14;i++){await p.keyboard.press('Tab');seq.push(await p.evaluate(()=>{const e=document.activeElement;const cs=getComputedStyle(e);return (e.tagName+' '+(e.textContent||'').trim().slice(0,30)+' outline='+cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor)}))}
out.push('tab order:\n  '+seq.join('\n  '));
// skip link + menu by keyboard
await p.screenshot({path:'/home/user/design-soul/evals/site-reviews/opa/design-soul/work/walk-focus.png'});
// banner close
await p.click('.banner-close');out.push('banner hidden after close: '+await p.evaluate(()=>document.getElementById('banner').hidden));
// details open
await p.focus('.band-work summary');await p.keyboard.press('Enter');out.push('band details open via Enter: '+await p.evaluate(()=>document.querySelector('.band-work').open));
// links
const links=await p.evaluate(()=>[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')));out.push('links: '+links.length+' empty/#: '+links.filter(h=>!h||h==='#').length);
await p.close();
// 320 overflow + 390
for(const w of [320,390]){p=await b.newPage({viewport:{width:w,height:800}});await p.goto(URL);await p.waitForTimeout(800);
 out.push(w+'px scrollWidth '+await p.evaluate(()=>document.documentElement.scrollWidth));
 if(w===390){await p.click('.nav-mobile summary');out.push('mobile menu open: '+await p.evaluate(()=>document.querySelector('.nav-mobile').open));
  const small=await p.evaluate(()=>[...document.querySelectorAll('a,button,summary')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height<24}).map(e=>e.textContent.trim().slice(0,25)));out.push('tap targets under 24px tall at 390: '+JSON.stringify(small));}
 await p.close();}
// 200% text
p=await b.newPage({viewport:{width:1280,height:800}});await p.goto(URL);await p.addStyleTag({content:'html{font-size:200%}'});await p.waitForTimeout(500);
out.push('200% text scrollWidth '+await p.evaluate(()=>document.documentElement.scrollWidth));await p.screenshot({path:'/home/user/design-soul/evals/site-reviews/opa/design-soul/work/walk-200.png'});await p.close();
// images blocked
const ctx=await b.newContext({viewport:{width:1440,height:900}});await ctx.route(/\.(png|svg)$/,r=>r.abort());p=await ctx.newPage();await p.goto(URL);await p.waitForTimeout(800);
await p.screenshot({path:'/home/user/design-soul/evals/site-reviews/opa/design-soul/work/walk-noimg.png'});await ctx.close();
// reduced motion
const c2=await b.newContext({reducedMotion:'reduce'});p=await c2.newPage();await p.goto(URL);out.push('reduced motion: btn transition '+await p.evaluate(()=>getComputedStyle(document.querySelector('.btn')).transitionDuration));await c2.close();
// no JS
const c3=await b.newContext({javaScriptEnabled:false});p=await c3.newPage();await p.goto(URL);out.push('no-JS: h1 visible '+await p.evaluate(()=>!!document.querySelector('h1').getBoundingClientRect().height)+', close button hidden '+await p.evaluate(()=>document.querySelector('.banner-close').hidden));await c3.close();
console.log(out.join('\n'));await b.close();})();

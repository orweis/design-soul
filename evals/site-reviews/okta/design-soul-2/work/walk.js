const { chromium } = require('playwright');
const url='file:///home/user/design-soul/evals/site-reviews/okta/after2/index.html';
(async()=>{const b=await chromium.launch();
// keyboard at 1440
let p=await b.newPage({viewport:{width:1440,height:900}});await p.goto(url);await p.waitForTimeout(800);
const seq=[];for(let i=0;i<16;i++){await p.keyboard.press('Tab');seq.push(await p.evaluate(()=>{const e=document.activeElement;const cs=getComputedStyle(e);return (e.textContent||e.alt||'').trim().slice(0,28)+' |outline '+cs.outlineStyle+' '+cs.outlineWidth}));}
console.log('TAB 1440:\n'+seq.join('\n'));
await p.close();
// 320 scroll, 390 menu
for (const w of [320,390]){p=await b.newPage({viewport:{width:w,height:800}});await p.goto(url);await p.waitForTimeout(500);
console.log(w,'scrollWidth',await p.evaluate(()=>document.documentElement.scrollWidth));
await p.click('summary');await p.waitForTimeout(200);console.log(w,'menu items visible',await p.locator('.menu li').count(), await p.locator('.menu a[href="https://www.okta.com/free-trial/"]').isVisible());
if(w===390)await p.screenshot({path:'walk-390-menu.png'});await p.close();}
// images blocked
const c=await b.newContext({viewport:{width:1440,height:900}});await c.route(/\.(webp|png|jpg|svg)$/,r=>r.abort());p=await c.newPage();await p.goto(url);await p.waitForTimeout(800);await p.screenshot({path:'walk-noimg.png'});await c.close();
// reduced motion + 200% text
const c2=await b.newContext({viewport:{width:720,height:900},reducedMotion:'reduce'});p=await c2.newPage();await p.goto(url);await p.evaluate(()=>document.documentElement.style.fontSize='200%');await p.waitForTimeout(500);console.log('720@200% scrollWidth',await p.evaluate(()=>document.documentElement.scrollWidth), 'anim',await p.evaluate(()=>getComputedStyle(document.querySelector('.unlit')).animationName));await p.screenshot({path:'walk-200.png'});
const errs=[];p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});await p.reload();await p.waitForTimeout(500);console.log('console errors',errs);
await b.close();})();

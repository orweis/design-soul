const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();
for (const u of ['file://'+process.cwd()+'/replica.html','file:///home/user/design-soul/evals/site-reviews/hackernews/after2/index.html']){
const c=await br.newContext({viewport:{width:390,height:844}});const p=await c.newPage();await p.goto(u);
console.log(await p.evaluate(()=>{const t=document.querySelectorAll('.titleline')[2];const sb=t.querySelector('.sitebit');const cs=getComputedStyle(sb);const ct=getComputedStyle(t);const sub=document.querySelectorAll('.subtext')[2];
return JSON.stringify({tl:t.getBoundingClientRect().toJSON(),cell:t.parentElement.getBoundingClientRect().toJSON(),sbf:cs.fontSize,sblh:cs.lineHeight,tlf:ct.fontSize,tllh:ct.lineHeight,sub:sub.getBoundingClientRect().toJSON(),subf:getComputedStyle(sub).fontSize,sublh:getComputedStyle(sub).lineHeight})}));await c.close()}
await br.close();})();

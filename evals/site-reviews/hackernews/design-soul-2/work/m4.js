const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();
for (const u of ['file://'+process.cwd()+'/replica.html','file:///home/user/design-soul/evals/site-reviews/hackernews/after2/index.html']){
const c=await br.newContext({viewport:{width:390,height:844}});const p=await c.newPage();await p.goto(u);
console.log(await p.evaluate(()=>{const t=document.querySelectorAll('.titleline')[2];const out=[];for(const el of [t,t.querySelector('a'),t.querySelector('.sitebit'),t.querySelector('.sitebit a')])out.push([...el.getClientRects()].map(r=>[r.x|0,Math.round(r.y*10)/10,r.width|0,Math.round(r.height*10)/10]));const cell=t.parentElement;return JSON.stringify({out,cell:cell.getBoundingClientRect().height,va:getComputedStyle(cell).verticalAlign,tag:cell.tagName})}));await c.close()}
await br.close();})();

const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();const r={};
for (const [n,u,s] of [['ref','file://'+process.cwd()+'/replica.html','.athing'],['new','file:///home/user/design-soul/evals/site-reviews/hackernews/after2/index.html','.story']]){
const c=await br.newContext({viewport:{width:390,height:844}});const p=await c.newPage();await p.goto(u);
r[n]=await p.evaluate(s=>[...document.querySelectorAll(s)].slice(0,30).map(e=>{const t=e.querySelector('.titleline a').getBoundingClientRect(),a=e.querySelector('.votearrow').getBoundingClientRect(),k=e.querySelector('.rank').getBoundingClientRect();const sub=(e.tagName=='TR'?e.nextElementSibling.querySelector('.subtext'):e.querySelector('.subtext')).getBoundingClientRect();return [k.y,a.y,t.y,t.height,sub.y].map(x=>Math.round(x*10)/10)}),s);}
console.log(JSON.stringify(r));await br.close();})();

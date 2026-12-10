const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto('file:///home/user/design-soul/evals/site-reviews/opa/after/index.html');await p.waitForTimeout(1500);
const y0=+process.argv[2];
const r=await p.evaluate((y0)=>{const out={};const tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while((n=tw.nextNode())){const e=n.parentElement;const s=getComputedStyle(e);if(s.display==='none')continue;const rc=e.getBoundingClientRect();if(rc.width<=1||rc.height<=1)continue;const t=n.textContent.trim();if(!t)continue;const c=t.split(/\s+/).filter(w=>/[A-Za-z]{2,}/.test(w)).length;const top=rc.top+scrollY,bot=rc.bottom+scrollY;const ov=Math.max(0,Math.min(bot,y0+900)-Math.max(top,y0));const w=c*Math.min(1,ov/Math.max(1,bot-top));if(w>0){const k=(e.closest('section,header,footer,div.banner')||{}).className||'?';out[k]=(out[k]||0)+w;}}return out;},y0);
console.log(r);await b.close();})();

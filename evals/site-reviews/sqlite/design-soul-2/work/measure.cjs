const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(2500);
const r=await p.evaluate(()=>{const h=document.querySelector('.field h1');const cs=getComputedStyle(h);
const s=[...h.querySelectorAll('span')].map(x=>{x.style.whiteSpace='nowrap';x.style.display='inline-block';const w=x.getBoundingClientRect().width;return w});
return {fs:cs.fontSize,fam:cs.fontFamily,avail:h.clientWidth,spans:s,ratio:s.map(w=>w/parseFloat(cs.fontSize))}});
console.log(JSON.stringify(r));await b.close();})();

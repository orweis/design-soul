const { chromium } = require('playwright');
(async()=>{const [url,out,w,h]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto(url,{waitUntil:'load'});await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,80))}window.scrollTo(0,0)});await p.waitForTimeout(800);
await p.screenshot({path:out,fullPage:true});
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);console.log('scrollWidth',sw);await b.close();})();

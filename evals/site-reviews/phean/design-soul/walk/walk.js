const { chromium } = require('playwright');
const F='file:///home/user/design-soul/evals/site-reviews/phean/after/index.html';
const OUT='/home/user/design-soul/evals/site-reviews/phean/design-soul/walk';
(async()=>{const b=await chromium.launch(); const log=[];
 // phone, touch
 let ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});
 let p=await ctx.newPage(); const errs=[]; p.on('console',m=>{if(m.type()==='error')errs.push(m.text())}); p.on('pageerror',e=>errs.push(e.message)); p.on('requestfailed',r=>errs.push('failed '+r.url()));
 await p.goto(F); await p.waitForTimeout(1500);
 await p.tap('.opt[data-key="2"]'); await p.waitForTimeout(300);
 log.push('phone tap 2 -> '+await p.textContent('#outcome'));
 await p.screenshot({path:OUT+'/phone-picked.png'});
 await p.waitForTimeout(2600); log.push('phone next q -> '+await p.textContent('.req-q'));
 await p.tap('.opt[data-key="1"]'); await p.waitForTimeout(2800);
 log.push('phone after 2nd -> '+(await p.textContent('#call')).replace(/\s+/g,' ').trim());
 await p.screenshot({path:OUT+'/phone-clear.png'});
 const tgt=await p.$$eval('a,button',els=>els.filter(e=>e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [e.textContent.trim().slice(0,30),Math.round(r.width),Math.round(r.height)]}).filter(x=>x[2]<44||x[1]<24));
 log.push('phone small targets: '+JSON.stringify(tgt));
 log.push('phone console: '+JSON.stringify(errs)); await ctx.close();
 // desktop keyboard
 ctx=await b.newContext({viewport:{width:1440,height:900}}); p=await ctx.newPage(); const e2=[]; p.on('pageerror',e=>e2.push(e.message));
 await p.goto(F); await p.waitForTimeout(1200);
 const order=[]; for(let i=0;i<14;i++){await p.keyboard.press('Tab'); order.push(await p.evaluate(()=>{const a=document.activeElement; const cs=getComputedStyle(a); return (a.textContent||a.getAttribute('aria-label')||a.tagName).trim().slice(0,28)+(cs.outlineStyle==='none'?' [NO RING]':'')}));}
 log.push('tab order: '+order.join(' | '));
 await p.evaluate(()=>document.activeElement.blur()); await p.keyboard.press('2'); await p.waitForTimeout(200); log.push('key 2 -> '+await p.textContent('#outcome'));
 await p.waitForTimeout(2600); await p.keyboard.press('2'); await p.waitForTimeout(2800); log.push('key 2 again -> '+(await p.textContent('#call')).replace(/\s+/g,' ').trim().slice(0,120));
 await p.screenshot({path:OUT+'/desktop-clear.png'});
 log.push('desktop errors: '+JSON.stringify(e2)); await ctx.close();
 // reduced motion
 ctx=await b.newContext({viewport:{width:1440,height:900},reducedMotion:'reduce'}); p=await ctx.newPage(); await p.goto(F); await p.waitForTimeout(800);
 await p.click('.opt[data-key="3"]'); await p.waitForTimeout(1700); log.push('reduced motion next q -> '+await p.textContent('.req-q')); await ctx.close();
 // 320 overflow, images blocked, 200% text
 ctx=await b.newContext({viewport:{width:320,height:700}}); p=await ctx.newPage(); await p.route(/\.(webp|svg)$/,r=>r.abort()); await p.goto(F); await p.waitForTimeout(1000);
 log.push('320 scrollWidth: '+await p.evaluate(()=>document.documentElement.scrollWidth));
 await p.screenshot({path:OUT+'/320-noimg.png',fullPage:false});
 await p.evaluate(()=>document.documentElement.style.fontSize='200%'); await p.waitForTimeout(300);
 log.push('320 at 200% text scrollWidth: '+await p.evaluate(()=>document.documentElement.scrollWidth));
 const wide=await p.evaluate(()=>[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>322 && !e.closest('.scroll,pre,.cmd')).slice(0,6).map(e=>e.tagName+'.'+e.className+':'+(e.textContent||'').trim().slice(0,30)));
 log.push('320@200% elements past edge: '+JSON.stringify(wide));
 await p.screenshot({path:OUT+'/320-200pct.png'});
 // long label
 await p.evaluate(()=>{document.documentElement.style.fontSize='';document.querySelector('.opt[data-key="1"]').lastChild.textContent='Meet the spring release, our biggest update to the dashboard and the mobile app this year';});
 log.push('long label scrollWidth: '+await p.evaluate(()=>document.documentElement.scrollWidth));
 await ctx.close();
 console.log(log.join('\n')); await b.close();})();

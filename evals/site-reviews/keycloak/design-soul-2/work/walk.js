const { chromium } = require('playwright');
const url = process.argv[2];
(async()=>{
 const b=await chromium.launch(); const out=[];
 // keyboard at desktop
 let ctx=await b.newContext({viewport:{width:1280,height:800}}); let p=await ctx.newPage();
 const errs=[]; p.on('console',m=>{if(m.type()==='error')errs.push(m.text())}); p.on('pageerror',e=>errs.push(e.message)); p.on('requestfailed',r=>errs.push('failed '+r.url()));
 await p.goto(url); await p.waitForTimeout(1500);
 const stops=[];
 for(let i=0;i<45;i++){ await p.keyboard.press('Tab'); const f=await p.evaluate(()=>{const e=document.activeElement; if(!e||e===document.body) return null; const cs=getComputedStyle(e); const r=e.getBoundingClientRect(); return {t:e.tagName, txt:(e.textContent||e.getAttribute('alt')||'').trim().slice(0,30), outline:cs.outlineStyle+' '+cs.outlineWidth, h:Math.round(r.height), w:Math.round(r.width)}}); if(f) stops.push(f); }
 out.push('stops: '+stops.length); stops.forEach(s=>out.push(JSON.stringify(s)));
 out.push('errors: '+JSON.stringify(errs));
 // clipboard copy button visible?
 out.push('copy visible: '+await p.isVisible('.copy'));
 await ctx.close();
 for (const w of [320,390]) { ctx=await b.newContext({viewport:{width:w,height:740}}); p=await ctx.newPage(); await p.goto(url); await p.waitForTimeout(800);
   const sw=await p.evaluate(()=>document.documentElement.scrollWidth); 
   const small=await p.evaluate(()=>[...document.querySelectorAll('a,button')].filter(e=>{const r=e.getBoundingClientRect(); return r.width>0 && (r.height<24||r.width<24)}).map(e=>e.textContent.trim().slice(0,25)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height)));
   const fold=await p.evaluate(()=>{const a=document.querySelector('.actions').getBoundingClientRect(); return Math.round(a.bottom)});
   out.push(`w${w}: scrollWidth ${sw}; actions bottom ${fold}; small targets ${JSON.stringify(small)}`); await ctx.close(); }
 // reduced motion + blocked hero image
 ctx=await b.newContext({viewport:{width:1440,height:900},reducedMotion:'reduce'}); p=await ctx.newPage();
 await p.route(/land-.*\.webp/, r=>r.abort()); await p.goto(url); await p.waitForTimeout(600);
 out.push('reduced motion rise anim: '+await p.evaluate(()=>getComputedStyle(document.querySelector('.rise')).animationDuration));
 await p.screenshot({path:process.argv[3]+'-noimg.png'}); await ctx.close();
 // no JS
 ctx=await b.newContext({viewport:{width:1440,height:900},javaScriptEnabled:false}); p=await ctx.newPage(); await p.goto(url); await p.waitForTimeout(600);
 out.push('noJS: copy hidden='+!(await p.isVisible('.copy'))+'; h1 visible='+await p.isVisible('h1')); await ctx.close();
 // 200% text: emulate by root font-size
 ctx=await b.newContext({viewport:{width:390,height:844}}); p=await ctx.newPage(); await p.goto(url); await p.addStyleTag({content:'html{font-size:200%}'}); await p.waitForTimeout(500);
 out.push('200% text at 390: scrollWidth '+await p.evaluate(()=>document.documentElement.scrollWidth)); await p.screenshot({path:process.argv[3]+'-200.png'}); await ctx.close();
 await b.close(); console.log(out.join('\n'));
})();

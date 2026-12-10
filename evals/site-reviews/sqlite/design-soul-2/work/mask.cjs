const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [n,vp,dsf] of [['desktop',{width:1440,height:900},1],['mobile',{width:390,height:844},2]]){
 const p=await b.newPage({viewport:vp,deviceScaleFactor:dsf});
 await p.goto('file://'+process.argv[2]);await p.waitForTimeout(2000);
 await p.evaluate(()=>{
  document.title='[name] Home Page';
  const re=/sqlite3?/gi;
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let x;const ns=[];while(x=w.nextNode())ns.push(x);
  ns.forEach(t=>{t.nodeValue=t.nodeValue.replace(re,'[name]')});
  document.querySelectorAll('input').forEach(i=>i.value=i.value.replace(re,'[name]'));
  document.querySelectorAll('[aria-label],[alt]').forEach(e=>{['aria-label','alt'].forEach(a=>{if(e.getAttribute(a))e.setAttribute(a,e.getAttribute(a).replace(re,'[name]'))})});
  const lg=document.querySelector('.logo img');const d=document.createElement('div');d.textContent='[logo]';
  d.style.cssText='width:178px;height:80px;border:2px dashed #888;display:flex;align-items:center;justify-content:center;font:16px Verdana;color:#555';lg.replaceWith(d);
  document.querySelectorAll('.bytes i').forEach(i=>i.textContent='?');
  document.querySelectorAll('.bytes b').forEach(i=>i.textContent='??');
 });
 await p.screenshot({path:process.argv[3]+'/masked-'+n+'.png'});
 if(n==='desktop'){await p.screenshot({path:process.argv[3]+'/masked-desktop-full.png',fullPage:true});}
 await p.close();}
await b.close();})();

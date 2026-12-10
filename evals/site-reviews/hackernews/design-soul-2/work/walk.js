const { chromium } = require('playwright');
const U='file:///home/user/design-soul/evals/site-reviews/hackernews/after2/index.html';
const R='/home/user/design-soul/evals/site-reviews/hackernews/design-soul-2/review/';
(async()=>{const br=await chromium.launch();const log=[];const L=(...a)=>{log.push(a.join(' '));console.log(...a)};
for (const w of [320,360,390,751,800,1280,1440]){const c=await br.newContext({viewport:{width:w,height:800}});const p=await c.newPage();await p.goto(U);L('width',w,'scrollWidth',await p.evaluate(()=>document.documentElement.scrollWidth));await c.close();}
// hit areas
for (const [w,touch] of [[390,true],[1440,false]]){const c=await br.newContext({viewport:{width:w,height:900},hasTouch:touch});const p=await c.newPage();await p.goto(U);
 const res=await p.evaluate(()=>{const out=[];document.querySelectorAll('.story').forEach((s,i)=>{if(i>5)return;const v=s.querySelector('.vote');const a=s.querySelector('.votearrow').getBoundingClientRect();const cx=a.x+a.width/2,cy=a.y+a.height/2;let hit=0,tot=0;for(let dx=-12;dx<=11;dx+=1)for(let dy=-12;dy<=11;dy+=1){if(dx+cx<0)continue;tot++;const e=document.elementFromPoint(cx+dx,cy+dy);if(e&&e.closest('.vote')===v)hit++;}
 const t=s.querySelector('.storylink').getBoundingClientRect();const e2=document.elementFromPoint(t.x+1,t.y+t.height/2);const n=s.nextElementSibling;let steal=false;if(n){const nv=n.querySelector('.vote');const na=n.querySelector('.votearrow').getBoundingClientRect();const e3=document.elementFromPoint(na.x+5,na.y-12);steal=e3&&e3.closest('.vote')===v;}
 const vb=v.getBoundingClientRect();out.push({i:i+1,hit,tot,titleFirstPx:e2&&e2.closest('.storylink')?'title':'OTHER:'+e2?.className,stealsNext:steal})});return out});
 L('hit',w,JSON.stringify(res));
 // measured hit box
 const hb=await p.evaluate(()=>{const v=document.querySelector('.vote');const cs=getComputedStyle(v,'::before');const b=v.getBoundingClientRect();return [cs.width,cs.height,b.x,b.y]});L('hitbox',w,JSON.stringify(hb));
 await c.close();}
// hover + focus visuals, keyboard order
{const c=await br.newContext({viewport:{width:1440,height:300},deviceScaleFactor:2});const p=await c.newPage();await p.goto(U);
 await p.hover('#up_50826306');await p.screenshot({path:R+'walk-hover-triangle.png',clip:{x:110,y:30,width:420,height:70}});
 await p.mouse.move(800,250);
 const order=[];for(let i=0;i<14;i++){await p.keyboard.press('Tab');order.push(await p.evaluate(()=>{const a=document.activeElement;return (a.getAttribute('aria-label')||a.textContent||a.className).trim().slice(0,40)}));}
 L('tab order',JSON.stringify(order));
 await c.close();
 const c2=await br.newContext({viewport:{width:1440,height:300},deviceScaleFactor:2});const p2=await c2.newPage();await p2.goto(U);
 for(let i=0;i<12;i++)await p2.keyboard.press('Tab');
 L('focused', await p2.evaluate(()=>document.activeElement.id||document.activeElement.textContent));
 await p2.screenshot({path:R+'walk-focus-vote.png',clip:{x:110,y:30,width:420,height:70}});
 await p2.keyboard.press('Tab');await p2.screenshot({path:R+'walk-focus-title.png',clip:{x:110,y:30,width:420,height:70}});
 // skip link
 const p3=await c2.newPage();await p3.goto(U);await p3.keyboard.press('Tab');await p3.screenshot({path:R+'walk-focus-skip.png',clip:{x:0,y:0,width:600,height:80}});await p3.keyboard.press('Enter');await p3.keyboard.press('Tab');L('after skip', await p3.evaluate(()=>document.activeElement.getAttribute('aria-label')));
 await c2.close();}
// dark, reduced motion, zoom, print, console, blocked images
for (const [n,opt,vp,dpr] of [['dark-1440',{colorScheme:'dark'},{width:1440,height:900},1],['dark-390',{colorScheme:'dark'},{width:390,height:844},2],['zoom200',{},{width:640,height:400},2],['reduced',{reducedMotion:'reduce'},{width:1440,height:900},1]]){
 const c=await br.newContext({viewport:vp,deviceScaleFactor:dpr,...opt});const p=await c.newPage();const errs=[];p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('requestfailed',r=>errs.push('failed '+r.url()));
 await p.route('**/assets/**',r=>n==='zoom200'?r.abort():r.continue());
 await p.goto(U);await p.screenshot({path:R+'walk-'+n+'.png'});
 L(n,'errors',JSON.stringify(errs),'animations',await p.evaluate(()=>document.getAnimations().length),'sw',await p.evaluate(()=>document.documentElement.scrollWidth));
 if(n==='dark-1440'){L('dark colours',await p.evaluate(()=>{const g=e=>getComputedStyle(document.querySelector(e)).color;return [g('.subtext'),g('.storylink'),getComputedStyle(document.querySelector('.votearrow')).backgroundColor].join(' ')}));}
 await c.close();}
{const c=await br.newContext({viewport:{width:1000,height:1200}});const p=await c.newPage();await p.goto(U);await p.emulateMedia({media:'print'});await p.screenshot({path:R+'walk-print.png'});await c.close();}
// longest label at 320
{const c=await br.newContext({viewport:{width:320,height:700}});const p=await c.newPage();await p.goto(U);await p.evaluate(()=>{document.querySelector('.subtext a').textContent='averyveryverylongusernamewithoutanybreaks_2026';document.querySelector('.storylink').textContent='Supercalifragilisticexpialidocious-unbroken-title-segment-that-goes-on-and-on and then words'});L('long label 320 sw',await p.evaluate(()=>document.documentElement.scrollWidth));await p.screenshot({path:R+'walk-longlabel-320.png'});await c.close();}
// links
{const c=await br.newContext();const p=await c.newPage();await p.goto(U);const l=await p.evaluate(()=>{const h=[...document.querySelectorAll('a[href]')].map(a=>a.href);return {n:h.length,bad:h.filter(x=>!/^(https:|mailto:|file:.*#stories$)/.test(x)),hn:h.filter(x=>x.startsWith('https://news.ycombinator.com')).length,form:document.querySelector('form').action}});L('links',JSON.stringify(l));await c.close();}
require('fs').writeFileSync(R+'walk-log.txt',log.join('\n')+'\n');await br.close();})();

const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
const url='file://'+process.argv[2];
for (const vp of [{width:1280,height:800},{width:390,height:844},{width:320,height:700}]){
 const p=await b.newPage({viewport:vp}); const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.goto(url);await p.waitForTimeout(1500);
 const r=await p.evaluate(()=>{const q=s=>document.querySelector(s).getBoundingClientRect();return {sw:document.documentElement.scrollWidth,h1:q('.field h1').bottom,dl:q('.release .button').bottom,idx:q('.common').top}});
 console.log(JSON.stringify(vp),JSON.stringify(r));
 if(vp.width===1280){await p.fill('#shell-sql','select sqlite_version();');await p.click('#shell-run');await p.waitForTimeout(6000);console.log('out:',await p.textContent('#shell-out'));
  await p.fill('#shell-sql','select * from nope;');await p.click('#shell-run');await p.waitForTimeout(800);console.log('err:',await p.textContent('#shell-out'));
  await p.screenshot({path:process.argv[3]});
  // keyboard
  await p.goto(url);await p.waitForTimeout(800);const seq=[];for(let i=0;i<14;i++){await p.keyboard.press('Tab');seq.push(await p.evaluate(()=>{const a=document.activeElement;const o=getComputedStyle(a).outlineStyle;return (a.textContent||a.id||a.tagName).trim().slice(0,22)+'['+o+']'}))}console.log(seq.join(' | '));}
 console.log('errors',errs);await p.close();}
await b.close();})();

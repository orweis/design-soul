const { chromium } = require('playwright');
(async()=>{const [a,b]=process.argv.slice(2);const br=await chromium.launch();
for (const [w,h,dpr] of [[1440,900,1],[390,844,2]]){
 const out={};
 for (const [name,url,sel] of [['ref',a,{rank:'.athing .rank',arrow:'.votearrow',title:'.titleline > a',sub:'td.subtext'}],['new',b,{rank:'.story .rank',arrow:'.votearrow',title:'.titleline > a',sub:'.subtext'}]]){
  const c=await br.newContext({viewport:{width:w,height:h},deviceScaleFactor:dpr});const p=await c.newPage();await p.goto(url);
  out[name]=await p.evaluate(sel=>{const r={};for(const k in sel){r[k]=[...document.querySelectorAll(sel[k])].map(e=>{const b=e.getBoundingClientRect();return [Math.round(b.x*10)/10,Math.round(b.y*10)/10,Math.round(b.width),Math.round(b.height)]})}
   const more=document.querySelector('.morelink, .more a');const mb=more.getBoundingClientRect();r.more=[mb.x,mb.y];r.bar=document.querySelector('.bar, #hnmain td')?.getBoundingClientRect().height;r.sw=document.documentElement.scrollWidth;return r},sel);
  await c.close();}
 let maxd=0,where='';for(const k of ['rank','arrow','title','sub'])out.ref[k].forEach((v,i)=>{const n=out.new[k][i];for(let j=0;j<2;j++){const d=Math.abs(v[j]-n[j]);if(d>maxd){maxd=d;where=`${k}#${i+1}[${j}] ref=${v} new=${n}`}}});
 console.log(w,'max delta',maxd,where,'| more ref',out.ref.more,'new',out.new.more,'| bar',out.ref.bar,out.new.bar,'| sw',out.new.sw);
}
await br.close();})();

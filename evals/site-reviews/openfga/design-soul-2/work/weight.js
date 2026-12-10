const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});let t={};p.on('response',async r=>{try{const u=r.url();const l=(await r.body()).length;t[u.split('/').slice(-1)[0].slice(0,40)]=l}catch(e){}});
await p.goto('file:///home/user/design-soul/evals/site-reviews/openfga/after2/index.html');await p.waitForTimeout(2500);let s=0,nf=0;for(const[k,v]of Object.entries(t)){s+=v;if(!/woff|css2/.test(k))nf+=v;}console.log(JSON.stringify(t));console.log('total',s,'non-font',nf);await b.close();})();

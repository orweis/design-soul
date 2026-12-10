const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage(); const fs=require('fs'); let tot = 0, fonts = 0; const seen=[];
p.on('requestfinished', r => { const u = r.url(); if (!u.startsWith('file://')) return; const f = decodeURIComponent(u.slice(7)); try { const s = fs.statSync(f).size; if (u.endsWith('.woff2')) fonts += s; else tot += s; seen.push(f.split('/').pop()+':'+s); } catch {} });
await p.goto('file:///home/user/design-soul/evals/site-reviews/lingscars/after2/index.html'); await p.waitForTimeout(1500);
console.log('390@2x first load, excluding fonts:', Math.round(tot/1024), 'KB; fonts', Math.round(fonts/1024), 'KB'); console.log(seen.join(' ')); await b.close(); })();

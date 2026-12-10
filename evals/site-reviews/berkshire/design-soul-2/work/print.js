const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.route('**/googletagmanager.com/**',r=>r.abort());await p.goto(process.argv[2]);await p.emulateMedia({media:'print'});await p.setViewportSize({width:800,height:1100});await p.screenshot({path:process.argv[3],fullPage:true});await b.close();})();

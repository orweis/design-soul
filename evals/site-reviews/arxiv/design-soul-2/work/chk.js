const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();for(const [w,h] of [[1280,800],[390,844]]){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file:///home/user/design-soul/evals/site-reviews/arxiv/after2/index.html');
console.log(w,h,await p.evaluate(()=>{const t=[...document.querySelectorAll('.tiles li')];return t.filter(x=>x.getBoundingClientRect().bottom<=innerHeight).length+' tiles fully visible; sum bottom '+document.querySelector('.day-sum').getBoundingClientRect().bottom}));}await b.close()})();

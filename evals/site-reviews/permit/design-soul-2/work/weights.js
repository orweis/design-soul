const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});await p.goto(process.argv[2]);
const r=await p.evaluate(()=>{const o={};for(const e of document.querySelectorAll('body *')){if(!e.childNodes.length)continue;const t=[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim());if(!t)continue;const w=getComputedStyle(e).fontWeight;(o[w]=o[w]||[]).push(e.tagName+'.'+e.className)}for(const k in o)o[k]=[...new Set(o[k])].slice(0,8);return o});console.log(JSON.stringify(r,null,1));await b.close()})();

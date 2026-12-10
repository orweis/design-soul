// rough dot-field generator for sketches
function field(svg, opt){
  const {cols, rows, s, r, nodes, edges, lit=[], ox=0, oy=0} = opt;
  const ns='http://www.w3.org/2000/svg';
  const P=(c,rr)=>[ox+c*s, oy+rr*s];
  const key=(c,rr)=>c+','+rr;
  const used=new Set(); edges.forEach(e=>e.path.forEach(p=>used.add(key(...p))));
  for(let c=0;c<cols;c++)for(let rr=0;rr<rows;rr++){
    const [x,y]=P(c,rr); const d=document.createElementNS(ns,'circle');
    d.setAttribute('cx',x);d.setAttribute('cy',y);d.setAttribute('r',r);
    d.setAttribute('fill', used.has(key(c,rr))?'#3d6b5a':'#2f3a40'); svg.appendChild(d);}
  edges.forEach(e=>{const on=lit.includes(e.id);
    for(let i=0;i<e.path.length-1;i++){const [a,b]=P(...e.path[i]),[c2,d2]=P(...e.path[i+1]);
      const l=document.createElementNS(ns,'line');l.setAttribute('x1',a);l.setAttribute('y1',b);l.setAttribute('x2',c2);l.setAttribute('y2',d2);
      l.setAttribute('stroke',on?'#79ed83':'#3d6b5a');l.setAttribute('stroke-width',r*1.1);l.setAttribute('stroke-linecap','round');svg.appendChild(l);}
    if(on) e.path.forEach(p=>{const [x,y]=P(...p);const d=document.createElementNS(ns,'circle');d.setAttribute('cx',x);d.setAttribute('cy',y);d.setAttribute('r',r);d.setAttribute('fill','#79ed83');svg.appendChild(d);});
  });
  nodes.forEach(n=>{const [x,y]=P(n.c,n.r);const d=document.createElementNS(ns,'circle');d.setAttribute('cx',x);d.setAttribute('cy',y);d.setAttribute('r',r*1.35);d.setAttribute('fill',n.on?'#79ed83':'#6fd3b0');svg.appendChild(d);
    const t=document.createElementNS(ns,'text');t.setAttribute('x',x+(n.left?-r*2:r*2));t.setAttribute('y',y-r*1.6);t.setAttribute('text-anchor',n.left?'end':'start');t.setAttribute('fill','#cfd6dc');t.setAttribute('font-family','monospace');t.setAttribute('font-size',13);t.textContent=n.label;svg.appendChild(t);});
}
const GD={nodes:[{c:1,r:2,label:'user:anne'},{c:1,r:5,label:'user:beth'},{c:1,r:8,label:'user:charles',on:1},{c:4,r:3,label:'group:contoso'},{c:4,r:8,label:'group:fabrikam',on:1},{c:7,r:5,label:'folder:product-2021',on:1},{c:10,r:3,label:'doc:2021-roadmap',on:1},{c:10,r:7,label:'doc:public-roadmap'},{c:7,r:9,label:'user:*'}],
edges:[{id:'a-c',path:[[1,2],[2,2],[3,3],[4,3]]},{id:'b-c',path:[[1,5],[2,5],[3,4],[4,3]]},{id:'ch-f',path:[[1,8],[2,8],[3,8],[4,8]]},{id:'f-p',path:[[4,8],[5,7],[6,6],[7,5]]},{id:'a-p',path:[[1,2],[2,1],[3,1],[4,1],[5,2],[6,3],[7,4],[7,5]]},{id:'p-r',path:[[7,5],[8,4],[9,3],[10,3]]},{id:'p-pub',path:[[7,5],[8,6],[9,7],[10,7]]},{id:'b-r',path:[[1,5],[2,6],[3,6],[4,6],[5,5],[6,4],[7,3],[8,2],[9,2],[10,3]]},{id:'all-pub',path:[[7,9],[8,9],[9,8],[10,7]]}]};

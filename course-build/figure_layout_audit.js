// Job 135: audit lesson SVG figures for overlapping labels, text outside its box or the viewBox, and text under 13 units.
// Run with the app served on :8765: NODE_PATH=<playwright> node course-build/figure_layout_audit.js  (prints only figures with findings)
const {chromium}=require('playwright');const fs=require('fs');
const L=JSON.parse(fs.readFileSync(require('path').join(__dirname,'..','citation-trainer','lessons.json')));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('http://localhost:8765/index.html#lessons');await p.waitForTimeout(800);
for(const l of L){
 const r=await p.evaluate(svgs=>{const d=document.createElement('div');d.style.cssText='position:absolute;left:0;top:0;width:1000px';d.innerHTML=svgs;document.body.appendChild(d);const svg=d.querySelector('svg');
  const vb=svg.viewBox.baseVal;svg.setAttribute('width',vb.width);svg.setAttribute('height',vb.height);
  const T=[...svg.querySelectorAll('text')].filter(t=>t.textContent.trim()).map(t=>{const bb=t.getBBox();const m=t.getCTM?null:null;const fs=parseFloat(getComputedStyle(t).fontSize);const h=bb.height*0.6,cy=bb.y+bb.height/2;return {t:t.textContent.trim().slice(0,28),fs,x:bb.x,r:bb.x+bb.width,y:cy-h/2,b:cy+h/2,cx:bb.x+bb.width/2,cy}});
  const R=[...svg.querySelectorAll('rect')].map(r=>{const bb=r.getBBox();return bb}).filter(bb=>bb.width<vb.width*0.95);
  const ov=[];for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],c=T[j];if(Math.min(a.r,c.r)-Math.max(a.x,c.x)>1&&Math.min(a.b,c.b)-Math.max(a.y,c.y)>1)ov.push(a.t+' | '+c.t);}
  const out=[];T.forEach(t=>{const box=R.filter(bb=>t.cx>bb.x&&t.cx<bb.x+bb.width&&t.cy>bb.y&&t.cy<bb.y+bb.height).sort((a,b)=>a.width*a.height-b.width*b.height)[0];if(box&&(t.x<box.x-1||t.r>box.x+box.width+1))out.push(t.t);});
  const clip=T.filter(t=>t.x<vb.x-1||t.r>vb.x+vb.width+1).map(t=>t.t);
  const small=T.filter(t=>t.fs<13).map(t=>t.t+'@'+t.fs);
  d.remove();return {ov,out,clip,small:small.slice(0,4),nsmall:small.length};},l.svg);
 if(r.ov.length||r.out.length||r.clip.length||r.nsmall)console.log(l.id,JSON.stringify(r));}
console.log('done');await b.close();})();

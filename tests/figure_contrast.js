// Lesson figure text contrast (job 83): every <text> in every lesson figure, against the shapes behind it,
// in light and dark, must reach 4.5:1. Run: node tests/figure_contrast.js (needs Playwright with Chromium).
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const DIR = path.join(__dirname, '..', 'citation-trainer');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.css': 'text/css', '.svg': 'image/svg+xml', '.html': 'text/html','.js':'text/javascript', '.json': 'application/json', '.webp': 'image/webp' };
const server = http.createServer((req, res) => {
  const f = path.join(DIR, path.normalize(decodeURIComponent(req.url.split('?')[0])).replace(/^([/\\]|\.\.)+/, '') || 'index.html');
  fs.readFile(f.endsWith(path.sep) || f === DIR ? path.join(DIR, 'index.html') : f, (e, b) => {
    if (e) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'text/html' }); res.end(b);
  });
});
const ids = JSON.parse(fs.readFileSync(path.join(DIR, 'lessons.json'))).map(l => l.id);
(async()=>{await new Promise(r=>server.listen(0,r)); const base='http://127.0.0.1:'+server.address().port+'/'; const b=await chromium.launch(); let failed=0;
for(const sch of ['dark','light']){const p=await b.newPage({viewport:{width:1200,height:900},colorScheme:sch});const bad=[];
for(const id of ids){await p.goto(base+'#lesson-'+id);await p.waitForTimeout(250);
const r=await p.evaluate(()=>{const svg=document.querySelector('.lfig svg');const bg=getComputedStyle(document.querySelector('.lfig')).backgroundColor;
 const rgb=s=>{const m=s.match(/[\d.]+/g).map(Number);return m.slice(0,3).concat([m[3]??1]);};
 const lum=c=>{const a=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]};
 const blend=(f,b)=>f[3]>=1?f:[0,1,2].map(i=>f[i]*f[3]+b[i]*(1-f[3])).concat([1]);
 const B=rgb(bg);const rects=[...svg.querySelectorAll('rect,path,circle,ellipse')].filter(e=>{const f=getComputedStyle(e).fill;return f&&f!=='none'&&!f.startsWith('url')}).map(e=>({e,b:e.getBBox(),f:rgb(getComputedStyle(e).fill),o:+getComputedStyle(e).opacity*(+getComputedStyle(e).fillOpacity)}));
 const out=[];svg.querySelectorAll('text').forEach(t=>{const tb=t.getBBox();const cx=tb.x+tb.width/2,cy=tb.y+tb.height/2;let back=B;
  rects.filter(r=>cx>r.b.x&&cx<r.b.x+r.b.width&&cy>r.b.y&&cy<r.b.y+r.b.height).forEach(r=>{const f=r.f.slice();f[3]=(f[3]??1)*r.o;back=blend(f,back);});
  const fc=blend(rgb(getComputedStyle(t).fill),back);const L1=lum(fc),L2=lum(back);const cr=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
  if(cr<4.5)out.push(t.textContent.slice(0,30)+' '+cr.toFixed(2));});return out.join(' ; ');});
if(r)bad.push(id+': '+r);}
if(bad.length)failed++; console.log(sch,'\n'+(bad.join('\n')||'all text ≥4.5:1'));await p.close();}
await b.close(); server.close(); process.exit(failed?1:0);})();

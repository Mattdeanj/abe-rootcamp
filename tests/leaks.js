// Give-away audit (job 155): text shown before an answer must not name the study it asks for.
// Runs the app's own masking (maskText, topicHint, wText) over every citation, then checks the raw
// question text of case drills, x-ray films and mock oral questions against the studies they expect.
// A mock question may name a classification or a study and ask what it says (that is how examiners ask);
// it is only a give-away when it asks which study or what evidence, and names it.
// Usage: node tests/leaks.js [url]   (serves citation-trainer itself when no url is given)
const {chromium}=require('playwright'); const http=require('http'), fs=require('fs'), path=require('path');
const ROOT=path.join(__dirname,'..','citation-trainer');
const TYPES={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css','.webp':'image/webp','.svg':'image/svg+xml','.png':'image/png'};
function serve(){ return new Promise(r=>{ const s=http.createServer((q,a)=>{ const f=path.join(ROOT,decodeURIComponent(q.url.split('?')[0])); if(!f.startsWith(ROOT)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){a.writeHead(404);a.end();return;} a.writeHead(200,{'Content-Type':TYPES[path.extname(f)]||'application/octet-stream'}); fs.createReadStream(f).pipe(a); }); s.listen(0,()=>r(s)); }); }
(async()=>{ let srv=null, url=process.argv[2]; if(!url){ srv=await serve(); url='http://localhost:'+srv.address().port+'/index.html'; }
  const b=await chromium.launch(); const p=await b.newPage(); await p.goto(url+'#home'); await p.waitForFunction(()=>typeof maskText==='function'&&typeof topicHint==='function');
  const out=await p.evaluate(async()=>{ const J=f=>fetch(f).then(r=>r.json());
    const C=await J('citations.json'), D=await J('cases.json'), X=await J('xray.json'), E=await J('exam_cases.json'); const by=Object.fromEntries(C.map(c=>[c.id,c]));
    const GEN=/^(The|And|Joint|Position|Statement|VPT|American|Association|European|Society|International|Endodontists|Endodontology|Dental|Heart|Oral|Maxillofacial|Surgeons|Traumatology|Part|Clinical|Considerations|Update|Guidelines?)$/;
    const names=c=>(c.authors.replace(/\(Part \d+\)/gi,'').match(/[A-ZÀ-Þ][A-Za-zÀ-ÿ'’-]{2,}/g)||[]).filter(w=>!GEN.test(w)).concat((c.authors.match(/\b[A-Z]{3,}\b/g)||[]).filter(w=>w!=='VPT'));
    const hit=(c,t)=>{ t=String(t||''); const n=[...new Set(names(c))].filter(w=>new RegExp('(^|[^A-Za-zÀ-ÿ])'+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'($|[^A-Za-zÀ-ÿ])').test(t)); if(new RegExp('\\b'+String(c.year).slice(0,4)+'\\b').test(t))n.push(String(c.year)); return n; };
    const ASK=/\b(which|what) (study|studies|paper|papers|evidence|trial|trials|literature)\b|\bcite\b/i;
    const bad=[];
    C.forEach(c=>{ [['topic line',topicHint(c)],['finding',maskText(c)],['cite-when',maskText(c,wText(c))],['rapid/listen',plainMask(c,c.finding,'blank')]].forEach(([k,t])=>{ const h=hit(c,t); if(h.length)bad.push(c.id+' '+k+': '+h.join(', ')+' | '+t.slice(0,140)); }); });
    D.forEach(d=>{ const t=d.stem+' '+(d.ask||''); [...d.ans,...(d.alt||[])].forEach(id=>{ const c=by[id]; if(!c)return; const h=hit(c,t); if(h.length)bad.push('drill '+d.id+' names '+id+': '+h.join(', ')); }); });
    X.forEach(x=>{ (x.cites||[]).forEach(id=>{ const c=by[id]; if(!c)return; const h=hit(c,x.q); if(h.length)bad.push('film '+x.id+' names '+id+': '+h.join(', ')); }); });
    E.forEach(K=>K.sections.forEach(s=>{ s.questions.forEach((q,qi)=>q.cites.forEach(id=>{ const c=by[id]; if(!c)return; const h=ASK.test(q.q)?hit(c,q.q):[]; if(h.length)bad.push('mock '+K.id+' S'+s.n+' Q'+(qi+1)+' names '+id+': '+h.join(', ')+' | '+q.q.slice(0,120)); }));
      if(s.followup)(s.fcites||[]).forEach(id=>{ const c=by[id]; if(!c)return; const h=ASK.test(s.followup)?hit(c,s.followup):[]; if(h.length)bad.push('mock '+K.id+' S'+s.n+' follow-up names '+id+': '+h.join(', ')+' | '+s.followup.slice(0,120)); }); }));
    /* job 202: the picture quiz hides the name, so a memory picture's own text must not show the author or the year.
       Surnames that are ordinary words (Bender, Low, Read...) are the pun itself and are allowed by id. */
    const P=await J('pics.json'), WORD={'S01-001':1,'S01-008':1,'S02-006':1,'S02-020':1,'S03-017':1,'S04-003':1,'S05-017':1,'S05-020':1,'S05-023':1,'S05-025':1,'S06-016':1,'S06-050':1,'S07-006':1,'S08-010':1,'S08-013':1,'S09-014':1,'S09-020':1,'S10-006':1};
    for(const id of Object.keys(P)){ const v=P[id], c=by[id]; if(!c||!v||v.f!=='mn')continue; const svg=await fetch('img/mn/'+id+'.svg').then(r=>r.text()); const d=new DOMParser().parseFromString(svg,'image/svg+xml');
      const txt=[...d.querySelectorAll('text')].map(t=>t.textContent).join(' '); const U=txt.toUpperCase(); let h=[...new Set(names(c))].filter(w=>new RegExp('(^|[^A-ZÀ-Þ])'+w.toUpperCase().replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'($|[^A-ZÀ-Þ])').test(U)); if(new RegExp('\\b'+String(c.year).slice(0,4)+'\\b').test(txt))h.push(String(c.year)); if(WORD[id])h=h.filter(w=>/^\d/.test(w)); if(h.length)bad.push('picture '+id+' shows '+h.join(', ')+' | '+txt.slice(0,100)); }
    return {n:C.length,bad}; });
  await b.close(); if(srv)srv.close();
  if(out.bad.length){ console.log(out.bad.join('\n')); console.log(out.bad.length+' give-aways found.'); process.exit(1); }
  console.log('No give-aways: '+out.n+' citations, drills, films, mock questions and memory pictures checked.'); })();

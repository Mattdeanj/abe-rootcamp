// Sami on the ABE Rootcamp home page. The character, rig and artwork come unchanged from
// Matt's Search & Score project (sami-scene.js and its parts); this file only mounts him.
// Home is re-rendered as HTML, so one persistent host is moved into the slot each time it appears.
const host=document.createElement('div');host.className='sami';
// Matt, Dec 22: a click on Sami opens his Search & Score site; he waves when the pointer arrives instead.
const stage=document.createElement('a');stage.href='https://bu-search-and-score.vercel.app/';stage.target='_blank';stage.rel='noopener';stage.className='samiStage';stage.setAttribute('aria-label','Sami: open Search & Score in a new tab');stage.title='Open Search & Score';
const fallback=document.createElement('img');fallback.src=new URL('./assets/sami-still.webp',import.meta.url).href;fallback.alt='Sami, a smiling tooth with orange shoes';fallback.className='samiFallback';fallback.width=320;fallback.height=320;
const canvas=document.createElement('canvas');canvas.setAttribute('aria-hidden','true');canvas.hidden=true;stage.append(fallback,canvas);
const motion=document.createElement('button');motion.type='button';motion.className='samiMotion';
host.append(stage,motion);
const media=matchMedia('(prefers-reduced-motion: reduce)');
let scene=null,loading=false,failed=false,suspended=false,generation=0,intersecting=false,raf=0,last=0,frames=0,paused=false;
try{paused=localStorage.getItem('samiMotionPaused')==='true';}catch{}
const reduced=()=>paused||media.matches;
function apply(){
 host.dataset.motion=reduced()?'paused':'on';
 motion.textContent=media.matches?'Reduced motion':paused?'Play motion':'Pause motion';motion.disabled=media.matches;motion.setAttribute('aria-pressed',String(reduced()));
 motion.setAttribute('aria-label',media.matches?'Sami motion follows your reduced-motion preference':paused?'Play Sami animations':'Pause Sami animations');
 if(reduced())resetLook();resume();
}
function canRun(){return scene&&!suspended&&intersecting&&!document.hidden&&host.isConnected&&!host.closest('[hidden]');}
function unavailable(){failed=true;generation++;cancelAnimationFrame(raf);raf=0;try{scene?.dispose();}catch{}scene=null;canvas.hidden=true;fallback.hidden=false;host.dataset.renderer='static';motion.hidden=true;}
function safeDraw(dt=0){if(!canRun())return;try{scene.draw(dt,reduced());frames++;host.dataset.frames=String(frames);}catch{unavailable();}}
function tick(now){raf=0;if(!canRun()||reduced())return;if(!last||now-last>=1000/30){safeDraw(last?Math.min((now-last)/1000,.1):0);last=now;}if(canRun())raf=requestAnimationFrame(tick);}
function resume(){
 cancelAnimationFrame(raf);raf=0;last=0;if(suspended||!intersecting||document.hidden||!host.isConnected)return;
 if(!scene&&!failed&&!loading){
  loading=true;const attempt=++generation;
  import('./sami-scene.js').then(async({createSamiScene})=>{
   if(failed||suspended||attempt!==generation)return;
   const created=await createSamiScene(canvas);
   if(failed||suspended||attempt!==generation){created.dispose();return;}
   scene=created;canvas.hidden=false;fallback.hidden=true;host.dataset.renderer='artwork';resize();apply();
  }).catch(()=>{if(attempt===generation&&!suspended)unavailable();}).finally(()=>{loading=false;if(!scene&&!failed&&!suspended&&host.isConnected)resume();});
  return;
 }
 if(canRun()){safeDraw();if(!reduced())raf=requestAnimationFrame(tick);}
}
function resize(){if(!scene)return;const r=stage.getBoundingClientRect();if(r.width&&r.height){scene.resize(r.width,r.height);safeDraw();}}
function resetLook(){scene?.look(0,0);}
function trackPointer(e){
 if(e.pointerType==='touch'||reduced()||!canRun()||!Number.isFinite(e.clientX)||!Number.isFinite(e.clientY))return;
 const r=stage.getBoundingClientRect();if(!r.width||!r.height)return;
 const clamp=n=>Math.max(-1,Math.min(1,n));
 scene.look(clamp((e.clientX-r.left-r.width/2)/Math.max(r.width*.75,innerWidth*.35,1)),clamp((r.top+r.height/2-e.clientY)/Math.max(r.height*.75,innerHeight*.35,1)));
}
new IntersectionObserver(entries=>{intersecting=entries[entries.length-1].isIntersecting;if(!intersecting)resetLook();resume();},{threshold:.01}).observe(host);
new ResizeObserver(resize).observe(stage);
document.addEventListener('visibilitychange',()=>{if(document.hidden)resetLook();resume();});media.addEventListener('change',apply);
motion.onclick=()=>{paused=!paused;try{localStorage.setItem('samiMotionPaused',String(paused));}catch{}apply();};
const hello=()=>{if(!reduced()){scene?.wave();resume();}};stage.addEventListener('pointerenter',hello);stage.addEventListener('focus',hello);
document.addEventListener('pointermove',trackPointer,{passive:true});
document.addEventListener('pointerout',e=>{if(!e.relatedTarget)resetLook();},{passive:true});
window.addEventListener('blur',resetLook);
canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();unavailable();});
window.addEventListener('pagehide',()=>{suspended=true;generation++;cancelAnimationFrame(raf);raf=0;scene?.dispose();scene=null;canvas.hidden=true;fallback.hidden=false;delete host.dataset.renderer;});
window.addEventListener('pageshow',()=>{suspended=false;resume();});
function place(){
 const slot=document.querySelector('[data-sami-slot]');
 if(slot){if(host.parentNode!==slot){slot.replaceChildren(host);apply();}}
 else if(host.isConnected){host.remove();cancelAnimationFrame(raf);raf=0;}
}
const view=document.getElementById('view')||document.body;
new MutationObserver(place).observe(view,{childList:true,subtree:true});place();

import {dropletAt} from './sami-rig.js';

// Image coordinates match the artwork: x right, y down, z toward the viewer.
// Only the growing drop follows the syringe. A detached drop keeps its origin.
export function createSamiWater(T){
 const group=new T.Group();group.name='sami-water';
 const geometries=new Set(),materials=new Set();
 const material=(extra={})=>{const m=new T.MeshStandardMaterial({color:0x58c6df,roughness:.19,metalness:.16,transparent:true,opacity:.92,depthTest:false,depthWrite:false,...extra});materials.add(m);return m;};
 const water=material(),foam=material({color:0xbcecf5,roughness:.35,opacity:.75});
 const mesh=(geometry,mat)=>{geometries.add(geometry);const m=new T.Mesh(geometry,mat);m.renderOrder=6;group.add(m);return m;};
 const profile=[new T.Vector2(.12,-12),new T.Vector2(1.8,-6),new T.Vector2(4.6,0),new T.Vector2(6,4),new T.Vector2(4.8,8),new T.Vector2(0,10)];
 const drop=mesh(new T.LatheGeometry(profile,20),water);
 const ring=mesh(new T.TorusGeometry(8,.8,8,32),foam);
 const sprayGeometry=new T.SphereGeometry(2.1,12,8);
 const sprays=Array.from({length:3},()=>mesh(sprayGeometry,water));
 let nextGrow=null,growStart=null,detachedAt=null,origin=null,phase='hidden',index=0,emitted=0,lastTime=null,disposed=false;
 const hide=()=>{drop.visible=false;ring.visible=false;for(const spray of sprays)spray.visible=false;};
 const clear=()=>{hide();growStart=detachedAt=origin=null;phase='hidden';};
 hide();
 function update({time=0,dt=0,still=false,enabled=true,tip=[1190,464,3]}={}){
  if(disposed)return;
  // A paused/reduced-motion state never leaves a hanging drop or a puddle.
  if(still||!enabled||!Number.isFinite(time)||tip.some(v=>!Number.isFinite(v))){clear();nextGrow=null;lastTime=time;return;}
  if(lastTime!==null&&time<lastTime){clear();nextGrow=null;}
  lastTime=time;
  if(nextGrow===null)nextGrow=time+4.2;
  hide();
  if(growStart===null&&detachedAt===null&&time>=nextGrow){growStart=time;}
  if(growStart!==null){
   const age=time-growStart;
   if(age<.62){
    phase='growing';const s=.2+.8*Math.min(1,age/.62);
    drop.visible=true;drop.scale.set(s,s, s);drop.position.set(tip[0],tip[1]+12*s,tip[2]+3);water.opacity=.92;
    return;
   }
   // Capture the current tip once, not the original position of the tool.
   origin=[tip[0],tip[1]+12,tip[2]+3];detachedAt=time;growStart=null;emitted++;index++;
   nextGrow=time+7+((index*.61803398875)%1)*5;
  }
  if(detachedAt===null){phase='hidden';return;}
  const point=dropletAt(time-detachedAt,origin);
  phase=point.phase;
  if(point.phase==='fall'){
   drop.visible=true;drop.scale.set(1,point.stretch,1);drop.position.set(point.x,point.y,origin[2]);water.opacity=.92;
  }else if(point.phase==='splash'){
   const p=point.progress;
   ring.visible=true;ring.position.set(point.x,point.y,origin[2]);ring.scale.set(1+p*2.5,.2+p*.3,1);foam.opacity=.72*(1-p);
   water.opacity=.9*(1-p);
   sprays.forEach((spray,i)=>{
    const direction=i-1,spread=direction*(13+Math.abs(direction)*5)*p;
    spray.visible=true;const size=Math.max(.2,1-p*.65);spray.scale.set(size,size*1.1,size);
    spray.position.set(point.x+spread,point.y-Math.sin(p*Math.PI)*(i===1?22:15),origin[2]+1);
   });
  }else clear();
 }
 return {group,update,
  stats(){return {phase,emitted,active:group.children.filter(child=>child.visible).length,nextGrow};},
  dispose(){if(disposed)return;disposed=true;clear();for(const g of geometries)g.dispose();for(const m of materials)m.dispose();group.clear();}
 };
}

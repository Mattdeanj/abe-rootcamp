// Locally rendered wardrobe for the three-quarter workstation artwork.
// Image coordinates: x right, y down, +z toward the viewer. The deerstalker
// rests on the left cusp and leaves Sami's endodontic file unobstructed.
export function createSamiWorkCostume(T) {
  const group=new T.Group(),geometries=new Set(),materials=new Set(),textures=new Set();
  let disposed=false;
  const bounded=v=>Math.max(0,Math.min(1,Number.isFinite(v)?v:0));
  const smooth=v=>{const x=bounded(v);return x*x*(3-2*x);};
  function material(color,roughness=.8,extra={}){
    const m=new T.MeshStandardMaterial({color,roughness,metalness:.025,transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide,...extra});materials.add(m);return m;
  }
  function subgroup(parent,name,position=[0,0,0]){const g=new T.Group();g.name=name;g.position.set(...position);parent.add(g);return g;}
  function mesh(parent,g,m,position=[0,0,0],order=14){geometries.add(g);const o=new T.Mesh(g,m);o.position.set(...position);o.renderOrder=order;o.frustumCulled=false;parent.add(o);return o;}
  // Only the front rounded hemisphere is visible through a y-down camera.
  // Double-sided spheres otherwise overpaint their highlights with the rear.
  const roundMaterials=new Map();
  function oval(parent,position,size,mat,order=14){
    let rounded=roundMaterials.get(mat);if(!rounded){rounded=mat.clone();rounded.side=T.BackSide;roundMaterials.set(mat,rounded);materials.add(rounded);}
    const o=mesh(parent,new T.SphereGeometry(1,32,24),rounded,position,order);o.scale.set(...size);return o;
  }
  function curve(parent,points,radius,mat,order=14){
    const path=new T.CubicBezierCurve3(...points.map(p=>new T.Vector3(...p)));
    return mesh(parent,new T.TubeGeometry(path,32,radius,10,false),mat,[0,0,0],order);
  }
  const pixels=new Uint8Array(128*128*4);
  for(let y=0;y<128;y++)for(let x=0;x<128;x++){
    const k=(y*128+x)*4,direction=Math.floor(x/16)%2?1:-1;
    const weave=((direction*x+y+128)%8<4?6:-5)+(x%32<2?-12:0)+(y%64<2?-7:0),fleck=((x*37+y*23)%9)-4;
    pixels[k]=159+weave+fleck;pixels[k+1]=130+weave+fleck;pixels[k+2]=94+weave+fleck;pixels[k+3]=255;
  }
  const tweed=new T.DataTexture(pixels,128,128,T.RGBAFormat);tweed.colorSpace=T.SRGBColorSpace;tweed.wrapS=tweed.wrapT=T.RepeatWrapping;tweed.needsUpdate=true;textures.add(tweed);
  const wool=material(0xffffff,.94,{map:tweed}),woolDark=material(0x8a6a47,.93),seam=material(0x503f2c,.9),lining=material(0x493a2b,.92);
  const brass=material(0xa58751,.38,{metalness:.4}),pipeWood=material(0x704020,.3),pipeRim=material(0xa76835,.35),pipeStem=material(0x28252a,.25),pipeInside=material(0x211711,.96);
  const detective=subgroup(group,'sami-detective-costume'),coat=subgroup(detective,'sami-inverness-coat');
  function tailored(shape,mat,z,order=11,parent=coat){
    const g=new T.ExtrudeGeometry(shape,{depth:8,bevelEnabled:true,bevelSize:4,bevelThickness:4,bevelSegments:3,curveSegments:20,steps:1});
    const p=g.attributes.position,uv=g.attributes.uv;
    for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/145,p.getY(i)/145);
    return mesh(parent,g,mat,[0,0,z],order);
  }
  function polygon(points,mat,z,order=11,parent=coat){const s=new T.Shape();points.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath();return tailored(s,mat,z,order,parent);}
  // The cape wraps the shoulder line rather than beginning at the waist. Its
  // curved hem and short sleeve openings remain visible above the desk.
  const rear=new T.Shape();rear.moveTo(249,623);rear.bezierCurveTo(218,644,207,698,211,762);rear.quadraticCurveTo(245,785,305,770);rear.lineTo(602,770);rear.quadraticCurveTo(637,770,656,743);rear.bezierCurveTo(650,687,629,644,602,630);rear.quadraticCurveTo(478,610,249,623);rear.closePath();
  tailored(rear,wool,-15,9);
  // A continuous front with a deep curved neckline lets the enamel face sit
  // naturally within the coat, while keeping the mouth entirely uncovered.
  const front=new T.Shape();front.moveTo(252,634);front.quadraticCurveTo(292,626,340,641);front.quadraticCurveTo(406,698,500,708);front.quadraticCurveTo(566,704,602,650);front.quadraticCurveTo(625,649,634,679);front.bezierCurveTo(630,723,616,777,604,824);front.quadraticCurveTo(560,844,508,834);front.lineTo(484,818);front.lineTo(463,842);front.quadraticCurveTo(364,850,280,820);front.bezierCurveTo(278,753,248,690,252,634);front.closePath();
  tailored(front,wool,47,11);
  // Shoulder capes overlay the upper coat, with a break around each armhole.
  const nearCape=new T.Shape();nearCape.moveTo(249,631);nearCape.quadraticCurveTo(285,622,340,640);nearCape.quadraticCurveTo(361,651,385,684);nearCape.lineTo(375,720);nearCape.quadraticCurveTo(304,733,249,709);nearCape.quadraticCurveTo(236,672,249,631);nearCape.closePath();tailored(nearCape,wool,70,11.2);
  const farCape=new T.Shape();farCape.moveTo(601,647);farCape.quadraticCurveTo(626,640,642,669);farCape.lineTo(654,713);farCape.quadraticCurveTo(624,728,595,711);farCape.lineTo(572,697);farCape.closePath();tailored(farCape,wool,67,11.2);
  curve(coat,[[253,708,83],[297,725,83],[339,724,83],[375,714,83]],2.4,seam,11.3);
  curve(coat,[[598,713,81],[620,721,81],[637,720,81],[649,711,81]],2.2,seam,11.3);
  // Turned collar and wide notched lapels clearly describe a detective coat.
  polygon([[339,639],[381,661],[419,705],[391,695],[378,704],[353,674]],woolDark,83,11.4);
  polygon([[598,650],[577,680],[551,712],[580,701],[590,710],[613,674]],woolDark,84,11.4);
  polygon([[419,704],[497,719],[551,709],[507,776]],lining,76,11.3);
  polygon([[381,664],[427,700],[492,771],[421,744],[439,727],[396,714]],woolDark,90,11.5);
  polygon([[579,680],[553,710],[507,776],[569,745],[553,730],[593,711]],woolDark,91,11.5);
  curve(coat,[[407,707,99],[439,725,99],[468,750,99],[491,771,99]],1.6,seam,11.6);
  curve(coat,[[566,711,99],[546,735,99],[523,757,99],[508,775,99]],1.6,seam,11.6);
  curve(coat,[[501,772,94],[498,792,94],[492,808,94],[484,818,94]],2,seam,11.5);
  // A stitched pocket, half-belt and two buttons at the chest finish the fit.
  polygon([[300,769],[371,777],[367,791],[302,784]],woolDark,85,11.4);
  curve(coat,[[307,791,94],[324,803,94],[347,804,94],[364,795,94]],1.7,seam,11.5);
  polygon([[284,803],[445,819],[458,835],[281,820]],woolDark,79,11.3);
  for(const [x,y]of [[496,781],[489,809]]){
    oval(coat,[x,y,104],[7,7,3],brass,11.7);oval(coat,[x-2,y-2,107],[1,1,1],seam,11.8);
  }
  curve(coat,[[285,819,89],[337,833,89],[399,839,89],[458,835,89]],2,seam,11.5);
  curve(coat,[[510,832,89],[548,839,89],[582,831,89],[600,821,89]],2,seam,11.5);

  // Compact, fitted deerstalker: rounded crown, two short bills and ear flaps
  // tied up over the crown, not a detached horizontal platter above the head.
  const hat=subgroup(detective,'sami-deerstalker',[302,345,65]);hat.rotation.z=-.095;
  oval(hat,[0,-32,0],[94,63,67],wool,14);
  oval(hat,[0,19,2],[96,8,67],woolDark,14.1);
  const backBill=oval(hat,[-86,20,1],[39,9,40],wool,14.2);backBill.rotation.z=-.1;
  const frontBill=oval(hat,[86,22,13],[45,11,44],wool,14.2);frontBill.rotation.z=.09;
  // One folded ear flap on the visible side, tied at the crown. Panel
  // seams follow the domed fabric; they do not read as painted loops.
  const earFlap=new T.Shape();earFlap.moveTo(-77,8);earFlap.quadraticCurveTo(-84,-16,-65,-46);earFlap.quadraticCurveTo(-42,-77,-10,-87);earFlap.quadraticCurveTo(-25,-60,-32,-35);earFlap.quadraticCurveTo(-37,-7,-54,13);earFlap.quadraticCurveTo(-67,19,-77,8);earFlap.closePath();
  tailored(earFlap,woolDark,68,14.3,hat);
  curve(hat,[[-74,7,78],[-65,-19,78],[-42,-60,74],[-12,-84,70]],1.3,seam,14.4);
  curve(hat,[[3,-94,10],[28,-75,64],[32,-17,73],[30,16,71]],1.4,seam,14.4);
  curve(hat,[[3,-94,10],[60,-79,48],[83,-34,51],[88,8,44]],1.2,seam,14.4);
  oval(hat,[-7,-92,30],[7,4,7],woolDark,14.5);
  oval(hat,[-19,-86,56],[13,6,4],woolDark,14.5).rotation.z=.35;
  oval(hat,[4,-87,57],[13,6,4],woolDark,14.5).rotation.z=-.35;
  oval(hat,[-7,-85,61],[4,5,4],seam,14.6);

  const pipe=subgroup(detective,'sami-detective-pipe',[520,636,105]);
  curve(pipe,[[0,0,0],[34,0,3],[65,39,0],[110,28,0]],6,pipeStem,15);
  const bowl=mesh(pipe,new T.CylinderGeometry(22,17,39,28),pipeWood,[122,15,0],15);bowl.rotation.z=-.12;
  oval(pipe,[122,-4,3],[24,8,20],pipeRim,15);oval(pipe,[122,-5,13],[16,4,8],pipeInside,16);oval(pipe,[122,34,0],[17,7,16],pipeWood,15);
  curve(pipe,[[117,2,22],[112,10,23],[113,22,22],[116,27,20]],1,pipeRim,16);
  const ember=material(0xe26c29,.8,{emissive:0xf77a2d,emissiveIntensity:.6});
  oval(pipe,[122,-5,17],[11,2.5,5],ember,16.1);
  // Soft, intermittent wisps rise from the bowl, away from the eye and file.
  // They are local particles, with no animation or flicker in reduced motion.
  const smokePixels=new Uint8Array(64*64*4);
  for(let y=0;y<64;y++)for(let x=0;x<64;x++){
    const k=(y*64+x)*4,r=Math.hypot((x-31.5)/31.5,(y-31.5)/31.5);
    smokePixels[k]=smokePixels[k+1]=smokePixels[k+2]=161;
    smokePixels[k+3]=Math.round(255*Math.pow(Math.max(0,1-r),2));
  }
  const smokeTexture=new T.DataTexture(smokePixels,64,64,T.RGBAFormat);smokeTexture.needsUpdate=true;textures.add(smokeTexture);
  const smoke=Array.from({length:5},(_,i)=>{
    const m=new T.MeshBasicMaterial({map:smokeTexture,transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide});materials.add(m);
    return mesh(pipe,new T.PlaneGeometry(36,45),m,[122,-15,28],16.2+i*.01);
  });
  const outfitMaterials=new Set();detective.traverse(o=>{if(o.isMesh)outfitMaterials.add(o.material);});
  coat.updateWorldMatrix(true,true);
  const inverse=coat.matrixWorld.clone().invert(),clothLayers=[];
  coat.traverse(o=>{if(!o.isMesh)return;const matrix=inverse.clone().multiply(o.matrixWorld);clothLayers.push({geometry:o.geometry,matrix,inverse:matrix.clone().invert(),base:o.geometry.attributes.position.array.slice()});});
  let lastSeated=null,lastHasDeformation=false;
  function fitCoat(seated,deform){
    const has=typeof deform==='function';if(lastSeated===seated&&lastHasDeformation===has)return;lastSeated=seated;lastHasDeformation=has;
    const p=new T.Vector3();for(const {geometry,matrix,inverse,base}of clothLayers){const a=geometry.attributes.position;for(let i=0;i<a.count;i++){const k=i*3;p.set(base[k],base[k+1],base[k+2]).applyMatrix4(matrix);if(has){const q=deform(p.x,p.y,seated);p.x=q[0];p.y=q[1];}p.applyMatrix4(inverse);a.setXYZ(i,p.x,p.y,p.z);}a.needsUpdate=true;geometry.computeVertexNormals();geometry.computeBoundingSphere();}
  }
  function update({time=0,still=false,pose={},deform}={}){
    if(disposed)return;const wearing=bounded(pose.detective);detective.visible=wearing>.002;
    if(detective.visible)fitCoat(bounded(pose.seated),deform);
    for(const m of outfitMaterials)m.opacity=smooth(wearing*2);
    hat.position.y=345-(1-smooth(wearing*2))*100;hat.rotation.z=-.095-(1-smooth(wearing*2))*.2;
    pipe.visible=wearing>.36;pipe.scale.setScalar(Math.max(.001,smooth((wearing-.36)/.55)));pipe.rotation.z=still?0:Math.sin(time*.8)*.012*bounded(pose.inspect);
    const active=bounded(pose.inspect);
    ember.emissiveIntensity=.45+(still?0:(.5+.5*Math.sin(time*2.3))*.35*active);
    for(const [i,puff]of smoke.entries()){
      const age=(time+i*.73)%5.4,life=age/4.1;
      puff.visible=!still&&active>.02&&life<1&&wearing>.9;
      puff.position.set(122+life*23+Math.sin(life*7+i)*6*life,-15-life*104,28);
      puff.scale.set( .4+life*1.2,.5+life*.9,1);
      puff.material.opacity=Math.sin(Math.PI*Math.min(1,life))*.4*active;
      puff.rotation.z=life*.45;
    }
  }
  update();
  return{group,update,dispose(){if(disposed)return;disposed=true;for(const g of geometries)g.dispose();for(const m of materials)m.dispose();for(const t of textures)t.dispose();group.clear();}};
}

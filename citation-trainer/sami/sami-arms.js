// Smooth, short arm sleeves behind the original illustrated gloves. The curve
// terminates inside each cuff, so changing pose cannot open a shoulder seam.
// The relaxed glove is modeled side-on: the palm has depth, the fingers
// curl loosely toward it, and the thumb overlaps their base. Its dimensions
// stay fixed; the raised original-artwork glove is revealed by the scene.
function sideGlove(T){
 const positions=[],colors=[],indices=[],ivory=new T.Color(0xfffbf2),light=new T.Vector3(-.45,-.6,.8).normalize();
 const add=(center,size,angle=0,tone=1)=>{
  const geometry=new T.SphereGeometry(1,20,14);geometry.scale(...size);geometry.rotateZ(angle);geometry.translate(...center);
  const p=geometry.attributes.position,n=geometry.attributes.normal,offset=positions.length/3;
  for(let i=0;i<p.count;i++){
   positions.push(p.getX(i),p.getY(i),p.getZ(i));
   const facing=Math.max(0,n.getX(i)*light.x+n.getY(i)*light.y+n.getZ(i)*light.z),shade=(.67+.30*facing+.035*facing**20)*tone;
   colors.push(ivory.r*shade,ivory.g*shade,ivory.b*shade);
  }
  for(const index of geometry.index.array)indices.push(index+offset);geometry.dispose();
 };
 // Rear fingers make a staggered, relaxed outline rather than a spread palm.
 add([-13,97,-14],[14,37,17],-.18,.96);
 add([-7,110,-7],[15,39,18],-.18,.98);
 add([5,112,7],[17,37,19],-.15);
 add([9,133,12],[18,19,19],-.3);
 add([0,60,0],[31,51,31],-.06);
 add([20,67,24],[17,31,19],-.28);
 add([26,85,23],[16,21,18],-.43);
 // A softly rolled cuff surrounds the sleeve and remains visibly broader.
 add([0,7,-1],[38,17,30]);add([0,-2,4],[42,12,31]);
 const geometry=new T.BufferGeometry();geometry.setAttribute('position',new T.Float32BufferAttribute(positions,3));geometry.setAttribute('color',new T.Float32BufferAttribute(colors,3));geometry.setIndex(indices);
 const base=geometry.attributes.position.array.slice();
 const material=new T.MeshBasicMaterial({vertexColors:true,transparent:true,side:T.DoubleSide});
 const mesh=new T.Mesh(geometry,material);mesh.frustumCulled=false;mesh.renderOrder=2.1;
 return {mesh,update(hand,moveBody,visibility){
  mesh.visible=visibility>.001;material.opacity=visibility;if(!mesh.visible)return;
  const angle=hand.angle+Math.PI,c=Math.cos(angle),s=Math.sin(angle),p=geometry.attributes.position;
  for(let i=0;i<p.count;i++){
   const k=i*3,x=base[k]*1.17,y=base[k+1]*1.10,[px,py]=moveBody(hand.wrist[0]+x*c-y*s,hand.wrist[1]+x*s+y*c);
   p.setXYZ(i,px,py,base[k+2]*1.12+3);
  }
  p.needsUpdate=true;
 },dispose(){geometry.dispose();material.dispose();}};
}
export function createSamiArms(T){
 // Baked enamel lighting matches the approved image, independent of the
 // inverted image-coordinate camera's face orientation.
 const group=new T.Group(),material=new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide,transparent:true});
 const segments=28,sides=16;
 const meshes=[0,1].map(()=>{
  const geometry=new T.BufferGeometry(),positions=new Float32Array((segments+1)*(sides+1)*3),colors=new Float32Array(positions.length),indices=[],ivory=new T.Color(0xfbf4e5);
  for(let i=0;i<=segments;i++)for(let j=0;j<=sides;j++){
   const angle=j/sides*Math.PI*2,shade=.61+.39*Math.pow(Math.max(0,Math.sin(angle)),.65),k=(i*(sides+1)+j)*3;
   colors[k]=ivory.r*shade;colors[k+1]=ivory.g*shade;colors[k+2]=ivory.b*shade;
  }
  for(let i=0;i<segments;i++)for(let j=0;j<sides;j++){const a=i*(sides+1)+j,b=a+sides+1;indices.push(a,a+1,b,b,a+1,b+1);}
  geometry.setAttribute('position',new T.BufferAttribute(positions,3));geometry.setAttribute('color',new T.BufferAttribute(colors,3));geometry.setIndex(indices);
  const mesh=new T.Mesh(geometry,material);mesh.renderOrder=0;mesh.frustumCulled=false;group.add(mesh);return mesh;
 });
 const glove=sideGlove(T);group.add(glove.mesh);
 function update(curves,moveBody,pose){
  curves.forEach((points,index)=>{
   const p=meshes[index].geometry.attributes.position;
   for(let i=0;i<=segments;i++){
    const t=i/segments,u=1-t,[a,b,c,d]=points;
    const x=u*u*u*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t*t*t*d[0],y=u*u*u*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t*t*t*d[1];
    const dx=3*u*u*(b[0]-a[0])+6*u*t*(c[0]-b[0])+3*t*t*(d[0]-c[0]),dy=3*u*u*(b[1]-a[1])+6*u*t*(c[1]-b[1])+3*t*t*(d[1]-c[1]),n=Math.hypot(dx,dy)||1;
    const radius=27-t*5;
    for(let j=0;j<=sides;j++){const angle=j/sides*Math.PI*2,r=Math.cos(angle)*radius,[px,py]=moveBody(x-dy/n*r,y+dx/n*r);p.setXYZ(i*(sides+1)+j,px,py,-8+Math.sin(angle)*radius*.78);}
   }
   p.needsUpdate=true;
  });
  if(pose?.hands?.[0])glove.update(pose.hands[0],moveBody,1-(pose.leftPalmVisibility??1));else glove.mesh.visible=false;
 }
 return {group,update,dispose(){meshes.forEach(m=>m.geometry.dispose());material.dispose();glove.dispose();group.clear();}};
}

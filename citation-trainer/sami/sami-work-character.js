import {createSamiWorkCostume} from './sami-work-costume.js';
import {seatedPoint,seatDrop,seatedLegs} from './sami-seat-pose.js';
import {samiWorkGazeShader} from './sami-work-gaze.js';

// A matching three-quarter artwork layer retains Sami's approved enamel and
// face. Articulated sleeves, gloves and boots are local geometry/artwork; the
// workstation sequence does not fetch assets or call a model at runtime.
export function createSamiWorkCharacter(T, {art, blinkArt, originalArt}) {
 const group=new T.Group(), upper=new T.Group();group.add(upper);
 const geometrySet=new Set(),materialSet=new Set();let disposed=false;
 // A y-down camera reverses winding: render only the visible hemisphere so
 // a rounded shoulder/glove cannot be overpainted by its flat, shaded rear.
 const mat=(color)=>{const m=new T.MeshBasicMaterial({color,vertexColors:true,transparent:true,depthTest:false,depthWrite:false,side:T.BackSide});materialSet.add(m);return m;};
 const ivory=mat(0xf8f0df),gloveMaterial=mat(0xfffcf5);
 // The swept arms use the opposite winding from Three's built-in spheres.
 const sleeveMaterial=ivory.clone();sleeveMaterial.side=T.FrontSide;
 // Fade the proximal sleeve into the enamel/coat instead of placing a
 // disconnected round shoulder button on top of Sami's body.
 sleeveMaterial.onBeforeCompile=shader=>{
  shader.vertexShader='attribute float armBlend; varying float armFade;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\narmFade=armBlend;');
  shader.fragmentShader='varying float armFade;\n'+shader.fragmentShader.replace('#include <alphatest_fragment>','diffuseColor.a*=armFade;\n#include <alphatest_fragment>');
 };
 sleeveMaterial.customProgramCacheKey=()=> 'sami-work-soft-shoulder';materialSet.add(sleeveMaterial);
 function shade(g){const n=g.attributes.normal;if(!n)return;let color=g.attributes.color;if(!color){color=new T.BufferAttribute(new Float32Array(n.count*3),3);g.setAttribute('color',color);}const c=color.array;for(let i=0;i<n.count;i++){const d=Math.max(0,n.getX(i)*-.35+n.getY(i)*-.45+n.getZ(i)*.82),v=.62+.36*d+.075*Math.pow(d,24);c[i*3]=c[i*3+1]=c[i*3+2]=v;}color.needsUpdate=true;}
 const mesh=(parent,g,m,order=30)=>{geometrySet.add(g);if(m.vertexColors)shade(g);const o=new T.Mesh(g,m);o.renderOrder=order;o.frustumCulled=false;parent.add(o);return o;};
 const sphere=(parent,position,scale,material,order)=>{const o=mesh(parent,new T.SphereGeometry(1,20,14),material,order);o.position.set(...position);o.scale.set(...scale);return o;};
 const bodyGeometry=new T.PlaneGeometry(815.1,815.1,24,24),bp=bodyGeometry.attributes.position;
 for(let i=0;i<bp.count;i++)bp.setXYZ(i,20+407.55+bp.getX(i),120+407.55-bp.getY(i),0);
 const bodyBase=bp.array.slice();
 const bodyMaterial=new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide,
  uniforms:{art:{value:art},blinkArt:{value:blinkArt},blink:{value:0},glow:{value:0},opacity:{value:1},workGaze:{value:new T.Vector2(.8,.3)}},
  vertexShader:'varying vec2 artUV;void main(){artUV=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`uniform sampler2D art;uniform sampler2D blinkArt;uniform float blink;uniform float glow;uniform float opacity;varying vec2 artUV;
   ${samiWorkGazeShader}
   void main(){vec4 c=texture2D(art,artUV);vec2 p=vec2(artUV.x,1.-artUV.y)*1254.;
   c.rgb=workEyes(p,c.rgb);
   float eyes=max(1.-smoothstep(.84,1.,length((p-vec2(643.,612.))/vec2(91.,111.))),1.-smoothstep(.84,1.,length((p-vec2(853.,602.))/vec2(68.,109.))));
   c.rgb=mix(c.rgb,texture2D(blinkArt,artUV).rgb,eyes*blink);
   float face=(1.-smoothstep(.35,1.2,length((p-vec2(840.,630.))/vec2(450.,480.))));
   c.rgb=mix(c.rgb,vec3(.64,.86,1.),face*glow*.1*smoothstep(.35,.85,c.r));c.a*=opacity;if(c.a<.003)discard;gl_FragColor=c;
   #include <colorspace_fragment>
  }`});materialSet.add(bodyMaterial);mesh(upper,bodyGeometry,bodyMaterial,10);
 const costume=createSamiWorkCostume(T);upper.add(costume.group);
 // Sample the very same face through the lens at a larger scale. The glass
 // rim/highlight are drawn by the props module, in front of this optical layer.
 const lensMaterial=new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide,
  uniforms:{art:{value:art},blinkArt:{value:blinkArt},blink:{value:0},lensCenter:{value:new T.Vector2()},bodyDown:{value:0},amount:{value:0},workGaze:bodyMaterial.uniforms.workGaze},
  vertexShader:'varying vec2 point;void main(){point=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`uniform sampler2D art;uniform sampler2D blinkArt;uniform float blink;uniform vec2 lensCenter;uniform float bodyDown;uniform float amount;varying vec2 point;
   ${samiWorkGazeShader}
   void main(){vec2 p=(lensCenter+point/1.55-vec2(20.,120.+bodyDown))/.65;vec2 uv=vec2(p.x/1254.,1.-p.y/1254.);vec4 c=texture2D(art,uv);
   c.rgb=workEyes(p,c.rgb);
   float eyes=max(1.-smoothstep(.84,1.,length((p-vec2(643.,612.))/vec2(91.,111.))),1.-smoothstep(.84,1.,length((p-vec2(853.,602.))/vec2(68.,109.))));c.rgb=mix(c.rgb,texture2D(blinkArt,uv).rgb,eyes*blink);c.a*=amount;gl_FragColor=c;
   #include <colorspace_fragment>
  }`});materialSet.add(lensMaterial);const magnifiedEye=mesh(group,new T.CircleGeometry(63,48),lensMaterial,34);magnifiedEye.scale.y=.9;

 // The rounded sleeves are swept along a cubic path into the glove cuff.
 function arm(order){
  const segments=24,sides=12,g=new T.BufferGeometry(),a=new Float32Array((segments+1)*(sides+1)*3),colors=new Float32Array(a.length),blend=new Float32Array((segments+1)*(sides+1)),indices=[];
  for(let i=0;i<segments;i++)for(let j=0;j<sides;j++){const n=i*(sides+1)+j,b=n+sides+1;indices.push(n,b,n+1,b,b+1,n+1);}
  for(let i=0;i<=segments;i++)for(let j=0;j<=sides;j++){const t=Math.min(1,i/segments/.16);blend[i*(sides+1)+j]=t*t*(3-2*t);const shade=.55+.45*Math.pow(Math.max(0,Math.sin(j/sides*Math.PI*2)),.7),colorIndex=(i*(sides+1)+j)*3;colors[colorIndex]=colors[colorIndex+1]=colors[colorIndex+2]=shade;}
  g.setAttribute('position',new T.BufferAttribute(a,3));g.setAttribute('color',new T.BufferAttribute(colors,3));g.setAttribute('armBlend',new T.BufferAttribute(blend,1));g.setIndex(indices);const tube=mesh(group,g,sleeveMaterial,order);
  const shoulder=sphere(group,[0,0,130],[21,22,19],ivory,order);
  const hand=new T.Group();hand.scale.setScalar(1.12);group.add(hand);
  sphere(hand,[0,0,0],[33,23,24],gloveMaterial,order+1);
  sphere(hand,[-28,1,-1],[15,25,25],gloveMaterial,order+1);
  // Fingers point across the keys, with separate knuckles and tapered tips.
  const fingers=[];for(let i=0;i<4;i++){
   const f=new T.Group();f.position.set(12,-14+i*9,5+(i===0?3:0));hand.add(f);
   sphere(f,[10,0,0],[20-i*1.4,5.8,7],gloveMaterial,order+2);fingers.push(f);
  }
  sphere(hand,[0,19,12],[21,9,12],gloveMaterial,order+2).rotation.z=-.35;
  // A real edge grip for the case file: palm/fingers behind the folder and
  // a thumb over its front, rather than reusing the splayed typing glove.
  const fileHand=order===12?new T.Group():null;
  if(fileHand){
   fileHand.name='sami-case-file-support-hand';group.add(fileHand);
   sphere(fileHand,[0,0,-15],[26,22,21],gloveMaterial,22);
   sphere(fileHand,[-18,7,-12],[15,18,18],gloveMaterial,22);
   for(let i=0;i<4;i++){
    sphere(fileHand,[12+i*3,-13+i*9,-10],[18-i*1.4,6.5,9],gloveMaterial,22).rotation.z=-.35;
   }
   sphere(fileHand,[19,-17,12],[13,20,11],gloveMaterial,25).rotation.z=.55;
   sphere(fileHand,[25,-25,12],[10,11,10],gloveMaterial,25);
  }
  const cloth=new T.Color(0x947550),enamel=new T.Color(0xf8f0df);
  return {update(points,wrist,angle,time,typing,opacity,detective=0){
   const [p0,p1,p2,p3]=points,attr=g.attributes.position;
   for(let i=0;i<=segments;i++){const t=i/segments,u=1-t;
    const x=u*u*u*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t*t*t*p3[0],y=u*u*u*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t*t*t*p3[1];
    const dx=3*u*u*(p1[0]-p0[0])+6*u*t*(p2[0]-p1[0])+3*t*t*(p3[0]-p2[0]),dy=3*u*u*(p1[1]-p0[1])+6*u*t*(p2[1]-p1[1])+3*t*t*(p3[1]-p2[1]);const n=Math.hypot(dx,dy)||1;
    for(let j=0;j<=sides;j++){const phi=j/sides*Math.PI*2,r=22-t*6,side=Math.cos(phi)*r;attr.setXYZ(i*(sides+1)+j,x-dy/n*side,y+dx/n*side,130+Math.sin(phi)*r);
     const shade=.55+.45*Math.pow(Math.max(0,Math.sin(phi)),.7),wool=detective*(1-Math.max(0,Math.min(1,(t-.58)/.1))),colorIndex=(i*(sides+1)+j)*3;
     for(let c=0;c<3;c++){const key=['r','g','b'][c];colors[colorIndex+c]=shade*((1-wool)+wool*cloth[key]/enamel[key]);}
    }
   }attr.needsUpdate=true;g.attributes.color.needsUpdate=true;
   hand.position.set(wrist[0],wrist[1],180);hand.rotation.z=angle;
   // The far sleeve can pass behind the torso/desk, but its glove rests on
   // the keyboard or file and must draw above that surface in both scenes.
   if(order===12){tube.renderOrder=detective>.02?12:27;hand.traverse(part=>{if(part.isMesh)part.renderOrder=31;});}
   fingers.forEach((f,i)=>{f.rotation.y=Math.sin(time*16+i*1.7)*.12*typing;f.position.y=-14+i*9+Math.max(0,Math.sin(time*15+i*1.9))*4*typing;});
   tube.visible=opacity>.001;hand.visible=opacity>.001&&(!fileHand||detective<.5);
   if(fileHand){fileHand.visible=opacity>.001&&detective>=.5;fileHand.position.set(wrist[0],wrist[1],180);fileHand.rotation.z=-.08;}
  }};
 }
 const arms=[arm(12),arm(30)];
 const bootMaterial=new T.MeshBasicMaterial({map:originalArt,transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide});materialSet.add(bootMaterial);
 const boots=[0,1].map(i=>{
  const b=new T.Group();group.add(b);
  // Reuse the actual approved orange boot rather than approximating its shape.
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-80,-72,0,80,-72,0,80,42,0,-80,42,0],3));
  g.setAttribute('uv',new T.Float32BufferAttribute([640/1254,1-975/1254,1015/1254,1-975/1254,1015/1254,1-1242/1254,640/1254,1-1242/1254],2));g.setIndex([0,1,2,0,2,3]);mesh(b,g,bootMaterial,13);
  return {b};
 });
 const mix=(a,b,t)=>a+(b-a)*t;
 function update({time=0,still=false,pose={},anchors={},blink=0}){
  const turn=pose.turn||0,seated=pose.seated||0;group.visible=turn>.001;if(!group.visible)return;
  // The hips land on the cushion while both knees bend forward.
  const breath=still?0:Math.sin(time*1.8)*2.2,bob=still?0:Math.sin(time*12)*4*(pose.walk||0);
  const down=seatDrop(seated)+breath+bob;upper.position.set(0,down,0);
  for(let i=0;i<bp.count;i++){const k=i*3,[x,y]=seatedPoint(bodyBase[k],bodyBase[k+1],seated);bp.setXYZ(i,x,y,bodyBase[k+2]);}bp.needsUpdate=true;
  bodyMaterial.uniforms.blink.value=blink;bodyMaterial.uniforms.glow.value=(pose.lid||0)*(pose.laptop||0);bodyMaterial.uniforms.opacity.value=turn;
  bodyMaterial.uniforms.workGaze.value.set(.8,(pose.detective||0)>.1?1.15:.3);
  costume.update({time,still,pose,deform:seatedPoint});
  for(const material of materialSet)if(material!==bodyMaterial)material.opacity=turn;
  magnifiedEye.visible=(pose.detective||0)>.01;const lc=anchors.lensCenter||[454,555,175];magnifiedEye.position.set(lc[0],lc[1],174);magnifiedEye.scale.set(pose.detective||0,(pose.detective||0)*.9,1);
  lensMaterial.uniforms.lensCenter.value.set(lc[0],lc[1]);lensMaterial.uniforms.bodyDown.value=down;lensMaterial.uniforms.blink.value=blink;lensMaterial.uniforms.amount.value=(pose.detective||0)*turn;
  const typing=still?0:pose.typing||0,inspect=still?0:pose.inspect||0;
  const tapA=Math.sin(time*12)*5*typing,tapB=Math.sin(time*12+Math.PI)*5*typing;
  let far=anchors.typingRight||[750,790],near=anchors.typingLeft||[685,805];
  const working=Math.max(pose.laptop||0,pose.detective||0);
  const restA=[630,850+down],restB=[430,885+down];
  far=[mix(restA[0],far[0],working),mix(restA[1],far[1]+tapB,working)];
  near=[mix(restB[0],near[0],working),mix(restB[1],near[1]+tapA,working)];
  if(pose.detective){const grip=anchors.magnifierGrip||[374,645],file=anchors.fileGrip||[697,778];near=[mix(near[0],grip[0],pose.detective),mix(near[1],grip[1],pose.detective)];far=[mix(far[0],file[0],pose.detective),mix(far[1],file[1],pose.detective)];}
  if(pose.phase==='open-laptop'||pose.phase==='close-laptop'){
   const reach=Math.sin(Math.PI*(pose.phaseProgress||0));far=[mix(far[0],835,reach),mix(far[1],530,reach)];
  }
  const detecting=pose.detective||0;
  // Keep the elbow tucked beside the torso, with the forearm rising into
  // the lower-edge grip. The shoulder remains attached to the same artwork.
  arms[0].update([[605,670+down],[mix(655,618,detecting),mix(700,770,detecting)+down],[far[0]-mix(85,48,detecting),far[1]+mix(15,26,detecting)],far],far,detecting?-.9:-.13,time+1,typing,turn,detecting);
  arms[1].update([[355,666+down],[320,745+down],[mix(near[0]-100,400,detecting),near[1]+mix(22,65,detecting)],near],near,detecting?-.65:-.05,time,typing,turn,detecting);
  const legs=seatedLegs(seated);boots.forEach(({b},i)=>{
   const stride=still?0:Math.sin(time*12+i*Math.PI)*28*(pose.walk||0);
   const foot=[legs[i].foot[0],legs[i].foot[1]+breath+bob-Math.max(0,stride)*.55,25];b.position.set(foot[0]+stride,foot[1],foot[2]);b.rotation.z=still?0:Math.sin(time*12+i*Math.PI)*.09*(pose.walk||0);
  });
 }
 return {group,update,dispose(){if(disposed)return;disposed=true;costume.dispose();for(const g of geometrySet)g.dispose();for(const m of materialSet)m.dispose();group.clear();}};
}

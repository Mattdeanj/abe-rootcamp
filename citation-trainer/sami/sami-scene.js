import * as T from './vendor/three/three.module.min.js';
import {createSamiWorkDirector} from './sami-work-director.js';
import {createSamiWorkProps} from './sami-work-props.js';
import {createSamiWorkCharacter} from './sami-work-character.js';
import {poseAt,handPoint,smooth} from './sami-rig.js';
import {createSamiArms} from './sami-arms.js';
import {samiFaceShader,createSamiFaceUniforms,updateSamiFaceUniforms} from './sami-face.js';
import {createSamiWater} from './sami-water.js';
import {createSamiFluid,createSamiFluidUniforms,updateSamiFluidUniforms,samiFluidShader} from './sami-fluid.js';

// Approved artwork on articulated cutout layers, not a reconstructed character.
const SIZE=1254;
export async function createSamiScene(canvas){
 const textures=[];let renderer;
 try{
  const loader=new T.TextureLoader();
  const load=async name=>{const texture=await loader.loadAsync(new URL(`./assets/${name}`,import.meta.url).href);textures.push(texture);texture.colorSpace=T.SRGBColorSpace;texture.anisotropy=4;return texture;};
  const loaded=await Promise.allSettled([load('sami-3d-reference.webp'),load('sami-blink.webp'),load('sami-face-cleanplate.webp'),load('sami-work-three-quarter.webp'),load('sami-work-blink.webp')]);
  const failure=loaded.find(r=>r.status==='rejected');if(failure)throw failure.reason;
  const [art,blinkArt,facePlate,workArt,workBlinkArt]=loaded.map(r=>r.value);
  renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true,powerPreference:'low-power'});
  renderer.setClearColor(0xffffff,0);renderer.setPixelRatio(Math.min(devicePixelRatio||1,2));renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.NoToneMapping;
  const scene=new T.Scene(),camera=new T.OrthographicCamera(0,SIZE,0,SIZE,.1,3000);camera.position.set(0,0,1600);
  scene.add(new T.HemisphereLight(0xffffff,0x777777,2));
  const light=new T.DirectionalLight(0xffffff,2.5);light.position.set(100,-400,1400);scene.add(light);
  const standing=new T.Group();scene.add(standing);
  const vertexShader=`varying vec2 artUV;void main(){artUV=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`;
  const fragmentShader=`
   uniform sampler2D art;uniform sampler2D blinkArt;uniform float layer;uniform float working;uniform float leftPalmVisibility;uniform float opacity;
   varying vec2 artUV;
   ${samiFaceShader}
   ${samiFluidShader}
   void main(){
    vec2 p=vec2(artUV.x,1.-artUV.y)*1254.;
    float leftEdge=328.+clamp(p.y-480.,0.,250.)*.19+10.*smoothstep(560.,620.,p.y);
    float left=(1.-smoothstep(leftEdge-1.,leftEdge+1.,p.x))*(1.-smoothstep(706.,716.,p.y));
    float edge=979.-(p.y-500.)*.34-5.*smoothstep(640.,705.,p.y)*(1.-smoothstep(780.,850.,p.y));
    float right=smoothstep(edge-1.,edge+1.,p.x)*smoothstep(390.,402.,p.y)*(1.-smoothstep(944.,954.,p.y));
    vec4 color=texture2D(art,artUV);
    float feet=smoothstep(1000.,1003.,p.y);
    // A narrow mask isolates the file above its entry point in the crown.
    float fileAxis=849.-p.y*.46;
    float fileRadius=mix(57.,19.,smoothstep(250.,277.,p.y));
    float file=(1.-smoothstep(fileRadius-1.,fileRadius+1.,abs(p.x-fileAxis)))*(1.-smoothstep(341.,347.,p.y));
    // The painted drops are replaced by detached droplets with a finite fall
    // and splash. Keep the metal nozzle and its turquoise rim intact.
    color.a*=1.-smoothstep(1169.,1173.,p.x)*smoothstep(454.,458.,p.y)*(1.-smoothstep(557.,561.,p.y));
    if(layer<.5){
     color.a*=(1.-max(left,right))*(1.-feet)*(1.-file);
     color.rgb=samiFace(p,color.rgb);
    }else if(layer<1.5){
     float cuffEdge=331.-41.*smoothstep(380.,420.,p.y);
     color.a*=left*(1.-smoothstep(499.,505.,p.y))*(1.-smoothstep(cuffEdge-1.,cuffEdge+1.,p.x))*leftPalmVisibility;
    }
    else if(layer<2.5){
     float gloveEdge=972.-20.*(1.-smoothstep(695.,750.,p.y));
     color.a*=right*max(smoothstep(gloveEdge-2.,gloveEdge+2.,p.x),smoothstep(839.,845.,p.y));
     float tool=max(1.-smoothstep(616.,629.,p.y),smoothstep(1038.,1046.,p.x)*(1.-smoothstep(682.,692.,p.y)));
     tool=max(tool,smoothstep(1010.,1014.,p.x)*(1.-smoothstep(681.,685.,p.y)));
     tool=max(tool,smoothstep(846.,850.,p.y));
     // Tiny turquoise sections between the gripping fingers belong to the
     // instrument, which is absent from the working poses.
     tool=max(tool,step(color.r*1.4+.02,min(color.g,color.b)));
     color.a*=1.-working*tool;
     color.rgb=samiFluid(p,color.rgb);
    }else if(layer<4.5){
     color.a*=feet*(layer<3.5?1.-step(630.,p.x):step(630.,p.x));
    }else{color.a*=file;}
    color.a*=opacity;if(color.a<.003)discard;
    gl_FragColor=color;
    #include <colorspace_fragment>
   }`;
  const layers=[0,1,2,3,4,5].map(layer=>{
   const geometry=new T.PlaneGeometry(SIZE,SIZE,80,80),positions=geometry.attributes.position;
   for(let i=0;i<positions.count;i++){positions.setX(i,positions.getX(i)+SIZE/2);positions.setY(i,SIZE/2-positions.getY(i));}
   const base=positions.array.slice();
   const material=new T.ShaderMaterial({uniforms:{art:{value:art},blinkArt:{value:blinkArt},layer:{value:layer},working:{value:0},leftPalmVisibility:{value:0},opacity:{value:1},...createSamiFluidUniforms(),...createSamiFaceUniforms(facePlate)},vertexShader,fragmentShader,transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide});
   const mesh=new T.Mesh(geometry,material);mesh.frustumCulled=false;mesh.renderOrder=layer===0||layer>2?1:2;standing.add(mesh);return {mesh,base,positions,layer};
  });
  const props=createSamiWorkProps(T);scene.add(props.group);
  const workCharacter=createSamiWorkCharacter(T,{art:workArt,blinkArt:workBlinkArt,originalArt:art});scene.add(workCharacter.group);
  const director=createSamiWorkDirector();
  const water=createSamiWater(T);standing.add(water.group);const fluid=createSamiFluid();
  const arms=createSamiArms(T);standing.add(arms.group);
  let state='idle',clock=0,stateTime=0,work=0,waveStart=-100,nextWave=9,blinkAt=3.1,blinkStart=-10,lookX=0,lookY=0,targetX=0,targetY=0,disposed=false,lastPose=null,lastWorkPose=null,wasReadyWave=false,stageAspect=1,framingZoom=1;
  function frameScene(turn=0){
   // The side-view artwork is smaller in its source coordinates. Give the
   // desk a wider stage and match Sami's head size, not the furniture bounds.
   // Square legacy embeds still fit the complete scene without cropping.
   framingZoom=1+(Math.min(1.3,stageAspect)-1)*turn;
   const viewH=SIZE*Math.max(1,1/stageAspect)/framingZoom,viewW=viewH*stageAspect;
   camera.left=(SIZE-viewW)/2;camera.right=(SIZE+viewW)/2;
   camera.top=(SIZE-viewH)/2;camera.bottom=(SIZE+viewH)/2;camera.updateProjectionMatrix();
  }
  function draw(dt=0,still=false){
   if(disposed)return;dt=Number.isFinite(dt)?Math.max(0,Math.min(.25,dt)):0;clock+=dt;stateTime+=dt;const t=still?0:clock;
   const workPose=director.update(dt,still);lastWorkPose=workPose;
   const sideBlend=smooth(.3,.9,workPose.turn);
   work=Math.max(sideBlend,workPose.help);
   props.update({time:t,still,pose:workPose});
   frameScene(sideBlend);
   // Compensate for the camera move while the front pose fades: his visible
   // size stays constant instead of shrinking 22% on the way to the chair.
   const frontScale=1/framingZoom,frontOffset=SIZE/2*(1-frontScale);
   standing.scale.setScalar(frontScale);standing.position.set(frontOffset-180*sideBlend*frontScale,frontOffset-90*sideBlend*frontScale,0);standing.visible=sideBlend<.999;
   // Greeting starts only after the laptop is closed and Sami has returned.
   const readyWave=workPose.phase==='raise-greeting';
   if(readyWave&&!wasReadyWave)waveStart=clock;wasReadyWave=readyWave;
   if(!still&&state==='idle'&&clock>nextWave){waveStart=clock;nextWave=clock+18+Math.random()*10;}
   if(!still&&clock>blinkAt){blinkStart=clock;blinkAt=clock+3.4+Math.random()*3;}
   const age=clock-blinkStart,blink=still?0:age>=0&&age<.2?Math.sin(age/.2*Math.PI):0;
   lookX=still?0:T.MathUtils.damp(lookX,targetX,6,dt);lookY=still?0:T.MathUtils.damp(lookY,targetY,6,dt);
   const standingState=workPose.activeWork?'idle':state;
   const pose=poseAt({time:t,state:standingState,stateTime,waveAge:clock-waveStart,work:0,still});
   if(workPose.walk&&!still){pose.footLeft+=Math.sin(t*12)*.16*workPose.walk;pose.footRight-=Math.sin(t*12)*.16*workPose.walk;pose.bounce+=Math.abs(Math.sin(t*12))*8*workPose.walk;}
   if(workPose.help){const h=workPose.help,hand=pose.hands[1],grip=props.anchors.helpGrip;
    hand.wrist=hand.wrist.map((v,i)=>T.MathUtils.lerp(v,grip[i]+(i===0?-24:66),h));hand.angle=T.MathUtils.lerp(hand.angle,-.35,h);
    pose.curves[1]=[[867,720],[935,875],[780,990],hand.wrist];
   }lastPose=pose;
   const moveBody=(px,py)=>{const upper=1-smooth(955,1020,py);return [px+(px-650)*pose.breath*.003*upper+(py-980)*pose.lean*upper,py-pose.breath*3*upper-pose.bounce];};
   const barrel=moveBody(...handPoint(pose.hands[1],1084,632));
   const barrelAxis=moveBody(...handPoint(pose.hands[1],1094,632));
   const fluidState=fluid.update({dt,angle:Math.atan2(barrelAxis[1]-barrel[1],barrelAxis[0]-barrel[0]),position:barrel,still,enabled:work<.02});
   for(const {mesh,base,positions,layer} of layers){
    const uniforms=mesh.material.uniforms;uniforms.working.value=work;uniforms.opacity.value=1-sideBlend;uniforms.leftPalmVisibility.value=pose.leftPalmVisibility??1;updateSamiFluidUniforms(uniforms,fluidState);
    mesh.renderOrder=layer===2&&workPose.help>.01?38:layer===0||layer>2?1:2;
    updateSamiFaceUniforms(uniforms,{time:t,state,stateTime,gazeX:lookX,gazeY:lookY,blink,still});
    for(let i=0;i<positions.count;i++){
     const k=i*3,x=base[k],y=base[k+1];let px=x,py=y;
     if(layer===1){
      [px,py]=handPoint(pose.hands[0],x,y);
     }else if(layer===2){
      [px,py]=handPoint(pose.hands[1],x,y);
     }else if(layer===5){
      const dx=x-689,dy=y-344,a=pose.fileAngle||0;
      px=689+dx*Math.cos(a)-dy*Math.sin(a);py=344+dx*Math.sin(a)+dy*Math.cos(a);
     }else if(layer>2){
      const pivot=layer===3?[450,1002]:[762,1025],a=layer===3?pose.footLeft:pose.footRight,dx=x-pivot[0],dy=y-pivot[1];
      px=pivot[0]+dx*Math.cos(a)-dy*Math.sin(a);py=pivot[1]+dx*Math.sin(a)+dy*Math.cos(a);
     }
     [px,py]=moveBody(px,py);
     positions.setXYZ(i,px,py,layer);
    }
    positions.needsUpdate=true;
   }
   arms.update(pose.curves,moveBody,pose);
   arms.group.traverse(o=>{if(o.isMesh){o.material.opacity=o.renderOrder===2.1?o.material.opacity*(1-sideBlend):1-sideBlend;}});
   workCharacter.update({time:t,still,pose:{...workPose,turn:sideBlend},anchors:props.anchors,blink});
   const tip=moveBody(...handPoint(pose.hands[1],1190,463));
   water.update({time:clock,dt,still,enabled:work<.02,tip:[...tip,5]});
   renderer.render(scene,camera);
  }
  return {
   setState(next){if(next===state)return;state=next;stateTime=0;director.setState(next);},
   wave(){if(['idle','waiting','complete'].includes(state)&&clock-waveStart>=2.8){waveStart=clock;nextWave=clock+22;}},look(x,y){targetX=T.MathUtils.clamp(Number.isFinite(x)?x:0,-1,1);targetY=T.MathUtils.clamp(Number.isFinite(y)?y:0,-1,1);},draw,
   resize(w,h){w=Math.max(1,w);h=Math.max(1,h);renderer.setSize(w,h,false);stageAspect=w/h;frameScene(smooth(.3,.9,lastWorkPose?.turn||0));},
   dispose(){if(disposed)return;disposed=true;for(const {mesh} of layers){mesh.geometry.dispose();mesh.material.dispose();}props.dispose();workCharacter.dispose();water.dispose();arms.dispose();for(const texture of textures)texture.dispose();renderer.dispose();},
   stats(){return {calls:renderer.info.render.calls,triangles:renderer.info.render.triangles,geometries:renderer.info.memory.geometries,state,gaze:{x:lookX,y:lookY,targetX,targetY},wave:lastPose?.wave||0,pose:lastPose?structuredClone(lastPose):null,workScene:lastWorkPose?{...lastWorkPose}:null,fluid:fluid.stats(),activeDrops:water.stats()};}
  };
 }catch(error){for(const texture of textures)texture.dispose();renderer?.dispose();throw error;}
}

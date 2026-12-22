// Syringe-local liquid, driven by the displayed hand rather than an animation
// clock. Artwork coordinates are x right / y down; angles are clockwise.
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const finite=(v,fallback=0)=>Number.isFinite(v)?v:fallback;
export const SAMI_BARREL_ANGLE=Math.atan2(.385,.923);
const GRAVITY=780,MAX_TILT=.94,FREQUENCY=7,DAMPING=5.6;
const point=p=>[finite(p?.[0]),finite(p?.[1])];

export function createSamiFluid(){
 let tilt=-SAMI_BARREL_ANGLE,speed=0,previous=null,velocity=[0,0],acceleration=[0,0],active=true;
 const equilibrium=(angle,ax=0,ay=0)=>{
  // Effective gravity is gravity minus the barrel's acceleration. A normal
  // perpendicular to that vector is the level surface in world coordinates.
  const theta=SAMI_BARREL_ANGLE+angle,gx=-ax,gy=Math.max(GRAVITY*.3,GRAVITY-ay);
  const across=gx*Math.cos(theta)+gy*Math.sin(theta),along=-gx*Math.sin(theta)+gy*Math.cos(theta);
  return clamp(-Math.atan2(across,Math.max(GRAVITY*.15,along)),-MAX_TILT,MAX_TILT);
 };
 const snapshot=()=>({slope:Math.tan(tilt),level:16,
  // Curvature follows residual surface velocity and dies away at rest.
  wave:clamp(speed*2,-2.5,2.5),enabled:active?1:0,tilt,speed,
  acceleration:[...acceleration]});
 return {
  update({dt=0,angle=0,position=[0,0],still=false,enabled=true}={}){
   angle=finite(angle);position=point(position);active=!!enabled;
   // Discontinuous/paused poses and background-tab gaps start from gravity
   // equilibrium. They cannot impart a fictitious high-speed impulse on resume.
   if(still||!enabled||!previous||!Number.isFinite(dt)||dt<=0||dt>.12){
    tilt=equilibrium(angle);speed=0;previous=position;velocity=[0,0];acceleration=[0,0];
    return snapshot();
   }
   const velocityBlend=1-Math.exp(-dt/.06),accelerationBlend=1-Math.exp(-dt/.10);
   for(let i=0;i<2;i++){
    const measured=clamp((position[i]-previous[i])/dt,-600,600);
    const next=velocity[i]+(measured-velocity[i])*velocityBlend;
    const measuredAcceleration=clamp((next-velocity[i])/dt,-GRAVITY*.8,GRAVITY*.8);
    acceleration[i]+=(measuredAcceleration-acceleration[i])*accelerationBlend;velocity[i]=next;
   }
   previous=position;
   const target=equilibrium(angle,...acceleration),steps=Math.max(1,Math.ceil(dt*120)),h=dt/steps;
   for(let i=0;i<steps;i++){
    speed+=((target-tilt)*FREQUENCY*FREQUENCY-DAMPING*speed)*h;
    tilt+=speed*h;
    if(Math.abs(tilt)>MAX_TILT){tilt=clamp(tilt,-MAX_TILT,MAX_TILT);speed=0;}
   }
   return snapshot();
  },
  stats:snapshot
 };
}

export function createSamiFluidUniforms(){
 return {samiFluidSlope:{value:-Math.tan(SAMI_BARREL_ANGLE)},samiFluidLevel:{value:16},samiFluidWave:{value:0},samiFluidEnabled:{value:1}};
}

export function updateSamiFluidUniforms(uniforms,state){
 uniforms.samiFluidSlope.value=state.slope;uniforms.samiFluidLevel.value=state.level;
 uniforms.samiFluidWave.value=state.wave;uniforms.samiFluidEnabled.value=state.enabled;
}

// Call only on the artwork's syringe/hand layer. Recoloring is confined to the
// existing cyan barrel pixels; dark scale markings, glass outline and gripping
// fingers retain their original colors. No texture displacement/alpha change.
export const samiFluidShader=`
uniform float samiFluidSlope;
uniform float samiFluidLevel;
uniform float samiFluidWave;
uniform float samiFluidEnabled;
vec3 samiFluid(vec2 p,vec3 color){
 vec2 q=p-vec2(1084.,632.);
 float u=dot(q,vec2(.923,.385)),v=dot(q,vec2(-.385,.923));
 float cyan=smoothstep(.055,.15,min(color.g,color.b)-color.r);
 float unmarked=smoothstep(.16,.29,max(color.g,color.b));
 float barrel=(1.-smoothstep(23.,30.,abs(u)))*smoothstep(-14.,-9.,v)*(1.-smoothstep(91.,96.,v));
 float mask=barrel*cyan*unmarked*samiFluidEnabled;
 float surface=samiFluidLevel+u*samiFluidSlope+samiFluidWave*(1.-u*u/900.);
 float depth=v-surface;
 float liquid=smoothstep(-.9,.9,depth);
 float light=dot(color,vec3(.2126,.7152,.0722));
 vec3 glass=vec3(.29+.52*light,.30+.52*light,.30+.52*light);
 vec3 filled=color+vec3(.015,.025,.03);
 vec3 result=mix(glass,filled,liquid);
 // A narrow meniscus reflects the original glass highlight without moving
 // black graduations or drawing a bright stripe across the glove.
 float rim=1.-smoothstep(.35,1.7,abs(depth));
 result+=vec3(.10,.16,.18)*rim;
 return mix(color,result,mask);
}
`;

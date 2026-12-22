// Facial patches reuse the approved artwork's own pupils, highlights and brows.
// Coordinates are image pixels, y down; incoming gaze is x right / y up.
const clamp=(value,min,max)=>Math.max(min,Math.min(max,Number.isFinite(value)?value:0));
const smooth=(a,b,x)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t);};
const pulse=(time,start,hold,ramp=.22)=>smooth(start,start+ramp,time)*(1-smooth(start+ramp+hold,start+2*ramp+hold,time));

export function samiFacePose({time=0,state='idle',stateTime=0,gazeX=0,gazeY=0,blink=0,still=false}={}){
 if(still)return {gazeX:0,gazeY:0,blink:0,mouth:state==='waiting'||state==='attention'?1:0,browLeft:0,browRight:0};
 const t=Math.max(0,Number.isFinite(time)?time:0),age=Math.max(0,Number.isFinite(stateTime)?stateTime:0);
 let mouth=pulse(t%13.1,8.6,1.35),lift=pulse(t%11.7,4.3,.5)*6;
 if(state==='waiting')mouth=pulse(age%7.8,.45,4.1);
 if(state==='analyzing')mouth=pulse(age%8.6,1.2,2.6);
 if(state==='searching')mouth=pulse(age%9.4,2.4,1.8);
 if(state==='attention')mouth=1;
 if(state==='complete'){mouth*=smooth(1.4,2.1,age);lift+=8*(1-smooth(.75,1.5,age));}
 const gx=clamp(gazeX,-1,1),gy=clamp(gazeY,-1,1);
 return {gazeX:gx,gazeY:gy,blink:clamp(blink,0,1),mouth:clamp(mouth,0,1),
  browLeft:-lift-gy*2+(state==='attention'?-9:0),
  browRight:-lift*.8-gy*2+(state==='attention'?2:0)+(state==='waiting'?-pulse(age%6.9,2.4,.9)*5:0)};
}

export function createSamiFaceUniforms(plate){
 return {samiFacePlate:{value:plate},samiGaze:{value:{x:0,y:0}},samiBlink:{value:0},samiMouth:{value:0},samiBrow:{value:{x:0,y:0}}};
}

export function updateSamiFaceUniforms(uniforms,options){
 const face=samiFacePose(options);
 uniforms.samiGaze.value.x=face.gazeX;uniforms.samiGaze.value.y=face.gazeY;
 uniforms.samiBlink.value=face.blink;uniforms.samiMouth.value=face.mouth;
 uniforms.samiBrow.value.x=face.browLeft;uniforms.samiBrow.value.y=face.browRight;
 return face;
}

// Embed after declarations of sampler2D art and blinkArt. Call only on body:
// color.rgb = samiFace(p, color.rgb), where p = vec2(uv.x,1.-uv.y)*1254.
export const samiFaceShader=`
uniform sampler2D samiFacePlate;
uniform vec2 samiGaze;
uniform vec2 samiBrow;
uniform float samiBlink;
uniform float samiMouth;
vec2 samiFaceUV(vec2 p){return vec2(p.x/1254.,1.-p.y/1254.);}
float samiOval(vec2 p,vec2 center,vec2 radius,float feather){
 return 1.-smoothstep(1.-feather,1.+feather,length((p-center)/radius));
}
vec3 samiEye(vec2 p,vec3 base,vec2 eyeCenter,vec2 pupilCenter){
 float eyePatch=samiOval(p,eyeCenter,vec2(78.,99.),.08);
 vec3 clean=texture2D(samiFacePlate,samiFaceUV(p)).rgb;
 base=mix(base,clean,eyePatch);
 // Keep the source glossy pupil pixels, recenter them, then move inside the
 // whites. The physical black eye rims never move with the pointer.
 vec2 target=eyeCenter+vec2(samiGaze.x*15.,3.-samiGaze.y*14.);
 vec2 source=p-target+pupilCenter;
 vec2 d=source-pupilCenter;
 d.x+=d.y*.19;
 float pupil=1.-smoothstep(.965,1.015,length(d/vec2(42.,62.)));
 vec2 inner=p-eyeCenter;inner.x+=inner.y*.12;
 float inside=1.-smoothstep(.955,1.005,length(inner/vec2(59.,79.)));
 vec3 sourceColor=texture2D(art,samiFaceUV(source)).rgb;
 base=mix(base,sourceColor,pupil*inside);
 vec3 closed=texture2D(blinkArt,samiFaceUV(p)).rgb;
 return mix(base,closed,samiBlink*eyePatch);
}
vec3 samiEyebrow(vec2 p,vec3 base,vec2 center,vec2 radius,float offset){
 float region=samiOval(p,center, radius+vec2(6.,10.),.16);
 base=mix(base,texture2D(samiFacePlate,samiFaceUV(p)).rgb,region);
 vec2 source=p-vec2(0.,offset);
 vec3 brow=texture2D(art,samiFaceUV(source)).rgb;
 float shape=samiOval(source,center,radius,.06);
 float dark=1.-smoothstep(.33,.60,max(brow.r,max(brow.g,brow.b)));
 return mix(base,brow,shape*dark);
}
vec3 samiFace(vec2 p,vec3 original){
 // Restrict edits to interior face regions; silhouette, limbs, material
 // highlights and transparent background always come from approved art.
 vec3 color=original;
 if(p.y>412.&&p.y<648.){
  if(p.x>463.&&p.x<641.)color=samiEye(p,color,vec2(551.,519.),vec2(570.,539.));
  if(p.x>689.&&p.x<867.)color=samiEye(p,color,vec2(778.,538.),vec2(786.,556.));
 }
 if(p.y>322.&&p.y<452.){
  if(p.x>479.&&p.x<620.)color=samiEyebrow(p,color,vec2(550.,386.),vec2(58.,34.),samiBrow.x);
  if(p.x>744.&&p.x<871.)color=samiEyebrow(p,color,vec2(808.,406.),vec2(52.,34.),samiBrow.y);
 }
 float mouth=samiOval(p,vec2(651.,692.),vec2(145.,85.),.09);
 color=mix(color,texture2D(samiFacePlate,samiFaceUV(p)).rgb,mouth*samiMouth);
 return color;
}
`;

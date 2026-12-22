// Image-coordinate rig: x right, y down. Rigid artwork gloves attach to short,
// smooth arm curves; the approved tooth and facial proportions stay unchanged.
export const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
export const smooth=(a,b,v)=>{const t=clamp((v-a)/(b-a));return t*t*(3-2*t);};
const mix=(a,b,t)=>a+(b-a)*t;
const rotate=(p,pivot,target,a)=>{const x=p[0]-pivot[0],y=p[1]-pivot[1];return [target[0]+x*Math.cos(a)-y*Math.sin(a),target[1]+x*Math.sin(a)+y*Math.cos(a)];};
export function waveAmount(age){
 if(age<0||age>=2.8)return 0;
 return smooth(0,.65,age)*(1-smooth(1.9,2.8,age));
}
// A finite gesture settles back into the same neutral pose between episodes.
const episode=(time,period,start,duration)=>{const p=(time%period-start)/duration;return p>0&&p<1?{p,envelope:Math.sin(Math.PI*p)**2}:{p:0,envelope:0};};
export function poseAt({time=0,state='idle',stateTime=0,waveAge=100,work=0,still=false}={}){
 const t=still?0:time,age=still?100:waveAge;
 work=clamp(work);
 const wave=waveAmount(age),waving=wave*(1-work);
 const attention=state==='attention',waiting=state==='waiting',ready=state==='complete';
 const sway=still?0:Math.sin(t*(waiting?.8:1.15));
 const typing=still?0:Math.sin(t*9)*4;
 const bounce=ready&&!still&&stateTime<1.1?Math.sin(stateTime/1.1*Math.PI)*17:0;
 const rock=episode(t,17,3,4.2),file=episode(t,13,2.3,2.2),rightGesture=episode(t,13,4,3.1);
 const rockAngle=still?0:rock.envelope*Math.sin(rock.p*Math.PI*2)*.036*(1-work*.65);
 const foot=(period,start,duration,sign)=>{
  const e=episode(t,period,start,duration);
  return still?0:e.envelope*Math.sin(e.p*Math.PI*2)*.062*sign;
 };
 const lerpPoint=(a,b,v)=>a.map((n,i)=>mix(n,b[i],v));
 // The rest glove is a true side profile, not a horizontally shrunken palm.
 // Artwork coordinates retain their original scale throughout every gesture.
 let leftHand={pivot:[210,479],wrist:[315+sway*2,810],angle:-Math.PI+.07,scaleX:1,scaleY:1};
 // Bury the sleeve roots inside the tooth silhouette. An exposed tube end
 // creates a sharp notch where the rounded shoulder should meet the body.
 const leftShoulder=[410,660];
 let leftCurve=[leftShoulder,[338,704],[315,755],leftHand.wrist];
 if(waving){
  const swing=Math.sin(Math.max(0,age-.65)*8.5)*smooth(.45,.9,age)*(1-smooth(1.75,2.2,age));
  const raisedWrist=[223+swing*23,488-swing*6];
  // Shoulder, elbow and forearm follow the same small arc. The waving hand
  // follows the forearm instead of independently sliding over a fixed arm.
  leftHand.wrist=lerpPoint(leftHand.wrist,raisedWrist,waving);
  leftHand.wrist[0]-=Math.sin(waving*Math.PI)*30;
  leftHand.angle=mix(leftHand.angle,swing*.13,waving);
  const raisedCurve=[[410+swing*1.5,660],[295+swing*9,662-swing*3],[248+swing*18,564-swing*4],raisedWrist];
  leftCurve=leftCurve.map((p,i)=>lerpPoint(p,raisedCurve[i],waving));
 }
 // Turn the side profile toward the viewer only near the top of the lift;
 // the open palm would otherwise sweep outside the canvas halfway up.
 let leftPalmVisibility=smooth(.86,.98,waving);
 if(attention){leftHand.wrist=[300,660];leftHand.angle=-.42;leftCurve=[leftShoulder,[340,720],[295,708],leftHand.wrist];leftPalmVisibility=1;}
 const leftWork=state==='analyzing'?[453,846]:[451,867+typing];
 leftHand.wrist=lerpPoint(leftHand.wrist,leftWork,work);leftHand.angle=mix(leftHand.angle,-Math.PI*2+1.72,work);
 // The elbow stays outside the tooth before the forearm returns to the
 // keyboard or clipboard, keeping the entire sleeve readable in silhouette.
 leftCurve=leftCurve.map((p,i)=>lerpPoint(p,[leftShoulder,[290,731],[320,865],leftHand.wrist][i],work));leftCurve[3]=leftHand.wrist;
 leftPalmVisibility=Math.max(leftPalmVisibility,smooth(.12,.65,work));
 // A small, occasional elbow lift rotates the entire syringe in the glove.
 // The attachment point and both arm controls move with it.
 const lift=still?0:rightGesture.envelope;
 const rx=sway*2+lift*8,ry=-lift*13;
 const rightAngle=still?0:Math.sin(t*1.1)*.012-lift*.08;
 const rightHand={pivot:[984,794],wrist:lerpPoint([984+rx,794+ry],state==='analyzing'?[890,877]:[880,889-typing],work),angle:mix(rightAngle,state==='analyzing'?0:-.1,work)};
 const rightCurve=[[867,720],lerpPoint([910+rx*.3,773+ry*.3],[972,788],work),lerpPoint([946+rx*.8,809+ry*.8],[932,846],work),rightHand.wrist];
 return {wave,bounce,leftPalmVisibility,
  hands:[leftHand,rightHand],curves:[leftCurve,rightCurve],
  breath:still?0:Math.sin(t*1.55),lean:(attention?-.017:waiting?sway*.012:sway*.002)+rockAngle,
  fileAngle:still?0:Math.sin(t*2.3)*.004+file.envelope*Math.sin(t*6)*.020+rockAngle*.35,
  footLeft:foot(11,1,1.3,1),footRight:foot(13,6,1.4,-1)};
}
export function handPoint(hand,x,y){return rotate([hand.pivot[0]+(x-hand.pivot[0])*(hand.scaleX??1),hand.pivot[1]+(y-hand.pivot[1])*(hand.scaleY??1)],hand.pivot,hand.wrist,hand.angle);}

// A drop detaches once, then follows gravity independently of the syringe.
// The finite splash ends cleanly; no permanently suspended drips or puddle.
export function dropletAt(age,origin,ground=1190){
 const duration=Math.sqrt(Math.max(0,ground-origin[1])*2/780),splash=age-duration;
 if(age<0||splash>.5)return {phase:'hidden'};
 if(splash<0)return {phase:'fall',x:origin[0]+age*5,y:origin[1]+390*age*age,stretch:1+age*.28};
 return {phase:'splash',x:origin[0]+duration*5,y:ground,progress:clamp(splash/.5)};
}

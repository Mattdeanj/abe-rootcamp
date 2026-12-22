// Eye movement for the three-quarter artwork. Preserve the enamel, black eye
// rims and the actual glossy pupils; only replace the white interior behind
// each pupil. Coordinates are source-image pixels, not screen coordinates.
export const samiWorkGazeShader=`
uniform vec2 workGaze;
vec2 workUV(vec2 p){return vec2(p.x/1254.,1.-p.y/1254.);}
vec3 workEye(vec2 p,vec3 base,vec2 eye,vec2 radius,vec2 pupil,vec2 pupilRadius){
 vec2 q=(p-eye)/radius;
 float inside=1.-smoothstep(.90,.97,length(q));
 if(inside<.001)return base;
 float edge=clamp(length(q),0.,1.);
 vec3 white=mix(vec3(.99,.99,1.),vec3(.88,.88,.89),edge*edge*.48);
 base=mix(base,white,inside);
 vec2 target=eye+vec2(workGaze.x*radius.x*.23,workGaze.y*radius.y*.24);
 vec2 source=p-target+pupil;
 float mask=(1.-smoothstep(.96,1.015,length((source-pupil)/pupilRadius)))*inside;
 return mix(base,texture2D(art,workUV(source)).rgb,mask);
}
vec3 workEyes(vec2 p,vec3 base){
 base=workEye(p,base,vec2(649.,628.),vec2(75.,94.),vec2(693.,642.),vec2(34.,65.));
 return workEye(p,base,vec2(869.,617.),vec2(52.,86.),vec2(893.,627.),vec2(29.,64.));
}
`;

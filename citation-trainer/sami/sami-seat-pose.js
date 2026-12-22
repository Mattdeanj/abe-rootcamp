// Sami's roots are his legs. Bend the intact artwork a little forward, without
// collapsing the lower body or adding a second pair of thin human shins.
const clamp=n=>Math.max(0,Math.min(1,Number.isFinite(n)?n:0));
export function seatedPoint(x,y,seated=0){
 const t=clamp((y-710)/195),bend=t*t*(3-2*t)*clamp(seated);
 return [x+bend*72,y-bend*16];
}
export const seatDrop=seated=>12*clamp(seated);
export function seatedLegs(seated=0){
 const down=seatDrop(seated);
 return [0,1].map(i=>{
  const root=seatedPoint(i?501:329,901,seated);root[1]+=down;
  // The source boot's cuff is 34px left and 55px above its local origin.
  return {root,knee:root,foot:[root[0]+34,root[1]+55]};
 });
}

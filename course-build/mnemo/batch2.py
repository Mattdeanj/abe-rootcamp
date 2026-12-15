from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def ring(x,y,r,fill): return C(x,y,r,fill,3)

add('S09-011','SHOW-GREEN light: stop 0 to 2 mm short and the lesion heals best; overfills and fills more than 2 mm short heal less often.',
 'A root with a ruler at its tip: the zone just short of the apex is green, beyond the apex and far short are red. A traffic light glows green.',
 root1(200,40,1.35,WHITE,None)+P('M194 60 L206 60 L203 238 L197 238 Z',CORAL,3)
 +R(270,190,70,22,'#21786e',6,3)+t(305,206,'0–2 mm',13,WHITE)+R(270,212,70,22,'#c2452a',6,3)+t(305,228,'> 2 mm',13,WHITE)+R(270,262,70,22,'#c2452a',6,3)+t(305,278,'over',13,WHITE)
 +L(170,250,240,250,3,INK,'5 5')+t(140,254,'apex',14,w=600)
 +R(380,60,56,140,DARK,14)+C(408,88,16,GREY,3)+C(408,130,16,GREY,3)+C(408,172,16,TEAL,3)
 +tag(110,80,'GREEN',28))

add('S05-003','MÖLLER sounds like MOLAR: in monkeys a sterile necrotic pulp caused no lesion; an infected one did.',
 'Two monkey molars. The left has a dead but clean pulp and healthy bone. The right has bugs in the pulp and a dark lesion at the root. A banana sits between them.',
 molar(130,110,0.95,face='calm',pulp=GREY)+label(130,300,'sterile: no lesion',14,MINT)
 +molar(350,110,0.95,face='sad',pulp=DARK)+C(350,250,24,DARK,3)+bug(320,120,10)+bug(380,140,10)+label(350,320,'infected: lesion',14,PINK)
 +P('M222 210 Q240 160 270 150 Q256 190 232 220 Z',SUN,3)+tag(240,60,'MOLAR',28))

add('S10-009','RUD-E report card: healing after apical surgery is graded complete, incomplete (scar), uncertain or unsatisfactory.',
 'A report card with four boxes, each with a root tip: a fully healed one, one with a scar, one uncertain and one with a lesion.',
 R(40,70,400,250,WHITE,18)+L(40,110,440,110,4)+t(240,100,'REPORT CARD',20)
 +''.join(root1(90+i*100,130,0.5,WHITE,SKY)+t(90+i*100,300,lab,13,w=700) for i,lab in enumerate(['complete','scar','uncertain','unsatisf.']))
 +P('M168 225 Q190 216 212 225','none',4)+C(290,228,12,GREY,3)+C(390,230,18,DARK,3)
 +tag(370,52,'RUDE',26))

add('S04-003','SIMON SAYS five endo-perio types: primary endo, primary perio, endo then perio, perio then endo, and true combined.',
 'A figure points to five small teeth labelled endo, perio, E then P, P then E and true combined.',
 person(70,150,1.0,TEAL)+L(100,180,150,150,5)
 +''.join(molar(190+i*62,130,0.38,WHITE)+t(190+i*62,215,lab,12,w=700) for i,lab in enumerate(['Endo','Perio','E→P','P→E','True']))
 +C(190,195,6,DARK,2)+L(245,135,250,175,5,CORAL)+C(314,195,6,DARK,2)+L(371,135,374,165,5,CORAL)+C(438,195,6,DARK,2)+L(432,135,436,170,5,CORAL)
 +tag(250,300,'SIMON SAYS',28,rot=0))

def vtype(x,y,k):
    # simple canal shapes for Vertucci types I-VIII
    o=P(f'M{x-18} {y} Q{x} {y-10} {x+18} {y} L{x+12} {y+120} Q{x} {y+130} {x-12} {y+120} Z',WHITE,3)
    c=lambda d:f'<path d="{d}" fill="none" stroke="{TEAL}" stroke-width="4"/>'
    a,b=x-6,x+6; t0,t1=y+8,y+118
    shapes={1:[f'M{x} {t0} L{x} {t1}'],2:[f'M{a} {t0} L{x} {y+80} L{x} {t1}',f'M{b} {t0} L{x} {y+80}'],
      3:[f'M{x} {t0} L{x} {y+40} L{a} {y+60} L{x} {y+90} L{x} {t1}',f'M{x} {y+40} L{b} {y+60} L{x} {y+90}'],
      4:[f'M{a} {t0} L{a} {t1}',f'M{b} {t0} L{b} {t1}'],5:[f'M{x} {t0} L{x} {y+70} L{a} {t1}',f'M{x} {y+70} L{b} {t1}'],
      6:[f'M{a} {t0} L{x} {y+50} L{x} {y+80} L{a} {t1}',f'M{b} {t0} L{x} {y+50}',f'M{x} {y+80} L{b} {t1}'],
      7:[f'M{x} {t0} L{x} {y+30} L{a} {y+50} L{x} {y+70} L{x} {y+90} L{a} {t1}',f'M{x} {y+30} L{b} {y+50} L{x} {y+70}',f'M{x} {y+90} L{b} {t1}'],
      8:[f'M{x-8} {t0} L{x-8} {t1}',f'M{x} {t0} L{x} {t1}',f'M{x+8} {t0} L{x+8} {t1}']}
    return o+''.join(c(d) for d in shapes[k])
add('S07-001','VERTUCCI goes VERTICAL: eight canal types, I to VIII, from cleared teeth.',
 'Eight root outlines in a row, numbered one to eight, each with a different canal pattern.',
 ''.join(vtype(62+i*51,110,i+1)+t(62+i*51,270,['I','II','III','IV','V','VI','VII','VIII'][i],16) for i in range(8))
 +tag(240,70,'VERTICAL I–VIII',24,rot=0))

def filez(x,y,curve,col):
    return f'<path d="M{x} {y} Q{x+curve} {y+90} {x+curve*1.6} {y+180}" fill="none" stroke="{INK}" stroke-width="16"/><path d="M{x} {y} Q{x+curve} {y+90} {x+curve*1.6} {y+180}" fill="none" stroke="{col}" stroke-width="10" stroke-dasharray="8 6"/>'+R(x-18,y-40,36,40,col,8,3)
add('S06-003','Over the WALL: nickel-titanium files flex 2 to 3 times more than stainless steel and resist twisting better.',
 'A brick wall. A bendy NiTi file curves easily over it while a straight steel file hits it with a clang.',
 ''.join(R(200+(r%2)*20+c*40-20,190+r*28,40,28,'#e9a07a',2,3) for r in range(4) for c in range(3))
 +f'<path d="M110 150 Q250 40 300 250" fill="none" stroke="{INK}" stroke-width="16"/><path d="M110 150 Q250 40 300 250" fill="none" stroke="{TEAL}" stroke-width="10" stroke-dasharray="8 6"/>'+g(R(-18,-20,36,40,TEAL,8,3),100,155,1,-50)+t(80,120,'NiTi',18)+filez(380,90,-2,GREY)+t(380,40,'steel',18)
 +t(330,170,'CLANG',16,CORAL,rot=-10)+label(130,320,'2–3× more flexible',15,MINT)+tag(250,62,'WALL',28))

add('S07-032','WINE for two: more than half of upper first molar mesiobuccal roots held two canals (MB2).',
 'Two wine glasses stand inside the outline of a mesiobuccal root. A label reads more than half.',
 P('M150 60 Q240 30 330 60 L300 300 Q240 330 180 300 Z',WHITE)
 +''.join(P(f'M{x-28} 110 L{x+28} 110 Q{x+28} 170 {x} 180 Q{x-28} 170 {x-28} 110 Z',PINK,3)+L(x,180,x,240,4)+L(x-22,244,x+22,244,4) for x in (205,275))
 +label(240,290,'> half: 2 canals',15,MINT)+tag(390,80,'WINE ×2',24))

add('S06-048','Do not WHINE about the ZIP: every technique straightened curved canals, leaving a narrow elbow and a teardrop apical zip.',
 'A curved canal drawn as a zipper ends in a teardrop flare. A narrow pinch higher up is labelled elbow. A sad file whines.',
 P('M140 60 Q150 200 260 260','none',26,' opacity="0.25"')
 +P('M140 60 Q150 200 260 260','none',4)+''.join(L(140+k*0.0,0,0,0,0) for k in [])
 +''.join(L(x-6,y,x+6,y,3) for x,y in [(143,90),(146,120),(152,150),(162,180),(180,210),(206,234)])
 +P('M250 250 Q290 240 300 270 Q290 300 250 280 Q240 266 250 250 Z',CORAL,3)+label(330,300,'apical zip',15,PINK)
 +label(90,190,'elbow',15)+arrow(118,186,150,178)
 +g(R(-14,-60,28,90,GREY,8,3)+C(-6,-30,3,INK,0)+C(6,-30,3,INK,0)+P('M-6 -14 Q0 -20 6 -14','none',3),390,180)+bubble(400,80,'whine…',16)
 +tag(100,300,'WHINE',26,rot=0))

add('S06-049','WALL-TON mopping: step-back filing cleaned walls best, yet no technique planed every wall, and curves fared worse.',
 'A mop scrubs inside a canal; most of the wall is clean but dark patches remain, more on the curved side.',
 P('M160 60 L190 300 Q230 330 270 300 L300 60 Z',WHITE)+P('M205 70 L218 290 L242 290 L255 70 Z',SKY,3)
 +C(212,140,8,DARK,0)+C(250,210,9,DARK,0)+C(222,250,7,DARK,0)
 +L(330,40,250,200,7)+P('M236 190 L264 210 L250 240 L224 226 Z',SUN,3)
 +label(380,250,'no technique',15,PINK)+label(380,280,'cleans every wall',15,PINK)
 +tag(100,100,'WALL-TON',24))

add('S09-033','TOWER of evidence: of 306 outcome studies only 6 were high-quality randomized trials; most were case series.',
 'A tall pyramid tower: a tiny gold tip labelled 6 RCTs, and a wide base labelled case series. A small flag reads 306 studies.',
 P('M240 60 L360 300 L120 300 Z',SKY)+P('M240 60 L258 96 L222 96 Z',SUN,3)
 +L(155,230,325,230,3)+L(190,160,290,160,3)
 +t(240,280,'case series',18)+label(360,90,'6 RCTs',16,SUN)+arrow(320,92,262,82)
 +L(90,90,90,190,4)+P('M90 90 L150 106 L90 122 Z',CORAL,3)+t(90,214,'306 studies',15,w=700)
 +tag(380,320,'TOWER',26,rot=0))

add('S01-017','BENDER bends the beam: a lesion shows only when cortex is lost, the film understates its size, and it changes with angulation.',
 'Two X-ray cones aimed at the same jaw from different angles; one film shows a small faint spot, the other a different shape.',
 R(170,140,140,90,'#f3e3c3',20)+C(240,185,30,CORAL,3)
 +g(R(-30,-24,60,48,GREY,8)+R(30,-12,30,24,GREY,4),90,110,1,30)+L(120,130,205,170,3,INK,'6 6')
 +g(R(-30,-24,60,48,GREY,8)+R(30,-12,30,24,GREY,4),390,110,1,150)+L(360,130,275,170,3,INK,'6 6')
 +film(60,250,100,70)+C(110,285,12,'#111',0)+film(320,250,100,70)+P('M350 275 Q380 266 395 290 Q370 304 350 290 Z','#111',0)
 +label(240,310,'smaller than real',14,PINK)+tag(240,62,'BEND THE BEAM',24))

add('S05-024','TORN NECK tubes: sterile empty tubes in rat tissue barely inflamed and tissue grew in; contaminated tubes inflamed.',
 'A bottle with a torn neck lies in pink tissue that grows calmly into its open end; a second tube with bugs is ringed in red.',
 R(30,180,420,140,PINK,20)
 +g(R(0,0,140,46,'#e9f6fb',22)+P('M140 4 L156 14 L148 24 L160 34 L140 42','none',4),70,210)
 +P('M200 214 Q216 233 200 252','none',4)+t(140,300,'sterile: calm',15,w=700)
 +R(280,210,130,46,'#e9f6fb',22)+bug(320,233,9)+bug(360,233,9)+label(345,300,'contaminated: inflamed',14,WHITE)
 +tag(240,100,'TORN NECK',28))

add('S06-050','A HAND that waters it down: diluting 5.25% hypochlorite cut its kill, and blood or protein weakened it too.',
 'A hand pours water into a bleach bottle; the bottle flexes a tired arm. A blood drop sits beside it.',
 R(190,150,100,150,WHITE,16)+R(215,120,50,34,SKY,8)+t(240,220,'NaOCl',18)+t(240,248,'5.25%',16)
 +P('M190 230 Q150 210 160 180 Q176 172 180 196','none',5)+P('M290 230 Q330 240 330 270','none',5)
 +g(P('M0 0 Q30 -10 60 0 L66 20 Q40 30 0 24 Z',PINK)+R(54,6,40,16,SKY,6,3),70,90,1,20)
 +P('M150 120 Q156 140 160 150','none',3,' stroke-dasharray="5 6"')
 +P('M380 220 Q360 250 380 270 Q400 250 380 220 Z',CORAL,3)+label(380,300,'blood',14)
 +tag(110,62,'HAND',30))

add('S04-019','BASKET of lesions: of 2,308 periapical lesions about 48% were granulomas and 42% radicular cysts.',
 'A woven basket holds a bunch of grapes labelled granuloma 48% and balloons labelled cyst 42%.',
 P('M110 200 L370 200 L340 320 L140 320 Z',SUN)+''.join(L(140+i*40,200,150+i*36,320,3) for i in range(6))+L(125,250,355,250,3)
 +''.join(C(170+dx,170+dy,15,TEAL,3) for dx,dy in [(0,0),(26,0),(13,-22),(-13,-22),(39,-22),(13,-44)])
 +C(310,110,30,SKY,3)+C(270,90,26,SKY,3)+L(310,140,300,200,3)+L(270,116,280,200,3)
 +label(140,80,'granuloma ~48%',14,MINT)+label(380,60,'cyst ~42%',14,SKY)
 +tag(240,345,'BASKET',22,rot=0))

add('S05-025','FISH in the target: four zones around a focus of infection, infection, contamination, irritation and stimulation.',
 'A fish sits in the centre of a four-ring target labelled infection, contamination, irritation and stimulation from inside out.',
 ring(190,190,130,MINT)+ring(190,190,98,SUN)+ring(190,190,66,PINK)+ring(190,190,36,CORAL)
 +g(P('M-22 0 Q0 -16 20 0 Q0 16 -22 0 Z M20 0 L32 -10 L32 10 Z',SKY,3)+C(-12,-2,2.5,INK,0),190,190)
 +label(400,110,'1 infection',14,CORAL)+label(400,150,'2 contamination',14,PINK)+label(400,190,'3 irritation',14,SUN)+label(400,230,'4 stimulation',14,MINT)
 +tag(400,320,'FISH',28,rot=0))

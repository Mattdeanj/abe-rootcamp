from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def bottle(x,y,lab,fill=SKY): return R(x-26,y,52,90,fill,10)+R(x-10,y-22,20,24,WHITE,4,3)+t(x,y+52,lab,13)
def check(x,y,r=22): return C(x,y,r,MINT,3)+P(f'M{x-11} {y} L{x-3} {y+9} L{x+12} {y-9}','none',5)
def flame(x,y,s=1): return g(P('M0 30 Q-26 10 -10 -20 Q-4 0 4 -30 Q30 0 0 30 Z',CORAL,3)+P('M0 24 Q-10 12 0 -2 Q10 12 0 24 Z',SUN,2),x,y,s)
def brick(x,y,cols,rows): return ''.join(R(x+c*60+(30 if r%2 else 0),y+r*30,60,30,'#d98b6a',2,3) for r in range(rows) for c in range(cols))

add('S08-001','FIREWALL: flare-ups hit only about 3% of cases, more with pre-op pain or swelling and in necrotic teeth with lesions.',
 'A brick wall stops most of a fire; one small flame labelled 3% gets over.',
 brick(60,170,6,3)+flame(150,140,0.8)+flame(330,140,0.8)+flame(240,120,0.6)+label(240,300,'~3% flare-ups',16,SUN)
 +label(340,60,'pre-op pain · necrosis',13,PINK)+tag(100,100,'FIREWALL',22))

add('S08-002','TSETSE fly count: pooled flare-up incidence about 8%; single and multiple visits did not differ.',
 'A small fly hovers over two calendars, one visit and two visits, with an equals sign and 8%.',
 R(70,140,130,120,WHITE,10)+R(70,140,130,32,CORAL,10)+t(135,232,'1',44)+R(280,140,130,120,WHITE,10)+R(280,140,130,32,CORAL,10)+t(345,232,'2',44)+t(240,215,'=',40)
 +C(240,80,14,DARK,3)+P('M226 72 Q210 50 228 60 Z',SKY,2)+P('M254 72 Q270 50 252 60 Z',SKY,2)+label(240,310,'~8% flare-ups',16,SUN)+tag(100,60,'TSETSE',24))

add('S08-003','RISK LIST for emergencies between visits: female sex, pre-op pain, allergies and retreatment.',
 'A clipboard with four checked risks: female, pre-op pain, allergies, retreatment.',
 clipboard(130,70,220,240,4)+t(260,104,'female',15)+t(260,154,'pre-op pain',15)+t(260,204,'allergies',15)+t(260,254,'retreatment',15)
 +bolt(410,180,1.4,SUN)+tag(110,330,'RISK LIST',22,rot=0))

add('S08-004','40% OUCH-ING: about 40% feel some pain after obturation, rarely severe; pre-op pain and female sex raise the risk.',
 'A pie chart with 40% shaded beside a tooth wincing a little.',
 pie(150,180,90,[(0.4,PINK),(0.6,MINT)])+t(190,150,'40%',22)+molar(360,110,1.1,face='ouch')+label(360,300,'rarely severe',14,MINT)+tag(130,46,'OUCH-ING',24))

add('S08-005','SAME THORN either way: single and multiple visits gave no real difference in post-op pain or flare-ups.',
 'Two calendars, 1 visit and 2 visits, each with the same small thorn; an equals sign between.',
 R(70,120,130,130,WHITE,10)+R(70,120,130,32,CORAL,10)+t(135,220,'1',44)+R(280,120,130,130,WHITE,10)+R(280,120,130,32,CORAL,10)+t(345,220,'2',44)+t(240,200,'=',40)
 +P('M120 290 L150 270 L160 300 Z',TEAL,3)+P('M330 290 L360 270 L370 300 Z',TEAL,3)+tag(240,60,'SAME THORN',22,rot=0))

add('S08-006','SPILLED but fine: a retained instrument fragment did not lower healing much; the pre-op lesion mattered more.',
 'A root with a small broken file tip left in the apical part; the tooth smiles; a lesion icon is circled as the real factor.',
 root1(160,50,1.3,WHITE,SKY)+L(160,220,160,260,6,DARK)+check(160,320,18)
 +lesion(360,180,30)+C(360,180,50,'none',4).replace(INK,CORAL)+label(360,280,'lesion matters more',14,PINK)+tag(380,60,'SPILL',26))

add('S08-007','7× SNAP: rotary NiTi separated about seven times more often than hand files, mostly in the apical third of molars.',
 'A rotary file snapped in the apical third of a molar root, with a big 7x; a hand file next to it is intact.',
 molar(150,70,1.4)+L(176,160,178,240,5)+L(180,250,182,268,5,CORAL)+bolt(200,250,0.6,CORAL)
 +t(320,200,'7×',64,CORAL)+R(400,90,14,160,GREY,3,3)+R(390,70,34,30,SUN,6,3)+t(408,280,'hand',14)+tag(150,320,'SNAP',26,rot=0))

add('S08-008','THREE DOORS for a broken file: retrieve it, bypass it, or leave and monitor; choose by location, pulp status and risk.',
 'Three doors labelled retrieve, bypass and leave and watch.',
 ''.join(R(60+k*130,100,100,190,c,8)+C(140+k*130,200,6,SUN,2)+t(110+k*130,320,lab,14) for k,(lab,c) in enumerate([('retrieve',SKY),('bypass',MINT),('leave + watch',PINK)]))
 +tag(240,50,'3 DOORS',24,rot=0))

add('S08-009','SEE IT, remove it: fragments visible under the microscope were removed or bypassed far more often (85% vs 48%).',
 'An eye looks through a microscope; bars show 85% when visible and 48% when hidden.',
 P('M50 140 Q120 80 190 140 Q120 200 50 140 Z',WHITE)+C(120,140,24,SKY,3)+C(120,140,10,INK,0)
 +bars(250,290,[85,48],['visible','hidden'],[MINT,CORAL],h=180,bw=70,gap=40)+tag(110,280,'SEE IT',26))

add('S08-010','Don\'t FUSS late: perforation prognosis depends on time to repair, size, and location; the crestal zone is the worst.',
 'A root with three zones: coronal, crestal (red) and apical; a clock, a ruler and a pin show time, size and location.',
 P('M180 40 L300 40 L292 290 Q240 320 188 290 Z',WHITE)+R(176,120,128,50,CORAL,0,3)+L(130,145,176,145,4)
 +label(90,145,'crestal: worst',13,PINK)+C(390,100,30,WHITE)+L(390,100,390,80,4)+L(390,100,406,100,4)+t(390,152,'time',14)
 +R(350,190,80,18,SUN,3,3)+t(390,232,'size',14)+tag(240,330,'FUSS',26,rot=0))

add('S08-011','MINT PATCH: MTA perforation repairs healed in about 86%.',
 'A molar floor with a hole patched by a mint-green plug; 86% badge.',
 molar(220,80,1.6,pulp=WHITE)+R(204,170,32,24,MINT,6,3)+label(380,200,'~86% healed',16,SUN)+arrow(330,200,240,182)+tag(380,60,'MINT PATCH',22))

add('S08-012','BLEACH BURST: hypochlorite extrusion gives sudden severe pain, swelling and bruising; support, analgesics, cold then warm compresses, antibiotics if infection risk.',
 'A swollen bruised cheek with a lightning bolt; an ice pack, then a warm pack, shown with an arrow.',
 person(140,90,2.0,TEAL,PINK,'frown')+C(176,126,22,'#b07bb8',3)+bolt(210,90,0.9,SUN)
 +R(300,100,110,60,SKY,14)+t(355,138,'cold',16)+arrow(355,170,355,210)+R(300,220,110,60,CORAL,14)+t(355,258,'warm',16,WHITE)+tag(380,50,'BLEACH BURST',20))

add('S08-013','A GALE of numbness: about 20% had temporary lip numbness after mandibular molar surgery, about 1% permanent.',
 'A gust of wind blows over a lower lip; tags say 20% temporary, 1% permanent.',
 ''.join(P(f'M60 {100+k*40} Q160 {80+k*40} 240 {100+k*40} Q280 {110+k*40} 270 {130+k*40}','none',4).replace(INK,SKY) for k in range(3))
 +P('M300 230 Q360 200 420 230 Q360 270 300 230 Z',PINK)+label(150,280,'20% temporary',15,SUN)+label(360,300,'1% permanent',15,PINK)+tag(380,60,'GALE',28))

add('S08-014','SINUS SEALS itself: in dogs, surgical openings into the maxillary sinus healed without lasting problems.',
 'A sinus cavity above a molar root has a small opening that is closing with a green check; a dog face beside it.',
 P('M60 60 Q240 20 420 60 L420 160 Q240 200 60 160 Z',SKY)+molar(240,170,1.0)+C(240,170,12,MINT,3)+check(380,250,22)
 +g(C(0,0,30,'#d8b48a')+P('M-28 -10 L-36 -40 L-12 -24 Z','#b98b5c',3)+P('M28 -10 L36 -40 L12 -24 Z','#b98b5c',3)+C(-10,-4,4,INK,0)+C(10,-4,4,INK,0)+C(0,10,6,INK,0),100,260)
 +tag(240,330,'SINUS SEALS',22,rot=0))

add('S08-015','7 KG and it cracks: lateral compaction spreader forces above about 7 kg could fracture roots; go gentle.',
 'A heavy weight labelled 7 kg presses on a spreader in a root, which cracks.',
 R(170,30,140,70,DARK,10)+t(240,76,'7 kg',26,WHITE)+L(240,100,240,240,6)
 +P('M190 140 L290 140 L282 320 L198 320 Z',WHITE)+L(240,140,240,250,6)+crack(270,180,280,300)+tag(390,200,'HEAVY',24))

add('S08-016','BLEACH LEAK: hydrogen peroxide can diffuse through cervical dentin to the PDL and trigger external cervical resorption, worse with heat.',
 'Bleach drips from a dark front tooth down through its neck and nibbles the outside of the root.',
 root1(220,70,1.4,'#d6c7a0',None)+bottle(380,50,'H₂O₂',WHITE)+P('M360 150 Q300 170 250 150','none',4,' stroke-dasharray="6 6"')
 +P('M262 160 Q280 175 262 190','none',6).replace(INK,CORAL)+flame(400,240,0.7)+label(400,290,'heat ↑',14,PINK)+tag(100,60,'LEAK',28))

add('S08-017','NIX it? Not always: persistent pain after endodontic procedures happens in about 5% of cases.',
 'A tooth with a small cloud of lingering pain; a badge says 5%.',
 molar(220,90,1.4,face='sad')+P('M300 90 Q320 60 350 80 Q380 60 400 90 Q420 120 380 130 L320 130 Q290 120 300 90 Z',GREY)
 +label(350,200,'~5% lingers',18,SUN)+tag(100,60,'NIX',28))

add('S08-018','HOSE IT OUT: leftover calcium hydroxide changes how sealer sets and thickens its film.',
 'A garden hose washes white calcium hydroxide out of a canal before the sealer goes in.',
 root1(260,50,1.4,WHITE,None)+R(250,140,20,100,WHITE,6,3)+''.join(C(260,160+k*25,6,GREY,2) for k in range(3))
 +P('M60 300 Q80 200 160 160 L230 120','none',10).replace(INK,TEAL)+arrow(230,120,252,104,TEAL,6)+R(40,290,50,30,CORAL,8,3)+tag(400,60,'HOSE',28))

add('S08-019','PACK it in a week: pain before RCT drops moderately by day 1 and to minimal by day 7.',
 'A line falling from high pain on day 0 to near zero by day 7.',
 L(70,60,70,290,4)+L(70,290,430,290,4)+P('M80 80 Q150 120 160 170 Q240 260 420 280','none',6).replace(INK,CORAL)
 +t(80,316,'0',14)+t(160,316,'1',14)+t(420,316,'7 days',14)+t(40,90,'pain',13)+tag(330,80,'7-DAY FADE',22))

add('S08-020','COLD RINSE: a final cold saline irrigation lowered post-op pain at 6 and 24 hours, with a small effect at 48 hours.',
 'A syringe of icy saline with snowflakes rinses a canal; a small pain bar goes down at 6 h and 24 h.',
 R(70,110,140,36,SKY,8)+R(210,122,50,12,GREY,3,3)+snow(110,80,16)+snow(170,80,14)+root1(320,80,1.1,WHITE,SKY)
 +label(140,230,'pain ↓ 6 h, 24 h',14,MINT)
 +tag(320,40,'COLD RINSE',22))

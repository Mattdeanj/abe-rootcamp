from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def bugs(pts,r=9,fill=CORAL): return ''.join(bug(x,y,r,fill) for x,y in pts)
def bottle(x,y,lab,fill=SKY): return R(x-26,y,52,90,fill,10)+R(x-10,y-22,20,24,WHITE,4,3)+t(x,y+52,lab,13)
def syringe(x,y,s=1,fill=SKY,rot=0): return g(R(-60,-14,90,28,fill,6,3)+R(30,-4,40,8,GREY,2,3)+L(-60,-22,-60,22,4)+R(-84,-6,24,12,WHITE,2,3),x,y,s,rot)
def check(x,y,r=22): return C(x,y,r,MINT,3)+P(f'M{x-11} {y} L{x-3} {y+9} L{x+12} {y-9}','none',5)
def cross(x,y,r=22): return C(x,y,r,PINK,3)+L(x-9,y-9,x+9,y+9,5)+L(x+9,y-9,x-9,y+9,5)
def doglike(x,y,s=1): return ''

add('S07-003','RANK the LAWS of the chamber: centrality, concentricity, the CEJ and symmetry tell you where the access and orifices are.',
 'A cross-section of a molar at the CEJ: the pulp chamber sits in the centre with concentric rings, a symmetry line, and orifices at the corners.',
 C(240,190,120,WHITE)+C(240,190,80,'none',3)+C(240,190,50,PINK,3)+L(240,60,240,320,3,GREY,'8 6')
 +''.join(C(x,y,8,DARK,0) for x,y in [(210,165),(270,165),(240,220)])
 +label(70,110,'centre',14,SUN)+label(70,170,'rings',14,SKY)+label(410,110,'CEJ',14,MINT)+label(410,170,'symmetry',14,PINK)+tag(240,36,'LAWS',26,rot=0))

add('S07-004','A WELL between canals: isthmuses join most mesial roots of molars, especially 3–5 mm from the apex.',
 'Two canals in a root joined by a band of water like a well channel, 3 to 5 mm above the root tip.',
 P('M150 40 L330 40 L310 280 Q240 320 170 280 Z',WHITE)+L(200,50,210,290,8,SKY)+L(280,50,270,290,8,SKY)+R(204,200,72,40,SKY,8,3)
 +arrow(360,240,360,290)+arrow(360,290,360,240)+label(410,210,'3–5 mm',15,SUN)+tag(100,60,'WELL',28))

add('S07-005','COOL KID with a second canal: on sectioning about 95% of maxillary first molars had two mesiobuccal canals.',
 'A molar wearing sunglasses whose mesiobuccal root shows two canals; 95% badge.',
 molar(220,80,1.5)+R(180,104,36,14,DARK,6,3)+R(224,104,36,14,DARK,6,3)+L(185,200,183,276,4,CORAL)+L(197,200,198,276,4,CORAL)
 +label(380,200,'MB2 ~95%',18,SUN)+arrow(330,200,204,230)+tag(380,60,'COOL KID',22))

add('S07-006','A FAN of shapes: extra distolingual roots and C-shaped canals are most common in East Asian and Indigenous patients.',
 'A folding fan shaped like a C beside a lower molar with an extra third root.',
 P('M70 260 L150 120 A160 160 0 0 1 260 120 L160 260 Z',SUN)+''.join(L(160,260,160+150*__import__('math').cos(a),260-150*__import__('math').sin(a),2) for a in (1.4,1.7,2.0))
 +t(130,300,'C-shaped',14)+molar(350,90,1.0)+P('M352 176 L372 172 L404 250 Q398 264 386 258 Z',WHITE,4)+label(380,300,'extra root',14,PINK)+tag(380,50,'FAN',28))

add('S07-007','The HULL folds in: dens invaginatus, graded by how deep the fold goes (Oehlers type I, II, III).',
 'Three front teeth with an enamel fold going deeper each time, labelled I, II and III.',
 ''.join(root1(x,90,0.85,WHITE)+P(f'M{x-8} 76 L{x-4} {d} L{x+4} {d} L{x+8} 76','none',4).replace(INK,TEAL)+t(x,280,n,22) for x,d,n in [(110,120,'I'),(240,170,'II'),(370,240,'III')])
 +tag(240,40,'HULL',28,rot=0))

add('S07-008','HOT TOOTH, cold block: the inferior alveolar block often fails in irreversible pulpitis (roughly 20–60% success), so plan supplemental injections.',
 'A red hot molar with flames; a syringe beside it and a gauge showing only 20 to 60 percent.',
 molar(150,110,1.2,CORAL,face='ouch')+''.join(P(f'M{x} 100 Q{x-10} 80 {x} 60 Q{x+10} 80 {x} 100 Z',SUN,3) for x in (110,150,190))
 +syringe(340,120,1.0)+R(280,200,160,26,WHITE,13,3)+R(280,200,50,26,MINT,13,3)+R(330,200,50,26,SUN,0,3)+t(360,260,'20–60%',18)+tag(150,320,'HOT TOOTH',22,rot=0))

add('S07-009','YES WE CAN: after a failed block, articaine buccal infiltration worked most often (~84%), ahead of intraosseous, PDL and repeat block.',
 'A tin can labelled articaine beside a lower molar with a buccal infiltration needle; 84% badge.',
 R(60,130,110,140,GREY,12)+R(60,150,110,30,CORAL,0,3)+t(115,230,'articaine',14)+molar(300,100,1.2)
 +g(L(0,0,-80,40,5)+R(-120,30,50,24,SKY,6,3),380,180)+label(300,310,'~84%',20,MINT)+tag(115,70,'CAN',30))

add('S07-010','The PARROT pre-medicates: ibuprofen or indomethacin an hour before treatment improved block success in irreversible pulpitis.',
 'A parrot holding an ibuprofen pill; a clock shows one hour before the appointment.',
 P('M120 120 Q200 100 210 200 Q200 290 120 290 Q80 220 120 120 Z',MINT)+C(150,110,36,CORAL)+C(160,100,6,INK,0)+P('M184 110 L210 120 L184 130 Z',SUN,3)
 +pill(250,140,0.8,CORAL,WHITE,-10)+C(370,200,60,WHITE)+L(370,200,370,160,5)+L(370,200,340,200,5)+t(370,295,'1 h before',15)+tag(380,60,'PARROT',24))

add('S07-012','A HILL of pins and needles: nerve injury after blocks was over-represented with 4% articaine.',
 'A nerve runs over a hill and gets zapped with lightning near a cartridge labelled 4%.',
 P('M40 300 Q240 60 440 300 Z',MINT)+P('M60 280 Q240 120 420 280','none',6).replace(INK,SUN)+bolt(240,150,1.4,SUN)
 +R(330,80,90,36,WHITE,8)+t(375,106,'4%',20)+tag(100,60,'TINGLE',24))

add('S07-013','The pain LADDER: NSAID first, add acetaminophen next, opioid only for severe pain.',
 'A ladder with three rungs: NSAID at the bottom, plus acetaminophen in the middle, opioid at the top.',
 L(160,60,160,320,8)+L(320,60,320,320,8)+''.join(L(160,y,320,y,6) for y in (100,190,280))
 +label(240,280,'NSAID',15,MINT)+label(240,190,'+ acetaminophen',14,SKY)+label(240,100,'+ opioid (severe)',14,PINK)+tag(400,320,'LADDER',24))

add('S07-015','The MARSHAL holds back inflammation: systemic corticosteroids cut post-op pain by blocking arachidonic acid release.',
 'A sheriff star badge stands in front of a fire of inflammation and blocks the arachidonic acid arrow.',
 P(''.join(('M' if k==0 else 'L')+f'{240+90*__import__("math").cos(k*0.628-1.571):.0f} {170+90*__import__("math").sin(k*0.628-1.571)*(1 if k%2==0 else 0.5)/(1 if k%2==0 else 1):.0f} ' for k in range(10))+'Z',SUN)
 +t(240,180,'steroid',18)+arrow(60,300,160,240,CORAL,6)+t(80,330,'arachidonic',13)+nosign(170,232,22)+tag(380,60,'MARSHAL',24))

add('S07-016','LOCKED cabinet: antibiotics are not for pulpitis, apical periodontitis or a localised abscess; keep them for spreading or systemic infection.',
 'A cabinet with antibiotic bottles locked with a padlock; a key labelled spreading or systemic.',
 R(110,80,200,220,'#b98b5c',10)+bottle(170,170,'abx')+bottle(250,170,'abx')+R(190,140,40,36,SUN,6,3)+P('M198 140 Q198 116 210 116 Q222 116 222 140','none',5)
 +g(C(0,0,16,SUN,3)+L(16,0,70,0,6)+L(56,0,56,14,5),340,220)+label(380,280,'spreading / systemic',13,PINK)+tag(380,60,'LOCKED',24))

add('S07-017','DRAIN IT, no pill needed: penicillin added nothing to debridement and drainage of a localised acute apical abscess.',
 'A swollen abscess drains through an open canal; a penicillin pill beside it is crossed out.',
 root1(200,50,1.2,WHITE,SKY)+C(200,280,30,SUN,3)+arrow(200,250,200,70,TEAL,6)+pill(370,170,1,CORAL)+nosign(370,170,52)+tag(100,60,'DRAIN',28))

add('S07-018','STILL NAGS: penicillin did not reduce pain in untreated irreversible pulpitis.',
 'A tooth with a nagging speech bubble that says ow ow ow, ignoring a pill.',
 molar(180,110,1.4,face='ouch')+bubble(370,110,1,16,140)+t(370,116,'ow ow ow',16)+pill(380,250,0.9,CORAL)+t(380,300,'no help',14)+tag(120,50,'STILL NAGS',22))

add('S07-019','TREE GARDENER\'s hoses: amoxicillin with clavulanate and clindamycin covered nearly all abscess bacteria; metronidazole alone covered fewer.',
 'Three hoses water a garden of bugs: two cover everything, the third covers only part.',
 ''.join(R(60,100+k*70,90,30,c,15)+t(105,120+k*70,lab,13)+P(f'M150 {115+k*70} Q240 {105+k*70} {w} {115+k*70}','none',8).replace(INK,SKY) for k,(lab,c,w) in enumerate([('amox-clav',MINT,430),('clinda',MINT,430),('metro',PINK,300)]))
 +check(440,70,18)+tag(240,40,'TREE GARDENER',20,rot=0))

add('S07-020','OH- SEEKERS: calcium hydroxide releases hydroxyl ions that damage bacterial membranes, proteins and DNA.',
 'Hydroxyl ion missiles labelled OH- fly at a bug, hitting its membrane, proteins and DNA.',
 bug(330,180,60)+''.join(R(60,100+k*70,80,30,SKY,15,3)+t(100,121+k*70,'OH⁻',15)+arrow(145,115+k*70,270,150+k*20) for k in range(3))
 +label(330,290,'membrane · protein · DNA',13,PINK)+tag(380,50,'SEEKERS',22))

add('S07-021','A STAR with three points: hypochlorite works by saponification, amino-acid neutralisation and chloramination.',
 'A three-pointed star with each point labelled: soap, neutralise, chloramine.',
 P('M240 60 L270 170 L380 260 L240 220 L100 260 L210 170 Z',SUN)+label(240,46,'soap (saponify)',14,WHITE)+label(390,300,'neutralise',14,MINT)+label(90,300,'chloramine',14,SKY)
 +tag(400,80,'STAR',26))

add('S07-022','BRITTLE with time: long-term calcium hydroxide in immature teeth lowered dentin fracture strength.',
 'A thin-walled immature root packed with calcium hydroxide develops a crack; a calendar shows months.',
 P('M180 40 L300 40 L310 280 L270 280 L260 70 L220 70 L210 280 L170 280 Z',WHITE)+R(222,72,36,206,WHITE,4,3).replace(WHITE,'#f0f0f0')+crack(296,100,306,220)
 +R(350,120,90,80,WHITE,8)+R(350,120,90,24,CORAL,8,3)+t(395,180,'months',14)+tag(100,60,'BRITTLE',24))

add('S07-023','SET and HEAL: MTA is a calcium silicate that forms calcium hydroxide on setting, is biocompatible and induces hard tissue.',
 'A grey cement block releases calcium hydroxide bubbles; a new hard tissue bridge grows beneath it.',
 R(150,90,180,70,GREY,10)+t(240,134,'MTA',22)+''.join(C(x,y,10,WHITE,3) for x,y in [(190,70),(240,56),(290,72)])
 +R(150,190,180,30,SUN,8,3)+t(240,250,'hard tissue',15)+t(240,40,'Ca(OH)₂',15)+tag(390,310,'SET & HEAL',20))

add('S07-024','EAGLE GEL: enamel matrix derivative improved PDL healing and reduced replacement resorption after delayed replantation (dogs).',
 'An eagle squeezes a tube of gel onto the root of a knocked-out tooth before replanting it.',
 root1(320,80,1.1,WHITE,PINK)+R(110,160,110,40,SKY,14)+P('M220 170 L250 180 L220 190 Z',SKY,3)+P('M250 180 Q290 190 300 210','none',6).replace(INK,MINT)
 +P('M70 120 Q120 60 170 120 Q120 100 70 120 Z','#8a5a3c',3)+C(120,96,18,WHITE)+P('M136 96 L152 104 L136 108 Z',SUN,3)+label(200,300,'better PDL healing',14,MINT)+tag(390,50,'EAGLE GEL',20))

add('S07-025','SAY LIME: systemic tetracycline cut inflammatory resorption in replanted teeth; a doxycycline soak helps revascularisation.',
 'A knocked-out tooth bathes in a lime-green doxycycline soak; a capsule sits beside it.',
 P('M110 200 L370 200 L340 300 L140 300 Z',WHITE)+P('M120 220 L360 220 L338 290 L142 290 Z',MINT,3)+root1(240,90,0.8,WHITE,PINK)
 +C(150,100,30,'#9bd35a')+L(150,70,150,130,3)+L(120,100,180,100,3)+pill(390,120,0.8,SUN,WHITE,20)+tag(380,50,'SAY LIME',22))

add('S07-026','A COCOA SOAK: fluoride soaking of delayed-replant roots slowed replacement resorption.',
 'A tooth soaks in a mug of cocoa labelled NaF.',
 R(140,150,180,150,CORAL,20)+P('M320 180 Q380 190 380 230 Q380 270 320 270','none',10)+R(150,160,160,20,'#8a5a3c',8,3)+t(230,250,'NaF',24,WHITE)
 +root1(230,40,0.7,WHITE,None)+''.join(P(f'M{x} 120 Q{x-10} 100 {x} 80','none',3) for x in (170,300))+tag(390,60,'COCOA',26))

add('S07-028','SECURE the rules: antibiotics are not for pulpitis, apical periodontitis or localised abscess; only as an adjunct for spreading infection, systemic signs, avulsion or the immunocompromised.',
 'A shield guards an antibiotic bottle; a short list beside it: spreading, systemic, avulsion, immune.',
 P('M120 70 L230 90 L230 190 Q230 270 175 300 Q120 270 120 190 Z',SKY)+bottle(175,150,'abx',WHITE)
 +clipboard(270,90,170,200,4)+t(355,124,'spreading',12)+t(355,164,'systemic',12)+t(355,204,'avulsion',12)+t(355,244,'immune ↓',12)
 +tag(110,330,'SECURE',24,rot=0))

add('S07-029','AMOX FIRST, and only when it spreads: no antibiotics for pulpitis, symptomatic apical periodontitis or a drained localised abscess; first line amoxicillin.',
 'A podium with amoxicillin on the top step; a spreading-swelling face beside it.',
 L(300,60,330,130,8,SKY)+L(360,60,330,130,8,CORAL)+C(330,180,56,SUN)+C(330,180,42,'none',3)+t(330,176,'amox',18)+t(330,200,'1st line',13)+person(90,140,1.3,TEAL,PINK,'frown')+C(110,175,14,CORAL,3)+label(90,300,'spreading',14,PINK)+tag(380,50,'AMOX FIRST',20))

add('S07-030','DOUBLE UP: after a failed block a supplemental injection doubled the chance of success (RR 2.02) in a 28-trial network meta-analysis.',
 'Two syringes side by side with ×2 between them, aimed at a lower molar.',
 syringe(130,120,1.0)+syringe(130,210,1.0,MINT)+t(240,175,'×2',40)+molar(370,100,1.1)+label(240,300,'RR 2.02',16,SUN)+tag(110,50,'DOUBLE UP',22))

add('S07-031','STEROID BOOST: a corticosteroid before treatment raised block success in irreversible pulpitis (RR 1.66, moderate certainty).',
 'A steroid pill launches a rocket-style boost under a syringe pointing at a lower molar.',
 pill(110,240,1.0,SKY,WHITE,-60)+P('M140 200 L220 120','none',6,' stroke-dasharray="10 8"')+syringe(270,110,0.9)+molar(380,140,1.0)
 +label(240,300,'block success RR 1.66',15,MINT)+tag(120,50,'STEROID BOOST',20))

add('S07-033','MOVING HOUSE: autotransplanted premolars usually showed PDL healing by 8 weeks; resorption, when it came, mostly showed within 6 months.',
 'A premolar moves along an arrow from one socket to a new one; calendars say 8 weeks heal and 6 months watch.',
 R(40,230,140,60,PINK,20)+P('M90 230 Q110 270 130 230','none',4)+R(300,230,140,60,PINK,20)+P('M350 230 Q370 270 390 230','none',4)
 +root1(370,110,0.65,WHITE,PINK)+P('M110 220 Q240 40 350 120','none',4,' stroke-dasharray="10 8"')
 +label(110,320,'8 wk PDL heals',13,MINT)+label(370,320,'watch 6 mo',13,SUN)+tag(110,60,'MOVING HOUSE',20))

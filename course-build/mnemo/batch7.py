from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def bugs(pts,r=9,fill=CORAL): return ''.join(bug(x,y,r,fill) for x,y in pts)
def bottle(x,y,lab,fill=SKY): return R(x-26,y,52,90,fill,10)+R(x-10,y-22,20,24,WHITE,4,3)+t(x,y+52,lab,13)

add('S06-001','SCHILDER\'S SHIELD of five: continuous taper, narrower apically, keep the canal path, keep the foramen where it is, keep it small.',
 'A shield shaped like a tapering canal, with five numbered goals around it.',
 P('M170 70 L310 70 L260 300 Q240 320 220 300 Z',SKY)+P('M205 90 L275 90 L246 285 L234 285 Z',WHITE,3)
 +''.join(C(x,y,16,SUN,3)+t(x,y+6,str(k+1),16) for k,(x,y) in enumerate([(110,110),(90,180),(110,250),(370,140),(370,230)]))
 +t(120,300,'taper · narrow · path',13)+t(370,290,'foramen: place · small',13)+tag(240,40,'SHIELD',26))

add('S06-004','PETER\'s PET left a third untouched: on micro-CT every technique left about 35% or more of the canal walls unprepared.',
 'A dog walks through a root canal leaving paw prints on most of the wall, but about a third of the wall is clean and untouched.',
 root1(150,40,1.4,WHITE,None)+P('M140 60 L160 60 L158 250 L142 250 Z',SKY,3)
 +''.join(C(150,80+k*30,5,DARK,0) for k in range(4))+P('M138 210 L162 210 L158 250 L142 250 Z',SUN,3)
 +g(P('M-40 0 Q-40 -30 0 -30 Q40 -30 40 0 L40 20 L-40 20 Z','#d8b48a')+C(46,-24,18,'#d8b48a')+C(52,-28,3,INK,0)+L(-30,20,-30,44,6)+L(30,20,30,44,6)+P('M34 -40 L30 -54 L44 -44 Z','#b98b5c',3),340,190)
 +label(340,280,'35% untouched',16,SUN)+tag(340,80,'PET',30))

add('S06-005','SAT ON A PAN and it snapped: rotary NiTi breaks two ways, torsion (tip locked and twisted) or cyclic fatigue (bending round a curve).',
 'Two snapped files: one twisted like a corkscrew with its tip stuck, one bent round a curve with fatigue lines; a frying pan sits behind them.',
 C(240,180,62,GREY,4)+R(300,172,80,16,DARK,6)
 +P('M80 90 L90 180 M90 200 L95 250','none',6)+''.join(L(76,100+k*16,96,108+k*16,3,CORAL) for k in range(5))+bolt(92,190,0.6,CORAL)
 +P('M390 90 Q390 180 430 220','none',6)+C(406,175,6,CORAL,0)+L(432,230,446,248,6)
 +label(90,300,'twist',15,PINK)+label(400,300,'fatigue',15,PINK)+tag(240,50,'SAT ON A PAN',22))

add('S06-006','PATÍN means skate: a hand glide path first, then rotary NiTi glides with fewer separations and aberrations.',
 'A roller skate glides down a smooth curved canal path made by a small hand file.',
 P('M60 80 Q200 80 260 200 Q300 280 420 290','none',22).replace(INK,MINT)+P('M60 80 Q200 80 260 200 Q300 280 420 290','none',3,' stroke-dasharray="10 8"')
 +g(R(-50,-20,90,34,CORAL,10)+R(-50,-50,40,36,CORAL,8)+C(-34,22,10,DARK,3)+C(24,22,10,DARK,3),200,140,1,30)
 +L(90,260,150,200,6)+R(70,255,30,40,SUN,6,3)+t(110,320,'hand file first',14)+tag(380,70,'SKATE',28))

add('S06-007','SHA-BANG on the apex: the electronic apex locator hit the foramen within 0.5 mm in about 96% of canals.',
 'A target with its bullseye on the root tip; a file hits the centre, labelled 0.5 mm, 96%.',
 root1(240,40,1.2,WHITE,SKY)+C(240,250,46,WHITE,3)+C(240,250,30,PINK,3)+C(240,250,12,CORAL,3)+L(240,60,240,238,5)
 +label(390,230,'±0.5 mm',16,SUN)+label(390,280,'~96%',16,MINT)+tag(100,80,'BANG!',30))

add('S06-008','A KEG of 6%: 6% sodium hypochlorite was the only irrigant that both killed and removed the biofilm.',
 'A keg labelled 6% sprays onto a slimy biofilm; the bugs wash away while other bottles only kill some.',
 R(70,110,120,150,'#b98b5c',20)+L(70,150,190,150,4)+L(70,220,190,220,4)+t(130,195,'6%',28,WHITE)
 +arrow(195,180,290,180,TEAL,8)+P('M300 240 Q330 200 360 240 Q390 200 420 240 L420 260 L300 260 Z',MINT,3)
 +bugs([(330,150),(390,130),(410,170)],10)+label(360,300,'kills + removes',15,SUN)+tag(130,70,'KEG',30))

add('S06-009','STOVE it up: hypochlorite dissolves more tissue when it is stronger, warmer, agitated and has a surfactant.',
 'A pot of bleach on a stove: a flame for heat, a stirring spoon, a percent sign and soap bubbles, dissolving a piece of tissue.',
 R(120,240,240,40,DARK,8)+P('M220 300 Q240 260 260 300 Z',CORAL,3)+P('M140 130 L340 130 L330 240 L150 240 Z',GREY)
 +P('M200 180 Q220 160 250 180 Q270 200 240 210 Z',PINK,3)+L(300,40,270,200,8)+C(170,110,10,SKY,3)+C(190,96,7,SKY,3)
 +label(80,100,'%↑',16,SUN)+label(80,170,'heat',15,PINK)+label(400,110,'stir',15,MINT)+label(400,180,'soap',15,SKY)+tag(240,330,'STOVE',26,rot=0))

add('S06-010','TEN-DER the bar: hypochlorite is the main irrigant, EDTA lifts the smear layer, chlorhexidine adds substantivity; know how they react.',
 'A bartender stands behind three bottles labelled NaOCl, EDTA and CHX, mixing a canal drink.',
 person(240,70,1.3,TEAL,PINK,'smile')+R(60,200,360,30,'#b98b5c',6)+bottle(120,240,'NaOCl')+bottle(240,240,'EDTA',MINT)+bottle(360,240,'CHX',PINK)
 +tag(400,60,'BARTENDER',20))

add('S06-011','YA MOPPED A smear: a final flush of EDTA followed by hypochlorite removed the smear layer.',
 'A mop cleans a dentin wall: first an EDTA bucket, then a hypochlorite bucket; the tubules open up.',
 R(60,70,360,90,'#fbe9d1',8)+''.join(C(100+k*44,115,8,DARK if k>3 else '#c9b79c',3) for k in range(8))
 +L(220,180,300,60,8)+P('M180 170 L260 170 L250 200 L190 200 Z',SKY,3)
 +R(90,240,90,70,MINT,8)+t(135,282,'1 EDTA',14)+arrow(190,275,280,275)+R(290,240,90,70,SKY,8)+t(335,282,'2 NaOCl',14)+tag(400,40,'MOP',28))

add('S06-012','BROWN RAIN: mixing hypochlorite and chlorhexidine forms a brown precipitate (para-chloroaniline) that can plug tubules.',
 'Two bottles pour into one canal; a brown cloud rains brown drops that block the tubules.',
 bottle(110,60,'NaOCl')+bottle(370,60,'CHX',PINK)+P('M160 220 Q160 170 210 170 Q230 140 270 160 Q320 150 320 200 Q340 230 300 240 L180 240 Q150 240 160 220 Z','#8a5a3c')
 +''.join(P(f'M{x} 260 Q{x-6} 276 {x} 282 Q{x+6} 276 {x} 260 Z','#8a5a3c',2) for x in (200,240,280))
 +label(240,320,'blocks tubules',15,PINK)+tag(240,40,'BROWN RAIN',24,rot=0))

add('S06-013','SLUICE it with ultrasound: passive ultrasonic irrigation cleared more debris from canal irregularities than syringe alone.',
 'A sluice gate opens and water rushes into a canal side branch; sound waves ripple from a thin tip.',
 root1(240,40,1.4,WHITE,SKY)+P('M246 150 Q300 160 310 200','none',8).replace(INK,SKY)+P('M246 150 Q300 160 310 200','none',2)
 +L(240,20,240,220,4)+''.join(P(f'M{226-k*10} {150+k*14} Q{216-k*10} {170+k*14} {226-k*10} {190+k*14}','none',3) for k in range(3))
 +R(70,90,80,120,GREY,4)+arrow(110,220,200,250,TEAL,6)+label(380,260,'debris out',15,MINT)+tag(100,60,'SLUICE',26))

add('S06-014','SHOW GREEN after 7 days: a week of calcium hydroxide killed bacteria that survived instrumentation; 10 minutes did not.',
 'A calendar showing 7 days with a green check beside a clock showing 10 minutes with a red cross.',
 R(60,90,170,170,WHITE,10)+R(60,90,170,40,CORAL,10)+t(145,200,'7',64)+t(145,240,'days',16)+C(200,270,26,MINT,3)+P('M188 270 L198 282 L214 258','none',5)
 +C(350,175,70,WHITE)+L(350,175,350,125,5)+L(350,175,385,175,5)+t(350,280,'10 min',16)+nosign(410,110,22)
 +tag(240,46,'SHOW GREEN',24))

add('S06-015','NOT CHILLED: warm vertical compaction heats gutta-percha and packs it down to fill canal irregularities in 3D.',
 'A hot plugger with steam lines pushes softened pink gutta-percha down a canal into its side branches.',
 root1(240,40,1.4,WHITE,None)+P('M232 120 L248 120 L246 260 L234 260 Z',CORAL,3)+P('M248 200 Q280 210 290 230','none',6).replace(INK,CORAL)
 +L(240,10,240,118,8)+''.join(P(f'M{200+k*14} 60 Q{194+k*14} 40 {200+k*14} 20','none',3).replace(INK,CORAL) for k in range(3))
 +arrow(320,40,262,100,INK,5)+label(380,160,'3D fill',16,SUN)+tag(110,320,'NOT CHILLED',22))

add('S06-016','A RAY OF hope on a ROPE: in a radiographic survey coronal restoration quality mattered as much as the root filling (91, 68, 44, 18% healthy).',
 'Four bars for root filling and restoration quality, tallest when both are good; a sun ray shines on the tooth with the good crown.',
 bars(70,290,[91,68,44,18],['both good','RF poor','crown poor','both poor'],[MINT,SKY,SUN,CORAL],h=170,bw=56,gap=34)
 +C(430,60,22,SUN,3)+L(410,80,330,110,4,SUN)+tag(110,52,'RAY',28))

add('S06-017','CAP it: root-filled teeth without crowns were lost about six times more often than crowned ones.',
 'A tooth wearing a cap stands tall; an uncapped tooth falls over, with 6x beside it.',
 molar(150,110,1.1,face='happy')+P('M95 112 Q95 70 150 70 Q205 70 205 112 Z',SUN)
 +g(molar(0,0,1.1,face='sad'),340,190,1,60)+label(340,90,'6× lost',20,PINK)+tag(150,40,'CAP',30))

add('S06-018','A JEWEL ring: a 1.5–2 mm circumferential ferrule raises fracture resistance of the restored root-filled tooth.',
 'A gold band like a ring wraps the neck of a prepared tooth under its crown, labelled 1.5 to 2 mm.',
 root1(240,90,1.4,WHITE,None)+R(190,120,100,40,SUN,6)+P('M200 120 L280 120 L270 60 L210 60 Z',GREY)
 +P('M246 96 L256 100 L250 108 L242 104 Z',SKY,2)+arrow(320,120,320,160)+arrow(320,160,320,120)+label(390,140,'1.5–2 mm',16,SUN)+tag(110,60,'JEWEL',28))

add('S06-019','A BOW on the cap: MTA direct pulp caps of carious exposures in young teeth were favourable in about 98% for up to 9 years.',
 'A molar with a grey MTA cap over a pink pulp exposure, tied with a bow; a badge says 98%.',
 molar(240,90,1.5,pulp=PINK)+R(216,104,48,16,GREY,6,3)
 +P('M240 80 L200 56 L200 104 Z',CORAL,3)+P('M240 80 L280 56 L280 104 Z',CORAL,3)+C(240,80,9,CORAL,3)
 +label(390,200,'98%',22,MINT)+label(390,250,'up to 9 yrs',14,WHITE)+tag(100,60,'BOW',30))

add('S06-020','CHECK it: partial pulpotomy of traumatic exposures worked in about 96%, whatever the exposure size or delay.',
 'A front tooth with the top 2 mm of pulp removed and capped, next to a big green check and 96%.',
 root1(160,60,1.5,WHITE,PINK)+R(152,66,16,24,GREY,3,3)+label(160,40,'~2 mm off',14,SUN)
 +C(350,170,60,MINT,4)+P('M320 170 L342 196 L384 140','none',8)+label(350,280,'96% · any size or delay',14,WHITE)+tag(360,60,'CHECK',26))

add('S06-021','NOT NARROW: MTA made thicker, more even dentin bridges with less inflammation than calcium hydroxide.',
 'Two bridges over a pulp river: a thick sturdy MTA bridge and a thin wobbly calcium hydroxide bridge.',
 R(40,220,400,60,SKY,0,3)+P('M60 220 Q140 120 220 220 L200 220 Q140 150 80 220 Z',GREY)
 +P('M260 220 Q340 170 420 220','none',4)+L(280,210,280,220,3)+L(400,210,400,220,3)
 +t(140,310,'MTA: thick',15)+t(340,310,'CaOH: thin',15)+tag(240,60,'NOT NARROW',24))

add('S06-022','KEEP IT ALIVE: vital pulp therapy, even full pulpotomy with calcium silicate, is an option in mature teeth with irreversible pulpitis.',
 'A molar with its pulp chamber capped and the root pulps still pink and alive, with a heart above.',
 molar(240,110,1.6,pulp=PINK)+R(206,132,68,18,GREY,6,3)+heart(240,60,0.8)+label(390,230,'mature tooth',14,SKY)+label(390,270,'irreversible OK',14,MINT)
 +tag(110,50,'KEEP IT ALIVE',20))

add('S06-023','AS GARY said, EQUAL: pulpotomy with CEM cement was non-inferior to root canal treatment for irreversible pulpitis in molars at 5 years.',
 'A level balance: a pulpotomy molar on one pan and a root-filled molar on the other, 5 years.',
 P('M240 300 L210 330 L270 330 Z',DARK)+L(240,300,240,100,6)+L(100,110,380,110,6)
 +L(110,110,90,170,2)+L(110,110,130,170,2)+P('M70 170 L150 170 Q110 200 70 170 Z',GREY,3)+molar(110,190,0.6,pulp=PINK)
 +L(370,110,350,170,2)+L(370,110,390,170,2)+P('M330 170 L410 170 Q370 200 330 170 Z',GREY,3)+molar(370,190,0.6,pulp=CORAL)
 +label(240,80,'5 yrs',14,SUN)+tag(240,40,'EQUAL',26,rot=0))

add('S06-024','MINT PLUG: an MTA apical barrier in open-apex teeth healed in about 90%.',
 'A wide-open root tip sealed with a mint-green plug; badge 90%.',
 P('M200 40 L280 40 L300 260 L260 260 L250 220 L230 220 L220 260 L180 260 Z',WHITE)+R(222,200,36,40,MINT,6,3)
 +label(380,200,'~90% healed',16,SUN)+arrow(330,210,266,220)+tag(100,80,'MINT',30))

add('S06-025','GIRAFFE neck roots: regenerative treatment gave more root length and width than MTA or calcium hydroxide apexification.',
 'A giraffe beside two roots: a long, thick regenerated root and a short, thin apexified one.',
 P('M200 60 L250 60 L258 300 L192 300 Z',WHITE)+P('M218 70 L232 70 L230 290 L220 290 Z',PINK,3)
 +P('M320 60 L370 60 L364 200 L326 200 Z',WHITE)+P('M334 70 L356 70 L354 190 L336 190 Z',GREY,3)
 +t(225,330,'regen',15)+t(345,230,'apexification',14)
 +g(R(-30,-40,70,40,SUN,14,3)+L(-24,0,-24,40,5)+L(32,0,32,40,5)+P('M24 -36 L40 -150 L56 -150 L40 -36 Z',SUN,3)+P('M36 -160 L76 -150 L72 -138 L40 -140 Z',SUN,3)+C(56,-152,3,INK,0)+C(0,-22,6,'#b98b5c',0)+C(42,-90,5,'#b98b5c',0),80,290)+tag(110,60,'GIRAFFE',24))

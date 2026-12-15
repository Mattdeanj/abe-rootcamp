from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def rootlesion(x,y,s,r): return root1(x,y,s,WHITE,SKY)+(lesion(x,y+s*185,r) if r else '')

add('S01-002','BRING two films: periapical status is read better from more than one angle.',
 'Two films at different tilts show the same root; a hand brings the second one in.',
 g(film(-60,-45,120,90)+root1(0,-35,0.4,WHITE,SKY),150,170,1,-8)+g(film(-60,-45,120,90)+root1(0,-35,0.4,WHITE,SKY)+lesion(0,40,9),320,170,1,10)
 +t(240,175,'+',40)+label(240,310,'more than one angle',15,MINT)+tag(240,62,'BRING 2',28))

add('S01-004','OAR-stave scale: the Periapical Index scores 1 (normal) to 5 (severe, exacerbating) against reference films.',
 'Five root tips in a row with lesions growing from none to large, numbered 1 to 5, under an oar.',
 ''.join(rootlesion(70+i*85,90,0.55,[0,6,11,16,22][i])+t(70+i*85,310,str(i+1),22) for i in range(5))
 +P('M60 60 L380 60','none',8)+P('M380 60 Q420 46 440 60 Q420 74 380 60 Z',SUN,3)+tag(130,52,'OAR',26))

add('S01-005','ESTRELA means STAR: the CBCT index rates lesions 0 to 5 by size, plus E for expansion and D for destruction.',
 'A row of six stars numbered 0 to 5 above a CBCT slice; two badges read E and D.',
 ''.join(f'<path d="{" ".join(("M" if k==0 else "L")+f"{60+i*72+ (16 if k%2==0 else 7)*__import__("math").cos(-__import__("math").pi/2+k*__import__("math").pi/5):.1f} {120+(16 if k%2==0 else 7)*__import__("math").sin(-__import__("math").pi/2+k*__import__("math").pi/5):.1f}" for k in range(10))} Z" fill="{SUN if i else WHITE}" stroke="{INK}" stroke-width="3"/>'+t(60+i*72,160,str(i),18) for i in range(6))
 +R(150,190,180,110,DARK,14)+C(240,245,30,GREY,3)+label(380,220,'E expansion',14,MINT)+label(380,270,'D destruction',14,PINK)
 +tag(110,64,'STAR 0–5',26))

add('S01-006','LOUD-LOW: a limited-field CBCT dose is a few to a few dozen microsieverts, like a handful of periapicals.',
 'A volume knob turned nearly to low beside a small CBCT unit, and a few periapical films stacked.',
 cbct(150,180,1)+C(330,150,50,WHITE)+L(330,150,300,180,6)+t(270,220,'low',16)+t(392,220,'high',16)
 +''.join(film(270+i*14,250-i*8,60,44) for i in range(4))+label(380,320,'≈ a handful of PAs',14,MINT)+tag(130,62,'LOW',30))

add('S01-007','12 RULES on the clipboard: the 2025 AAE/AAOMR update says limited-field CBCT only when exam and 2D films leave the question open, ALADAIP.',
 'A clipboard of ticked rules labelled 12, with a small CBCT field of view circle and the word ALADAIP.',
 clipboard(60,80,170,230,6)+t(145,300,'12',26)+C(330,170,60,'none',5)+C(330,170,24,SKY,3)+label(330,265,'small FOV',15,MINT)+label(330,305,'ALADAIP',16,SUN)
 +tag(340,70,'12 RULES',26))

add('S01-008','LOW behind the sinus: compared with CBCT, periapicals missed about a third of lesions in upper posterior teeth.',
 'An upper molar with its roots under a grey sinus cloud; one lesion shows and two hide behind the cloud. A label reads 1/3 missed.',
 g(molar(0,0,1,WHITE),240,240,1,180)+P('M120 70 Q240 20 360 70 L360 120 Q240 150 120 120 Z',GREY)+lesion(215,110,14)+lesion(265,112,14)
 +label(240,40,'sinus',14)+label(390,240,'~1/3 missed',15,PINK)+tag(100,320,'LOW',28,rot=0))

add('S01-009','STEIN = stone, the lower jaw: in mandibular molars CBCT found more lesions than periapicals and showed the canal.',
 'A lower molar in a stone-grey jaw block, with two lesions and the mandibular canal drawn below; a CBCT arch sits above.',
 R(80,160,320,150,'#d9d4cc',24)+molar(240,90,0.9)+lesion(222,228,12)+lesion(262,228,12)+P('M90 280 Q240 300 390 280','none',10,' opacity="0.7"')
 +label(400,320,'canal',14)+tag(110,70,'STONE',28))

add('S01-010','EE! New plan: adding a CBCT changed the treatment plan in about 62% of cases.',
 'A startled face next to a plan card with its first choice crossed out and a new one circled, and a 62% badge.',
 C(110,170,50,PINK)+C(92,160,6,INK,0)+C(128,160,6,INK,0)+C(110,190,10,INK,0)+t(110,90,'EE!',30,CORAL)
 +clipboard(220,80,180,200,4,False)+L(256,114,370,114,4,CORAL)+P('M250 160 Q310 140 380 160 Q310 182 250 160 Z','none',4)
 +label(310,320,'~62% changed',16,SUN))

add('S01-011','SLICE it: CBCT found vertical root fractures better than periapicals, axial slices best; root filling lowers specificity.',
 'A loaf of bread with axial slices; one slice shows a root with a crack line.',
 P('M70 140 Q70 90 140 90 L260 90 Q330 90 330 140 L330 260 L70 260 Z','#f0c98a')+''.join(L(110+k*44,96,110+k*44,260,3) for k in range(5))
 +C(400,180,48,WHITE)+C(400,180,16,SKY,3)+crack(372,150,428,210)+label(400,260,'axial slice',14,MINT)+tag(200,62,'SLICE IT',26))

add('S01-012','RUDDER parallel: a root fracture shows on film only when the beam runs nearly parallel to the fracture.',
 'Beam lines from an X-ray cone run parallel through a crack in a root; a second cone at an angle sees nothing.',
 root1(250,60,1.2,WHITE,None)+L(200,180,300,160,5,CORAL)
 +g(R(-30,-22,60,44,GREY,8)+R(-60,-10,30,20,GREY,4),70,175,1,-11)+''.join(L(100,175+k*10-10,420,112+k*10-10,2,TEAL,'6 6') for k in range(3))
 +label(390,300,'beam ∥ fracture',15,MINT)+tag(110,70,'PARALLEL',24))

add('S01-013','BLADE or scanner: CBCT found MB2 canals about as often as sectioning, the gold standard.',
 'A knife cutting a root and a CBCT unit side by side with an equals sign; both show two canals.',
 g(P('M0 0 L80 -10 L80 10 Z',GREY)+R(80,-8,50,16,DARK,4),70,120,1,20)+C(130,220,40,WHITE)+C(118,220,7,TEAL,2)+C(142,220,7,TEAL,2)
 +t(240,225,'=',48)+cbct(350,180,0.8)+C(350,280,30,WHITE)+C(340,280,6,TEAL,2)+C(360,280,6,TEAL,2)+tag(250,62,'BLADE = SCAN',24))

add('S01-014','MORE HOLES found: CBCT shows more persistent lesions after treatment, so success judged on CBCT looks lower than on films.',
 'A magnifying glass over a root-filled tooth finds extra dark holes; a success bar drops.',
 root1(160,70,1.1,WHITE,CORAL)+lesion(160,268,12)+magnifier(170,250,46,'none')+lesion(190,240,8)
 +R(320,120,60,180,WHITE,8)+R(320,190,60,110,TEAL,8)+L(310,150,390,150,3,INK,'5 5')+t(350,140,'2D',14)+t(350,320,'CBCT',14)
 +tag(380,70,'MORE HOLES',22))

add('S01-015','SO LOW: digital periapicals match film quality with less radiation.',
 'A film and a digital sensor side by side with equal quality stars; the sensor has a smaller radiation bar.',
 film(60,100,120,90)+R(280,100,120,90,DARK,20)+R(300,120,80,50,SKY,8,3)
 +R(90,230,60,70,CORAL,6)+R(310,270,60,30,TEAL,6)+t(120,320,'film',15)+t(340,320,'digital',15)+t(240,150,'=',40)+tag(240,62,'SO LOW',28))

add('S01-016','EURO rule: the ESE says CBCT only when 2D imaging is not enough, with a limited field, case by case.',
 'A blue flag with a ring of yellow stars over a small CBCT unit and a sign reading only if 2D fails.',
 R(60,70,160,110,'#3a6ea5',8)+''.join(C(140+40*__import__('math').cos(k*__import__('math').pi/6),125+40*__import__('math').sin(k*__import__('math').pi/6),5,SUN,1) for k in range(12))
 +L(60,70,60,300,6)+cbct(340,180,0.8)+label(330,300,'only if 2D fails',15,MINT)+tag(360,62,'EURO',28))

add('S01-018','LOUD or LOW depends on the field: CBCT doses ran about 5-652 µSv small, 9-560 medium and 46-1073 large field.',
 'Three dose bars for small, medium and large fields of view, the large one tallest, under a volume knob.',
 ''.join(R(90+i*110,280-h,70,h,c,6)+t(125+i*110,300,lb,15)+t(125+i*110,270-h,rng,13) for i,(h,c,lb,rng) in enumerate([(120,MINT,'small','5–652'),(105,SUN,'medium','9–560'),(200,CORAL,'large','46–1073')]))
 +t(240,330,'µSv',15)+C(420,90,30,WHITE)+L(420,90,440,70,5)+tag(150,62,'FOV',28))

add('S02-001','PET podium: cold was about 86% accurate, EPT 81% and heat 71%; a negative cold or EPT is the more reliable sign of necrosis.',
 'A podium: cold on top at 86%, EPT second at 81%, heat third at 71%, with a dog sitting on top.',
 podium(110,300,[86,81,71],['cold','EPT','heat'],[SKY,SUN,CORAL])+g(C(0,0,24,'#d8b48a')+P('M-20 -14 L-30 -32 L-8 -20 Z M20 -14 L30 -32 L8 -20 Z','#b98b5c',3)+C(-8,-2,3,INK,0)+C(8,-2,3,INK,0)+C(0,8,5,INK,0),243,150)
 +tag(380,70,'PET',30))

add('S02-002','MAIN CAR: in a meta-analysis laser Doppler and pulse oximetry were the most accurate pulp tests; cold beat EPT and heat.',
 'A car carries a laser and a pulse-oximeter clip in front; behind it, a small trailer holds a snowflake, a lightning bolt and a flame.',
 P('M90 230 L110 180 Q120 166 140 166 L250 166 Q270 166 280 180 L300 230 Z',TEAL)+R(80,222,230,40,TEAL,12)+C(130,266,20,DARK)+C(260,266,20,DARK)
 +label(150,150,'laser Doppler',13,WHITE)+label(250,128,'pulse ox',13,WHITE)
 +L(310,240,330,240,4)+R(330,210,110,50,SUN,8)+snow(355,235,10)+bolt(390,235,0.5)+t(420,242,'🔥',0)+tag(200,62,'MAIN CAR',26))

add('S02-003','RICH match: clinical diagnosis agreed with histology in about 96% of normal or reversible cases and 84% of irreversible pulpitis.',
 'Two gold coin stacks, a taller one labelled 96% normal or reversible and a shorter one 84% irreversible.',
 ''.join(f'<ellipse cx="{x}" cy="{280-k*18}" rx="44" ry="12" fill="{SUN}" stroke="{INK}" stroke-width="3"/>' for x,n in ((160,10),(320,8)) for k in range(n))
 +t(160,90,'96%',22)+t(320,128,'84%',22)+label(160,320,'normal/reversible',13,MINT)+label(320,320,'irreversible',13,PINK)+tag(400,62,'RICH',26))

add('S02-004','SELTZER fizzles: signs, symptoms and tests matched pulp histology poorly, except total necrosis.',
 'A fizzing glass beside two puzzle pieces that do not fit, labelled symptoms and histology.',
 P('M70 100 L150 100 L140 300 L80 300 Z','#e9f6fb')+''.join(C(90+(k*23)%50,280-k*24,5,WHITE,2) for k in range(8))
 +P('M200 140 H290 V170 Q310 160 310 185 Q310 210 290 200 V240 H200 Z',SKY)+P('M330 150 H420 V250 H330 V215 Q350 225 350 195 Q350 170 330 180 Z',PINK)
 +t(245,270,'symptoms',14)+t(375,275,'histology',14)+tag(250,62,'FIZZLE',28))

add('S02-005','DUMMY clues: clinical signs and symptoms did not reliably predict the histologic pulp state.',
 'A crash-test dummy points at a tooth with a question mark; its symptom cards are blank.',
 g(R(-34,-40,68,90,SUN,16)+C(0,-66,26,SUN)+C(-8,-70,4,INK,0)+C(8,-70,4,INK,0)+L(-12,-56,12,-56,3)+C(-14,-14,8,'none',3)+C(14,-14,8,'none',3),130,210)
 +molar(330,100,0.9)+t(330,140,'?',40,CORAL)+tag(200,62,'DUMMY',28))

add('S02-007','FUSSY young tooth: immature teeth often ignore EPT because A-delta fibres mature late; cold is more reliable.',
 'A young tooth with a wide open apex in a baby bonnet frowns at an EPT probe but shivers at a snowflake.',
 P('M200 80 C200 60 280 60 280 80 L286 200 L300 280 L180 280 L194 200 Z',WHITE)+P('M190 82 Q240 30 290 82','none',6)
 +C(225,120,4,INK,0)+C(255,120,4,INK,0)+P('M228 140 Q240 134 252 140','none',3)
 +bolt(110,150,0.9)+t(110,210,'EPT: …',15)+snow(380,150,20)+t(380,210,'cold: brr!',15)+tag(240,320,'FUSSY',26,rot=0))

add('S02-008','LINES DOWN, pipes open: after trauma a vital tooth may not respond, because nerve conduction fails before blood flow. Call it vital until a radiolucency, sinus tract or abscess shows.',
 'A tooth with a cut telephone wire on one side and a flowing red pipe on the other.',
 root1(240,70,1.1,WHITE,None)+P('M226 90 L226 260','none',6,' stroke-dasharray="10 8"')+P('M256 90 L256 260','none',8)+L(256,90,256,260,6,CORAL)
 +P('M120 150 Q170 130 190 150','none',4)+P('M120 170 L150 180 M150 160 L170 175','none',4)+label(110,210,'nerve: no reply',14,PINK)+label(380,200,'blood: flowing',14,MINT)
 +tag(380,70,'LINES DOWN',22))

add('S02-009','NARROW and SLOW: EPT mainly fires A-delta fibres, and a slowly rising current gives steadier readings.',
 'An EPT dial with a slow ramp arrow and a narrow fibre lighting up.',
 C(160,180,80,WHITE)+''.join(L(160+70*__import__('math').cos(a),180+70*__import__('math').sin(a),160+80*__import__('math').cos(a),180+80*__import__('math').sin(a),3) for a in [3.4+k*0.3 for k in range(10)])
 +L(160,180,110,140,5)+P('M280 280 L440 160 L440 280 Z',MINT)+t(390,260,'slow ramp',15)+L(280,120,440,120,5,SUN)+t(360,105,'A-delta',15)
 +tag(140,62,'NARROW',26))

add('S02-010','Spray beats ice: refrigerant spray is an effective cold stimulus, as good as or better than CO2 snow and better than ice.',
 'A spray can sits on top of the podium, above a CO2 cylinder and an ice cube that comes last.',
 R(205,150,70,150,SKY)+R(215,130,50,24,GREY,6,3)+t(240,230,'spray',16)
 +R(110,220,70,80,GREY,8)+t(145,265,'CO₂',16)+R(310,250,60,50,'#e9f6fb',8)+t(340,282,'ice',15)
 +snow(240,100,16)+tag(240,62,'SPRAY > ICE',22))

add('S02-011','FALSE PLACE: referred pain is common with pulpal pain, rises with intensity, and most often goes to the tooth next door.',
 'Two teeth side by side; the right one is the culprit with a lightning bolt, but the pain arrow points to the left one.',
 molar(150,100,0.9,face='ouch')+molar(330,100,0.9,face='calm')+bolt(330,60,0.8)+P('M320 260 Q240 320 160 260','none',5)+arrow(180,276,160,260)
 +label(240,330,'pain refers next door',14,PINK)+tag(240,62,'FALSE PLACE',24))

add('S02-012','GAZE at the flow: laser Doppler measures pulpal blood flow and can confirm vitality when sensibility tests fail.',
 'A large eye looks at a laser beam hitting a tooth; a wavy flow line appears on a small screen.',
 P('M50 170 Q120 100 190 170 Q120 240 50 170 Z',WHITE)+C(120,170,26,TEAL)+C(120,170,10,INK,0)+L(190,170,280,170,4,CORAL,'8 6')
 +root1(320,80,0.9,WHITE,PINK)+R(370,230,90,60,DARK,8)+P('M378 260 Q390 240 402 260 Q414 280 426 260 Q438 240 450 260','none',3,' stroke="%s"'%'#ffffff' if False else '')+L(378,262,450,262,3,MINT)
 +tag(140,62,'GAZE',28))

add('S02-013','O2 SAT check: pulse oximetry can read pulpal oxygen saturation and tell vital from necrotic pulps.',
 'A pulse-oximeter clip on a tooth with a screen reading O2.',
 molar(200,100,1.0)+R(130,130,140,40,GREY,12)+L(270,150,330,150,4)+R(330,110,110,90,DARK,10)+t(385,150,'SpO₂',16,MINT)+t(385,182,'♥',20,CORAL)
 +tag(140,62,'O₂ SAT',28))

add('S02-014','CAMERA flash on a crack: cracked tooth syndrome, pain on biting and to cold, most often in lower molars.',
 'A camera flashes at a lower molar biting on a stick; a crack line runs down the crown.',
 R(60,90,130,90,DARK,14)+C(125,135,26,SKY,4)+R(70,80,30,14,GREY,4,3)+bolt(210,110,0.7)
 +molar(330,100,1.0)+crack(325,80,340,170)+R(280,70,110,16,'#d8b48a',6,3)+snow(420,170,14)
 +label(330,320,'bite + cold',15,PINK)+tag(130,62,'CAMERA',26))

add('S02-015','RIVER of cracks: craze line, fractured cusp, cracked tooth, split tooth and vertical root fracture.',
 'A wavy river flows past five teeth showing each crack type in order.',
 P('M20 290 Q120 250 240 290 Q360 330 460 290 L460 340 L20 340 Z',SKY,3)
 +''.join(molar(70+i*85,100,0.5)+t(70+i*85,210,lb,12) for i,lb in enumerate(['craze','cusp','cracked','split','VRF']))
 +L(66,92,72,110,2,CORAL)+L(160,90,172,112,4,CORAL)+crack(240,92,246,140,CORAL)+L(325,88,325,170,5,CORAL)+L(406,140,410,190,4,CORAL)
 +tag(240,62,'RIVER',28))

add('S02-016','TAME the J: VRF signs are a narrow isolated pocket, a sinus tract near the margin and a J-shaped or halo lesion, mostly with posts.',
 'A post-retained root with a J-shaped dark line hugging one side, a probe deep in a narrow pocket.',
 root1(220,50,1.25,WHITE,GREY)+R(213,40,14,150,DARK,4,0)+P('M190 130 L180 260 Q190 290 220 286','none',10,' stroke-opacity="0.85"')
 +L(150,40,184,200,4)+label(360,150,'narrow pocket',14,PINK)+label(360,240,'J / halo',15,SUN)+tag(110,70,'TAME J',26))

add('S02-017','TWO PITS: buccal and lingual sinus tracts, or a narrow isolated pocket, strongly suggest a vertical root fracture.',
 'A root in cross-section with two dark pits, one on each side, and arrows to them.',
 P('M120 150 Q240 60 360 150 Q240 240 120 150 Z','#f3e3c3')+C(240,150,30,WHITE)+L(240,122,240,178,4,CORAL)
 +C(130,150,14,DARK)+C(350,150,14,DARK)+label(130,210,'buccal',14)+label(350,210,'lingual',14)+tag(240,300,'TWO PITS',28,rot=0))

add('S02-018','The TUNNEL closes itself: most sinus tracts are lined by granulation tissue, not epithelium, so they heal once the source is treated.',
 'A tunnel from a root tip to the gum, with pink granulation lining and a closing curtain at its exit.',
 root1(160,60,1.0,WHITE,TEAL)+lesion(160,245,16)+P('M170 245 Q260 230 340 170','none',22,' stroke-opacity="0.35"')+P('M170 245 Q260 230 340 170','none',4)
 +R(330,140,70,60,CORAL,8)+label(380,250,'granulation lining',14,PINK)+label(380,290,'closes when treated',14,MINT)+tag(360,70,'TUNNEL',28))

add('S02-019','MILL and GLICK scales: mobility 0 to 3 and furcation I to IV for the perio part of the exam.',
 'A windmill with four sails numbered 0 to 3 beside a molar with a furcation gauge marked I to IV.',
 L(130,140,130,320,8)+''.join(g(P('M0 0 L-10 -70 L10 -70 Z',SKY,3),130,140,1,k*90)+t(130+60*__import__('math').cos(__import__('math').radians(k*90-90)),146+60*__import__('math').sin(__import__('math').radians(k*90-90)),str(k),16) for k in range(4))
 +molar(340,90,0.9)+''.join(t(300+k*28,280,r,15) for k,r in enumerate(['I','II','III','IV']))+L(340,200,340,250,4,CORAL)
 +tag(330,330,'MILL · GLICK',22,rot=0))

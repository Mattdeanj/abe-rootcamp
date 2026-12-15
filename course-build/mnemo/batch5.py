from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def jaw(x,y,w,h): return R(x,y,w,h,'#f3e3c3',22)

add('S03-001','The castaway VOLLEYBALL guards only the highest risk: AHA 2007 keeps prophylaxis for prosthetic valves, prior IE, some congenital defects and transplant valvulopathy.',
 'A volleyball with a face sits beside a heart with a metal valve under a shield; ordinary hearts outside the shield get no pill.',
 C(110,190,60,WHITE)+P('M60 160 Q110 190 160 160 M70 230 Q110 200 150 230','none',3)+C(92,178,5,INK,0)+C(128,178,5,INK,0)+P('M96 206 Q110 214 124 206','none',3)
 +P('M260 110 L330 90 L400 110 L400 180 Q400 240 330 270 Q260 240 260 180 Z',MINT)+heart(330,170,1.2)+R(318,150,24,24,GREY,4,3)
 +label(330,310,'highest risk only',15,SUN)+tag(110,70,'VOLLEYBALL',22))

add('S03-002','SOLO joint, no pill: the ADA 2015 guideline does not generally recommend antibiotics before dental work for prosthetic joints.',
 'A hip replacement standing alone with a crossed-out pill beside it.',
 C(170,110,34,GREY)+R(158,140,24,150,GREY,8)+P('M140 300 L200 300 L190 320 L150 320 Z',GREY,3)
 +pill(330,170,1.2,CORAL,WHITE,-20)+nosign(330,170,64)+tag(240,62,'SOLO JOINT',26))

add('S03-003','FOE + SUGAR: diabetic patients with a preoperative lesion had lower odds of a successful outcome.',
 'A sugar cube with a scowl stands on a root tip lesion; a success meter dips.',
 root1(150,60,1.0,WHITE,SKY)+lesion(150,245,18)+R(220,190,70,70,WHITE,8)+P('M232 206 L246 214 M278 206 L264 214','none',3)+P('M240 240 Q255 230 270 240','none',3)
 +C(380,200,50,WHITE)+L(380,200,348,226,5,CORAL)+t(380,280,'success',15)+tag(150,320,'FOE + SUGAR',22,rot=0))

add('S03-004','SUGAR takes its toll: diabetes went with a greater risk of losing root-filled teeth.',
 'A sugar bowl on one side; a root-filled tooth walks out the door on the other.',
 P('M70 200 Q70 270 130 270 Q190 270 190 200 Z',WHITE)+R(80,180,100,24,SKY,6,3)+t(130,240,'SUGAR',15)
 +R(300,90,120,200,'#d8b48a',8)+R(310,100,100,190,DARK,4)+root1(340,120,0.7,WHITE,CORAL)+arrow(250,200,290,200)
 +label(240,320,'more root-filled teeth lost',14,PINK)+tag(130,70,'SUGAR TOLL',24))

add('S03-005','AMINO, maybe: diabetes and some systemic diseases may mean poorer outcomes, but the evidence is limited.',
 'A balance scale tipping slightly toward a sugar cube, with a large question mark above.',
 L(240,110,240,290,5)+L(130,140,350,120,5)+P('M110 140 L150 140 L160 180 L100 180 Z',SUN,3)+P('M330 120 L370 120 L380 160 L320 160 Z',SUN,3)
 +R(118,150,24,24,WHITE,3,3)+t(240,100,'?',48,CORAL)+R(200,290,80,16,GREY,4,3)+tag(370,300,'MAYBE',26))

add('S03-006','LINK, not cause: an umbrella review tied apical periodontitis to cardiovascular disease without proving causation.',
 'A heart and a tooth with a lesion joined by a dotted chain; a sign reads not proven cause.',
 heart(140,170,1.6)+molar(340,90,0.8)+lesion(340,215,14)+P('M190 170 Q240 140 300 160','none',4,' stroke-dasharray="6 8"')
 +label(240,300,'association ≠ cause',16,SUN)+tag(240,62,'UMBRELLA',24))

add('S03-007','RUG over the bone: AAOMS 2022 says MRONJ risk is low at osteoporosis doses, higher at cancer doses; choose root canal over extraction.',
 'A bone with a patch exposed; a tooth gets a root canal file while forceps are crossed out. Two pill bottles read low dose and high dose.',
 jaw(50,170,260,120)+P('M120 170 Q150 150 180 170 L170 200 Q150 210 130 200 Z','#f9f3e3',3)+molar(240,90,0.6)+L(240,40,240,130,5,TEAL)
 +g(L(0,0,30,60,6)+L(30,0,0,60,6),350,100)+nosign(365,130,40)
 +label(120,320,'osteoporosis: low',13,MINT)+label(300,320,'cancer dose: higher',13,PINK)+tag(110,80,'RCT > PULL',22))

add('S03-008','The CAT guards the tooth: case reports of jaw necrosis in bisphosphonate patients favour root canal therapy over extraction.',
 'A cat stands in front of a tooth, hissing at an approaching pair of forceps.',
 molar(320,110,0.9)+g(C(0,0,40,'#d8b48a')+P('M-34 -24 L-40 -62 L-12 -36 Z M34 -24 L40 -62 L12 -36 Z','#d8b48a',3)+C(-14,-6,5,INK,0)+C(14,-6,5,INK,0)+P('M-10 14 Q0 8 10 14','none',3)+L(-40,6,-64,0,2)+L(40,6,64,0,2),190,220)
 +g(L(0,0,40,70,7)+L(40,0,0,70,7),60,80)+t(120,140,'HISS',16,CORAL)+tag(330,320,'CAT GUARD',24,rot=0))

add('S03-009','SICKLE moon over a quiet tooth: sickle cell anaemia patients had more pulp necrosis in intact teeth.',
 'A crescent sickle moon above an intact tooth with a grey dead pulp.',
 C(140,140,70,SUN)+C(175,115,62,BG,0)+molar(330,100,1.0,face='sad',pulp=GREY)+label(330,320,'intact but necrotic',15,PINK)+tag(130,300,'SICKLE',26,rot=0))

add('S03-010','Let it NAP: do not routinely stop aspirin or clopidogrel before dental surgery; bleeding is handled locally.',
 'An aspirin pill sleeps on a pillow while gauze and a suture sit ready beside it.',
 R(80,200,180,60,WHITE,30)+C(170,190,50,WHITE)+t(170,198,'ASA',20)+t(240,120,'z z z',22,DARK,rot=-10)
 +gauze(350,170)+P('M330 240 Q350 220 370 240 Q390 260 410 240','none',4)+label(350,300,'stop nothing; local care',14,MINT)+tag(110,70,'NAP',28))

add('S03-011','CAPLET stays put: most dental work goes ahead without stopping anticoagulants, with local haemostatic measures.',
 'A blood-thinner caplet with a keep sign beside gauze and a cold pack.',
 pill(150,170,1.5,TEAL,WHITE,0,'')+label(150,240,'keep taking',15,MINT)+gauze(340,150)+R(310,210,60,40,SKY,8)+label(340,290,'local haemostasis',14)+tag(240,62,'CAPLET',28))

add('S03-012','PACE is fine: apex locators and pulp testers did not upset pacemakers or defibrillators in the patients tested.',
 'A heart with a pacemaker box gives a thumbs up to an apex locator.',
 heart(140,180,1.6)+R(170,110,46,36,GREY,8)+L(193,146,160,170,3)+R(290,120,130,90,WHITE,10)+t(355,160,'APEX',16)+L(300,190,410,190,3,TEAL)
 +P('M230 240 Q250 220 270 240','none',4)+label(240,310,'no interference',16,MINT)+tag(380,62,'PACE OK',24))

add('S03-013','CRY-ner from the HEART: cardiac ischaemia can feel like jaw or tooth pain, and local anaesthetic does not relieve it.',
 'A heart shoots a lightning bolt up to the jaw; an anaesthetic syringe beside it has no effect.',
 heart(130,230,1.4)+P('M150 200 Q220 120 300 110','none',4,' stroke-dasharray="6 6"')+bolt(300,100,0.9)+molar(380,110,0.6,face='ouch')
 +g(R(-50,-8,100,16,WHITE,6,3)+L(50,0,80,0,3)+R(-70,-12,20,24,GREY,4,3),260,270)+t(370,280,'no relief',15,CORAL)+tag(120,70,'HEART ACHE',22))

add('S03-014','Three CAUTION signs: short NSAID courses are fairly safe, but watch the gut, kidneys and heart.',
 'Three yellow warning triangles over a stomach, a kidney and a heart; an ibuprofen pill in front.',
 ''.join(P(f'M{x} 80 L{x+50} 170 L{x-50} 170 Z',SUN,4)+t(x,150,'!',36) for x in (110,240,370))
 +P('M80 230 Q110 210 140 240 Q120 280 90 260 Z',PINK)+P('M230 210 Q260 220 250 250 Q240 290 220 260 Q200 230 230 210 Z',CORAL)+heart(370,240,0.9)
 +label(110,310,'GI',14)+label(240,310,'kidney',14)+label(370,310,'heart',14))

add('S03-015','HAZ-ard check on anaesthetics: articaine and prilocaine paresthesia, methaemoglobinaemia with prilocaine or benzocaine, lower doses in liver disease.',
 'Local anaesthetic cartridges under a hazard sign, with a small liver and a blue-tinged face.',
 ''.join(R(80+k*50,150,36,130,WHITE,8)+R(80+k*50,150,36,20,[CORAL,SUN,SKY][k],6,3) for k in range(3))
 +P('M320 80 L390 200 L250 200 Z',SUN)+t(320,180,'!',48)+P('M290 250 Q330 230 380 250 Q360 290 310 290 Z','#a0522d')+t(335,320,'liver ↓ dose',14)
 +tag(140,90,'HAZ',28))

add('S03-016','STAY INSIDE the canal: bacteraemia was rare within the canal but appeared when necrotic canals were over-instrumented.',
 'A file pokes through the root tip and bugs slip into a red blood vessel below.',
 root1(220,40,1.2,WHITE,SKY)+L(220,60,220,290,5)+P('M100 300 Q240 270 380 300','none',16,' stroke-opacity="0.6"')+L(100,300,380,300,0)
 +bug(205,300,9)+bug(245,296,9)+nosign(380,150,40)+tag(110,90,'STAY INSIDE',22))

add('S03-017','The LITTLE book: the standard reference for managing medically compromised patients, ASA status, interactions and emergencies.',
 'A small thick book with a stethoscope draped over it and an ASA ladder beside it.',
 book(140,110,140,180,TEAL,'LITTLE')+P('M160 110 Q120 60 200 70 Q260 80 240 120','none',5)+C(240,124,10,GREY,3)
 +''.join(R(330,270-k*45,90,36,[MINT,SUN,PINK,CORAL][k],6,3)+t(375,295-k*45,'ASA '+['I','II','III','IV'][k],14) for k in range(4)))

add('S03-018','BRUSH beats PILLS: AHA 2021 kept the same highest-risk groups, stressed oral hygiene, and dropped clindamycin for penicillin allergy.',
 'A toothbrush stands tall beside a pill marked CLINDA that is crossed out.',
 R(110,60,26,190,TEAL,10)+R(100,40,46,40,WHITE,6,3)+''.join(L(108+k*8,40,108+k*8,20,3) for k in range(5))
 +pill(320,170,1.3,CORAL,WHITE,-15,'CLINDA')+nosign(320,170,70)+label(240,310,'hygiene first',16,MINT)+tag(330,62,'BRUSH > PILL',22))

add('S04-001','The DICTIONARY: the 2009 AAE consensus set the pulpal and periapical terms used on the exam.',
 'An open dictionary with entries reading normal, reversible, irreversible and necrosis.',
 P('M60 100 Q150 80 240 100 L240 300 Q150 280 60 300 Z',WHITE)+P('M240 100 Q330 80 420 100 L420 300 Q330 280 240 300 Z',WHITE)
 +''.join(t(150,140+k*36,w,15,w=700) for k,w in enumerate(['normal','reversible','irreversible','necrosis']))
 +''.join(t(330,140+k*36,w,15,w=700) for k,w in enumerate(['SAP','AAP','AAA','CAA']))+tag(240,62,'DICTIONARY',24))

add('S04-002','NEAR half granuloma: about half the lesions were granulomas, a third abscesses and 15% cysts (about 9% true, 6% pocket).',
 'A pie chart: half teal granuloma, a third coral abscess, a small blue slice cyst.',
 pie(160,190,100,[(0.5,TEAL),(0.35,CORAL),(0.15,SKY)])+label(360,130,'granuloma ~½',14,MINT)+label(360,180,'abscess ~⅓',14,PINK)+label(360,230,'cyst 15%',14,SKY)+t(360,270,'9% true · 6% pocket',13)
 +tag(380,62,'NEAR HALF',22))

add('S04-004','ROOT DAMAGE? The 2017 workshop sorts endo-perio lesions by root damage first, then periodontitis status.',
 'A signpost forks into root damage yes and root damage no, each with a small tooth.',
 L(240,120,240,320,8)+P('M240 130 L120 100 L110 125 L240 160 Z',CORAL)+P('M240 170 L370 140 L380 165 L240 200 Z',MINT)
 +t(160,124,'damage',14,WHITE)+t(320,170,'no damage',14)+molar(90,200,0.5)+L(85,220,95,260,3,CORAL)+molar(400,200,0.5)
 +tag(240,62,'ROOT DAMAGE?',24))

add('S04-005','IT SHRINKS: most condensing osteitis partly or fully regresses after root canal treatment.',
 'A root tip with a big white sclerotic cloud, an arrow, then the same root with a small cloud.',
 root1(130,60,0.9,WHITE,CORAL)+C(130,240,46,WHITE,4)+arrow(200,220,270,220)+root1(340,60,0.9,WHITE,CORAL)+C(340,240,18,WHITE,4)
 +label(240,320,'after RCT',15,MINT)+tag(240,140,'IT SHRINKS',22,rot=0))

add('S04-006','VITAL? Then WATCH: cemento-osseous dysplasia looks like apical periodontitis but the teeth test vital; monitor only.',
 'Three lower incisors with round shadows at their tips respond to cold with smiles; a pair of binoculars sits beside them.',
 ''.join(root1(110+k*70,60,0.7,WHITE,PINK)+C(110+k*70,195,16,'#c9c2b6',3) for k in range(3))+snow(180,40,12)
 +C(380,150,24,DARK)+C(430,150,24,DARK)+R(390,130,30,20,GREY,4,3)+label(240,290,'vital: monitor',15,MINT)+tag(390,70,'WATCH',26))

add('S04-007','IMPOSTER lesions: of 1,521 biopsies treated as periapical, a small but important share were not endodontic.',
 'A lesion at a root tip wears a disguise with glasses and a moustache.',
 root1(220,40,1.1,WHITE,SKY)+C(220,250,36,DARK)+C(206,246,10,'none',3).replace(INK,WHITE)+C(234,246,10,'none',3).replace(INK,WHITE)+P('M204 266 Q220 256 236 266','none',4).replace(INK,WHITE)
 +label(380,200,'1,521 biopsies',15)+label(380,240,'some not endo',15,PINK)+tag(110,80,'IMPOSTER',24))

add('S04-008','SINUS MAIL: CBCT often shows sinus mucosal thickening with apical periodontitis on upper back teeth.',
 'An upper molar root pokes into a sinus shaped like a mailbox whose floor lining is thickened.',
 R(90,60,300,140,WHITE,20)+R(90,160,300,40,PINK,10)+L(390,80,430,80,6)+P('M430 80 L430 120 L410 110 Z',CORAL,3)
 +g(molar(0,0,0.9),240,320,1,180)+lesion(225,205,12)+label(240,110,'thickened lining',14,PINK)+tag(130,300,'SINUS MAIL',22,rot=0))

add('S04-009','NIX the pain? About 5% of teeth still hurt 6 months or more after treatment, and about half of that is not from the tooth.',
 'Twenty small teeth in a grid; one has a lightning bolt. A split badge reads half non-odontogenic.',
 ''.join(R(80+(k%10)*34,110+(k//10)*60,24,40,CORAL if k==7 else WHITE,8,3) for k in range(20))
 +bolt(250,90,0.6)+label(240,270,'~5% persistent pain',15,PINK)+label(240,310,'~half not from the tooth',14,MINT)+tag(390,62,'NIX?',24))

add('S04-010','The RIGHT trigger: masseter trigger points refer pain to teeth, especially lower molars.',
 'A face profile with a red trigger dot in the jaw muscle and an arrow to a lower molar.',
 P('M120 300 L120 230 Q80 220 84 180 L70 168 L86 150 Q80 70 170 60 Q270 60 280 150 Q284 220 230 250 L232 300 Z',PINK)
 +C(200,200,12,CORAL,3)+P('M206 206 Q260 260 330 250','none',4)+arrow(310,252,330,250)+molar(380,170,0.55,face='ouch')+tag(380,80,'TRIGGER',24))

add('S04-011','CALCIFIED? Watch: canal obliteration follows many luxations, only about 1 in 10-20 become necrotic, so treat only with disease.',
 'A front tooth with a nearly closed canal, a yellow crown, and binoculars; a small badge reads 1 in 10-20.',
 root1(180,60,1.2,'#f6e4a0',None)+L(180,90,180,250,2,GREY)+C(340,150,22,DARK)+C(388,150,22,DARK)+R(350,132,26,18,GREY,4,3)
 +label(360,230,'1 in 10–20 necrose',14,PINK)+tag(320,320,'CALCIFIED: WATCH',18,rot=0))

add('S04-012','HEIGHT-SAY 1 to 4: invasive cervical resorption is classed by how deep it invades; ortho, trauma and bleaching predispose.',
 'Four teeth with a resorption bite growing deeper at the neck, numbered 1 to 4.',
 ''.join(root1(90+k*100,60,0.75,WHITE,SKY)+C(110+k*100-20,110,10+k*6,CORAL,3)+t(90+k*100,250,str(k+1),22) for k in range(4))
 +label(330,310,'ortho · trauma · bleaching',14,SUN)+tag(100,310,'HEIGHT-SAY',18,rot=0))

add('S04-013','3D CUBE: the ESE classifies external cervical resorption on CBCT by height, spread around the root and pulp proximity.',
 'A cube with three labelled axes: height, circumference and pulp proximity.',
 P('M160 130 L300 130 L300 270 L160 270 Z',SKY)+P('M160 130 L210 90 L350 90 L300 130 Z',MINT)+P('M300 130 L350 90 L350 230 L300 270 Z',SUN)
 +label(120,200,'height',14)+label(330,60,'spread',14)+label(410,200,'pulp',14)+tag(240,320,'3D CUBE',26,rot=0))

add('S04-014','The SHIFT test: internal resorption is an even oval that stays centred on angled films; external resorption moves with the angle.',
 'Two pairs of root films: in one the oval stays on the canal, in the other the defect slides sideways between views.',
 ''.join(root1(x,70,0.7,WHITE,SKY) for x in (80,160,300,380))+C(80,160,16,DARK)+C(160,160,16,DARK)+C(300,150,13,DARK)+C(394,170,13,DARK)
 +label(120,290,'internal: stays',14,MINT)+label(340,290,'external: shifts',14,PINK)+tag(240,62,'SHIFT',26))

add('S04-015','SEE-O who cracks: older patients, lower molars and teeth with non-bonded restorations.',
 'An older person with glasses chews; a lower molar with a silver filling shows a crack.',
 person(120,170,1.1,SKY)+C(112,180,8,'none',3)+C(128,180,8,'none',3)+P('M90 165 Q120 140 150 165','none',3,' stroke-opacity="0.4"')
 +molar(320,100,1.0)+R(300,96,40,20,GREY,4,3)+crack(330,100,340,190)+label(240,320,'older · lower molar · non-bonded',14,SUN)+tag(120,80,'SEE-O',26))

add('S04-016','50 µm gap: CBCT detected fractures better once the separation was over about 50 micrometres.',
 'A root split by a crack whose gap is measured with calipers reading 50 µm.',
 root1(200,50,1.2,WHITE,None)+L(204,70,196,280,4,CORAL)+P('M290 140 L380 140 L380 160 L300 160 L300 260 L290 260 Z',GREY)+P('M330 160 L330 230 L340 230 L340 160 Z',GREY,3)
 +label(360,280,'≈ 50 µm',16,SUN)+tag(110,80,'GAP',28))

add('S04-017','WOLF grades the pulpitis: initial, mild, moderate or severe, each matched to a vital pulp therapy instead of automatic RCT.',
 'A four-step ladder from initial to severe; small icons for capping, partial and full pulpotomy and root canal sit on each step.',
 ''.join(R(60+k*95,240-k*45,90,60+k*45,[MINT,SUN,PINK,CORAL][k],8)+t(105+k*95,262-k*45,['initial','mild','moderate','severe'][k],13) for k in range(4))
 +''.join(t(105+k*95,225-k*45,['cap','partial','full','RCT'][k],13,w=800) for k in range(4))+tag(130,70,'4 GRADES',24))

add('S04-018','ECR: four roads: classify on CBCT, then external repair, internal repair, monitoring or extraction.',
 'A crossroads with four signposts: external repair, internal repair, monitor and extract.',
 L(240,100,240,320,8)+''.join(P(f'M240 {120+k*42} L{240+s*150} {110+k*42} L{240+s*160} {128+k*42} L{240+s*150} {146+k*42} L240 {150+k*42} Z',c,3)+t(240+s*80,{0:136,1:178,2:220,3:262}[k],lb,13) for k,(s,c,lb) in enumerate([(-1,MINT,'external'),(1,SUN,'internal'),(-1,SKY,'monitor'),(1,PINK,'extract')]))
 +tag(240,62,'ECR: 4 ROADS',24))

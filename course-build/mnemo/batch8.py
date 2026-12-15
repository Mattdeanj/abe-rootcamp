from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def bugs(pts,r=9,fill=CORAL): return ''.join(bug(x,y,r,fill) for x,y in pts)
def bottle(x,y,lab,fill=SKY): return R(x-26,y,52,90,fill,10)+R(x-10,y-22,20,24,WHITE,4,3)+t(x,y+52,lab,13)
def syringe(x,y,s=1,fill=SKY,rot=0): return g(R(-60,-14,90,28,fill,6,3)+R(30,-4,40,8,GREY,2,3)+L(-60,-22,-60,22,4)+R(-84,-6,24,12,WHITE,2,3),x,y,s,rot)
def check(x,y,r=22): return C(x,y,r,MINT,3)+P(f'M{x-11} {y} L{x-3} {y+9} L{x+12} {y-9}','none',5)

add('S06-026','A MILD MARTINI for stem cells: 1.5% hypochlorite then 17% EDTA keeps the apical papilla stem cells alive.',
 'A martini glass labelled 1.5% toasts a group of smiling stem cells at an open root tip; a strong bottle is crossed out.',
 P('M120 80 L220 80 L170 150 Z',SKY)+L(170,150,170,230,5)+L(140,232,200,232,5)+C(150,100,8,MINT,3)+t(170,72,'1.5%',16)
 +bottle(110,250,'EDTA',MINT)
 +P('M300 60 L380 60 L400 240 L360 240 L350 210 L330 210 L320 240 L280 240 Z',WHITE)
 +''.join(C(x,270,13,PINK,3)+C(x-4,267,2,INK,0)+C(x+4,267,2,INK,0) for x in (310,340,370))+t(340,310,'stem cells OK',14)
 +tag(240,40,'MILD MARTINI',22,rot=0))

add('S06-027','PETRI-NO epi: at the second regenerative visit use an anaesthetic without vasoconstrictor so the canal will bleed.',
 'A syringe with a crossed-out epi bottle beside it, and a red blood drop filling an open root canal.',
 syringe(150,110,1.2)+R(70,170,70,90,WHITE,8)+t(105,220,'epi',18)+nosign(105,215,46)
 +P('M300 60 L380 60 L396 250 L284 250 Z',WHITE)+P('M326 70 L354 70 L356 240 L324 240 Z',CORAL,3)
 +P('M340 270 Q326 296 340 310 Q354 296 340 270 Z',CORAL,3)+label(240,320,'want bleeding',14,PINK)+tag(380,34,'NO EPI',24))

add('S06-028','CUT 3 with KIM: resecting 3 mm of root end removes about 98% of apical ramifications and 93% of lateral canals.',
 'A root tip with many little branches; a dashed line 3 mm up and scissors cut off the branchy end.',
 P('M200 30 L280 30 L272 220 Q240 260 208 220 Z',WHITE)+L(240,40,240,240,4)
 +''.join(L(240,200+k*12,240+(28 if k%2 else -28),210+k*12,3) for k in range(4))
 +L(170,190,310,190,4,CORAL,'10 8')+arrow(330,190,330,250)+arrow(330,250,330,190)+label(390,220,'3 mm',16,SUN)
 +g(C(-14,-10,10,WHITE,3)+C(-14,10,10,WHITE,3)+L(-6,-6,30,6,4)+L(-6,6,30,-6,4),130,190)
 +label(240,310,'98% ramifications · 93% laterals',13,MINT)+tag(100,60,'CUT 3',26))

add('S06-029','A CAR down the canal: ultrasonic tips cut a 3 mm class I root-end preparation parallel to the canal, with little bevel.',
 'A small car drives straight up into a root end from below, following the canal; sound waves trail behind.',
 P('M200 30 L280 30 L272 230 L208 230 Z',WHITE)+P('M232 40 L248 40 L250 230 L230 230 Z',SKY,3)+R(228,190,24,40,GREY,3,3)
 +g(R(-40,-14,80,28,CORAL,10)+R(-22,-34,44,22,SKY,6,3)+C(-22,16,9,DARK,3)+C(22,16,9,DARK,3),240,290,1,0)
 +''.join(P(f'M{170-k*14} 280 Q{160-k*14} 290 {170-k*14} 300','none',3) for k in range(3))
 +label(380,210,'3 mm, parallel',15,SUN)+tag(100,60,'CAR',30))

add('S06-030','TIGHT LID: as a root-end filling, MTA leaked less dye than amalgam, IRM and Super EBA.',
 'Four root-end fillings under dye: amalgam, IRM and EBA let blue dye seep in; MTA stays clean.',
 ''.join(P(f'M{x-28} 90 L{x+28} 90 L{x+22} 250 L{x-22} 250 Z',WHITE)+R(x-14,210,28,40,f,3,3)+(L(x,210,x,150,6,'#3d6fb6') if lab!='MTA' else check(x,140,18))+t(x,290,lab,14)
  for x,lab,f in [(90,'amalgam',GREY),(190,'IRM',WHITE),(290,'EBA',SUN),(390,'MTA',MINT)])
 +tag(240,46,'TIGHT LID',24,rot=0))

add('S06-031','HIGHER class, lower success: topical trichloroacetic acid, curettage and glass ionomer worked for class 1–2 invasive resorption, less for 3, rarely 4.',
 'A staircase of four steps going down from class 1 to class 4, with a smiling tooth at the top and a sad tooth at the bottom.',
 ''.join(R(60+k*90,90+k*50,90,260-(90+k*50),[MINT,MINT,SUN,CORAL][k],4)+t(105+k*90,(120+k*50) if k<3 else 290,f'class {k+1}',14) for k in range(4))
 +molar(105,30,0.45,face='happy')+molar(448,250,0.4,face='sad')+label(380,60,'TCA + curette + GI',13,WHITE)+tag(220,40,'HIGHER',24))

add('S06-032','GOT MILK? Avulsion: replant at once, else store in HBSS, milk or saline; flexible splint 2 weeks; start RCT within 2 weeks in mature teeth.',
 'A milk carton next to a knocked-out tooth, a flexible splint wire, and a calendar showing 2 weeks.',
 P('M80 110 L170 110 L170 300 L80 300 Z',WHITE)+P('M80 110 L125 70 L170 110 Z',SKY)+t(125,200,'MILK',18)+t(125,230,'HBSS',13)
 +root1(260,90,0.8,WHITE,PINK)+P('M220 250 Q260 236 300 250','none',4).replace(INK,GREY)
 +R(330,110,110,110,WHITE,10)+R(330,110,110,32,CORAL,10)+t(385,190,'2 wk',24)+t(385,250,'splint · RCT',14)
 +tag(240,40,'GOT MILK?',24,rot=0))

add('S06-033','EARLY TROOPS: in replanted teeth, pulp extirpation and calcium hydroxide within 1–2 weeks prevented inflammatory resorption.',
 'Two replanted teeth: one gets calcium hydroxide early and stays smooth; the untreated one has a root eaten away.',
 root1(140,70,1.1,WHITE,SKY)+check(140,300,20)+t(60,170,'1–2',16)+t(60,190,'wk',14)
 +P('M310 70 C310 50 370 50 370 70 L372 125 L362 250 C350 262 330 262 318 250 L308 125 Z',WHITE)
 +P('M310 170 Q330 160 330 190 Q330 210 310 210','none',4).replace(INK,CORAL)+P('M372 150 Q352 170 368 200','none',4).replace(INK,CORAL)+t(340,300,'untreated',14)
 +tag(240,30,'EARLY TROOPS',22,rot=0))

add('S06-034','BOOMERANG tooth: intentional replantation, out and straight back, survived about 88%; an option when surgery is not feasible.',
 'A tooth thrown like a boomerang in a curved arrow from the socket and back into it, labelled 88%.',
 R(160,240,160,60,PINK,20)+P('M220 240 Q240 290 260 240','none',4)+root1(240,60,0.7,WHITE,GREY)
 +P('M200 110 Q90 100 120 220','none',4,' stroke-dasharray="10 8"')+arrow(280,200,272,240)+P('M280 110 Q380 120 280 200','none',4,' stroke-dasharray="10 8"')
 +label(400,280,'~88%',20,MINT)+tag(110,50,'BOOMERANG',22))

add('S06-035','MICRO SET: microsurgery with a microscope and ultrasonic tips healed about 94%, against about 59% for traditional root-end surgery.',
 'A microscope next to two bars: tall for microsurgery, shorter for traditional surgery.',
 g(R(-20,-90,40,100,GREY,8)+C(0,-100,26,SKY,4)+R(-50,10,100,18,DARK,4)+L(0,28,0,70,6)+R(-40,70,80,14,DARK,4),110,190)
 +bars(230,290,[94,59],['micro','traditional'],[MINT,CORAL],h=180,bw=70,gap=50)+tag(380,46,'MICRO SET',22))

add('S06-036','DUNK the S3: the first GRADE-based S3 endodontic guideline grades recommendations from diagnosis to surgery, including pulpotomy for symptomatic vital teeth.',
 'A book labelled S3 is dunked through a basketball hoop; graded stars appear beside it.',
 R(260,70,140,10,CORAL,4,3)+''.join(L(270+k*24,80,280+k*20,150,3) for k in range(6))+R(300,30,10,40,GREY,2,3)
 +book(260,140,110,140,'#21786e','S3')+''.join(t(100,130+k*50,'★'*(3-k),28,SUN) for k in range(3))+tag(110,320,'DUNK',28,rot=0))

add('S06-037','DUNK only the soft stuff: in deep caries remove caries selectively; cap or pulpotomise exposed vital pulps with calcium silicate, mature teeth too.',
 'A molar with a deep cavity: the leathery caries next to the pulp is left in place under a grey calcium silicate layer.',
 molar(240,90,1.6,pulp=PINK)+P('M200 92 Q240 140 284 92 Z',WHITE,3)+P('M214 112 Q240 128 268 112 L262 122 Q240 136 218 122 Z','#8a5a3c',3)
 +R(214,100,56,12,GREY,4,3)+label(370,250,'leave the deepest',14,SUN)+arrow(330,236,270,124)+label(370,300,'mature teeth too',14,MINT)
 +tag(100,60,'DUNK',28))

add('S06-038','NEW PLAYBOOK, 2026: revised trauma guidelines adapt the 2020 international protocols for endodontists, with longer follow-up and CBCT when indicated.',
 'An open playbook with a tooth, a calendar and a CBCT scanner drawn on its pages, labelled revised.',
 P('M60 90 L240 110 L240 300 L60 280 Z',WHITE)+P('M420 90 L240 110 L240 300 L420 280 Z',WHITE)
 +root1(150,140,0.6,WHITE,PINK)+R(300,140,70,60,WHITE,6,3)+R(300,140,70,18,CORAL,6,3)+cbct(330,240,0.5)
 +label(240,330,'revised',16,SUN)+tag(240,50,'NEW PLAYBOOK',22,rot=0))

add('S06-039','ONE CONE: single-cone obturation with bioceramic sealer succeeded in about 91%, like warm vertical; sealer puffs did not lower success.',
 'An ice cream cone of gutta-percha sits in a canal with a small puff of sealer at the apex, labelled 91%.',
 P('M200 30 L280 30 L262 250 L218 250 Z',WHITE)+P('M228 40 L252 40 L242 244 L238 244 Z',CORAL,3)+C(240,40,24,PINK,3)
 +C(240,262,12,WHITE,3)+label(370,260,'puff OK',14,MINT)+label(380,150,'~91%',20,SUN)+tag(110,70,'ONE CONE',24))

add('S06-040','CUSHY result, soft evidence: coronal pulpotomy in mature teeth with irreversible pulpitis succeeded over 90% at 12 months, but evidence quality was low.',
 'A molar resting on a soft cushion with >90% above it, and a wobbly, low-quality evidence block beside it.',
 R(100,250,280,50,PINK,24)+molar(240,100,1.1,pulp=PINK)+R(220,118,40,12,GREY,4,3)+label(240,60,'>90% at 12 mo',15,MINT)
 +g(R(-30,-30,60,60,GREY,4),400,180,1,14)+t(400,240,'low quality',13)+tag(100,60,'CUSHY',26))

add('S06-041','FEATHER-light differences: pooled pulpotomy success 86% in irreversible pulpitis (84% symptomatic vs 91% not; 83% closed vs 96% open apex).',
 'A feather above four bars: symptomatic 84, asymptomatic 91, closed apex 83, open apex 96; pooled 86%.',
 bars(70,300,[84,91,83,96],['sympt.','asympt.','closed','open'],[CORAL,MINT,SKY,SUN],h=170,bw=56,gap=34)
 +P('M380 40 Q460 60 400 110 Q370 80 380 40 Z',WHITE,3)+L(380,40,404,110,3)+label(120,60,'pooled 86%',15,SUN)+tag(300,40,'FEATHER',22))

add('S06-042','A CASTLE consensus: expert position on endodontic care of traumatised permanent teeth, pulp preservation and when to start RCT; builds on the 2020 guidelines.',
 'A castle made of a front tooth, with a flag, guarding a living pink pulp inside.',
 P('M150 110 L150 300 L330 300 L330 110 L300 110 L300 140 L270 140 L270 110 L210 110 L210 140 L180 140 L180 110 Z',WHITE)
 +R(220,190,40,110,PINK,20,3)+L(240,110,240,40,4)+P('M240 40 L290 54 L240 68 Z',CORAL,3)+label(400,200,'pulp first',14,MINT)+tag(100,50,'CASTLE',26))

add('S06-043','CONNECT the dots: a printed guide template found calcified canals faster and with less tooth loss than freehand access, whatever the operator.',
 'A 3D-printed template with a sleeve sits on a front tooth; a dotted line connects the sleeve straight to a hidden canal.',
 root1(240,110,1.2,WHITE,None)+L(240,150,240,300,3,GREY,'4 6')+R(170,60,140,46,SKY,10)+R(226,30,28,40,GREY,4,3)
 +L(240,10,240,130,6)+''.join(C(240,150+k*30,5,CORAL,0) for k in range(5))+label(390,200,'less tooth lost',14,MINT)+label(390,250,'faster',14,SUN)
 +tag(100,60,'CONNECT',24))

add('S06-044','THE RECIPE for regeneration: visit 1, gentle 1.5% hypochlorite and a low-dose paste or calcium hydroxide for 1–4 weeks; visit 2, EDTA, bleeding, a collagen matrix and a calcium silicate cap.',
 'A recipe card with two steps: visit 1 bottle and paste; visit 2 blood drop and cap.',
 R(70,60,340,250,WHITE,12)+L(70,110,410,110,3,CORAL)+t(240,95,'2 visits',18)
 +t(150,150,'Visit 1',16)+t(150,190,'1.5% NaOCl',14)+t(150,220,'paste 1–4 wk',14)
 +t(330,150,'Visit 2',16)+t(330,190,'EDTA',14)+P('M330 206 Q320 226 330 236 Q340 226 330 206 Z',CORAL,2)+t(330,270,'cap',14)
 +tag(380,40,'RECIPE',24))

add('S06-045','TA-DA, both 93%: Biodentine full pulpotomy matched RCT at one year in molars with irreversible pulpitis, with less pain and happier patients.',
 'Two molars both labelled 93%: the pulpotomy one smiling with a magic wand and sparkles, the RCT one calm.',
 molar(150,110,1.1,face='happy',pulp=PINK)+molar(340,110,1.1,face='calm')
 +L(80,80,120,40,5)+t(126,38,'✦',22,SUN)+label(150,300,'pulpotomy 93%',14,MINT)+label(340,300,'RCT 93%',14,SKY)+tag(240,40,'TA-DA',26))

add('S06-046','ONE OR TWO visits, same healing: in a meta-analysis single-visit healed about 6% more often, not a significant difference.',
 'A calendar page with one visit and another with two visits sit level on a balance; an approximately-equal sign between them.',
 R(70,110,140,140,WHITE,10)+R(70,110,140,36,CORAL,10)+t(140,210,'1',48)
 +R(270,110,140,140,WHITE,10)+R(270,110,140,36,CORAL,10)+t(340,210,'2',48)+t(240,200,'≈',40)
 +label(240,300,'+~6%, not significant',15,SUN)+tag(240,60,'ONE OR TWO',22,rot=0))

add('S06-047','TWO WAYS up: regeneration and apexification both succeeded over 85%; regeneration grew more root thickness and length.',
 'Two paths up a hill both reach a flag at 85%+; one path passes a root getting thicker and longer.',
 P('M40 320 Q240 60 440 320 Z',MINT)+P('M120 320 Q200 200 240 120','none',4,' stroke-dasharray="10 8"')+P('M360 320 Q280 200 240 120','none',4,' stroke-dasharray="10 8"')
 +L(240,120,240,60,4)+P('M240 60 L280 72 L240 84 Z',CORAL,3)+label(240,40,'>85%',14,SUN)
 +t(110,300,'regen',14)+t(370,300,'apexification',14)+label(100,140,'thicker · longer',13,PINK)+tag(400,60,'TWO WAYS',20))

add('S06-051','LEAF and root: in a 2024 meta-analysis pulpotomy for irreversible pulpitis had 92.9% clinical but 78.5% radiographic success beyond 24 months.',
 'Two leaves on a stem: a big green leaf labelled clinical 93 and a smaller one labelled X-ray 79.',
 L(240,320,240,120,6)+P('M240 160 Q120 100 110 200 Q180 230 240 160 Z',MINT)+P('M240 220 Q330 190 350 250 Q300 280 240 220 Z',SKY)
 +label(140,250,'clinical 92.9%',14,MINT)+label(380,300,'X-ray 78.5%',14,SKY)+tag(380,70,'LEAF',28))

add('S06-052','A GENTLE WAVE, but no control: 97.4% healed or healing at 6 months in a single-arm study; it cannot show superiority.',
 'A gentle ocean wave washes a tooth; a sign beside it reads no control group.',
 P('M40 260 Q120 160 200 240 Q280 320 360 220 Q400 170 440 200 L440 320 L40 320 Z',SKY)+root1(240,60,0.8,WHITE,None)
 +label(380,100,'97.4% at 6 mo',15,MINT)+label(380,150,'no control group',14,PINK)+tag(110,60,'GENTLE WAVE',20))

add('S06-053','DOG fetch race: CBCT lesion shrinkage was 87% with laser activation, 85% PUI, 80% manual agitation, 75% syringe alone.',
 'A dog beside four bars: laser 86.9, PUI 85.4, manual 80.4, syringe 74.5.',
 bars(150,300,[87,85,80,75],['laser','PUI','manual','syringe'],[SUN,MINT,SKY,GREY],h=170,bw=50,gap=24)
 +g(P('M-40 0 Q-40 -30 0 -30 Q40 -30 40 0 L40 20 L-40 20 Z','#d8b48a')+C(46,-24,18,'#d8b48a')+C(52,-28,3,INK,0)+L(-30,20,-30,44,6)+L(30,20,30,44,6)+P('M34 -40 L30 -54 L44 -44 Z','#b98b5c',3),70,220,0.9)
 +tag(90,60,'DOG',28))

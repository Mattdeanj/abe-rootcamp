from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def check(x,y,r=22): return C(x,y,r,MINT,3)+P(f'M{x-11} {y} L{x-3} {y+9} L{x+12} {y-9}','none',5)
def cross(x,y,r=22): return C(x,y,r,PINK,3)+L(x-9,y-9,x+9,y+9,5)+L(x+9,y-9,x-9,y+9,5)
def gear(x,y,r,fill):
    o=''.join(R(x-7,y-r-10,14,20,fill,3,3).replace('<rect','<rect transform="rotate(%d %s %s)"'%(k*45,x,y)) for k in range(8))
    return o+C(x,y,r,fill)+C(x,y,r*0.35,WHITE,3)
def implant(x,y,s=1): return g(P('M-30 0 C-30 -18 30 -18 30 0 L30 30 L-30 30 Z',WHITE)+R(-14,30,28,20,GREY,3,3)+''.join(R(-16,50+k*22,32,14,GREY,4,3) for k in range(4))+P('M-12 138 L12 138 L0 156 Z',GREY,3),x,y,s)
def car(x,y,fill): return g(R(-70,-20,140,40,fill,14)+R(-36,-50,72,34,SKY,8,3)+C(-40,22,14,DARK,3)+C(40,22,14,DARK,3),x,y)
def note(x,y,s,size=14,fill=SUN): return label(x,y,s,size,fill)

add('S09-001','FOUR GEARS of success: initial RCT succeeded about 83% (strict) to 89% (loose); the gears are pre-op lesion, patency, extent of fill and coronal restoration.',
 'Four meshing gears labelled lesion, patency, fill and crown; a badge reads 83 to 89%.',
 gear(130,130,36,SKY)+gear(220,190,36,MINT)+gear(310,130,36,SUN)+gear(390,210,30,PINK)
 +t(130,135,'lesion',11)+t(220,195,'patency',11)+t(310,135,'fill',12)+t(390,215,'crown',11)+note(240,300,'83% strict · 89% loose',15)+tag(100,50,'GEARS',24))

add('S09-002','AGAIN works: retreatment succeeded about 80% (strict) to 86% (loose) on the same criteria.',
 'A tooth inside a circular recycle arrow, labelled 80 to 86%.',
 molar(240,110,1.0)+P('M120 180 A120 120 0 1 1 240 300','none',8).replace(INK,TEAL)+arrow(250,300,230,300,TEAL,8)
 +note(390,300,'80–86%',18)+tag(100,50,'AGAIN',26))

add('S09-003','STAY 95: four-year survival after primary or secondary RCT was about 95%; loss came with pre-op pain, cracks, no contacts on both sides, and no crown.',
 'A tooth standing proud with 95%, next to a list of four risks: pain, crack, no contacts, no crown.',
 molar(130,100,1.3,face='happy')+note(130,310,'~95% at 4 yrs',15,MINT)
 +clipboard(260,80,180,220,4,False)+t(350,114,'pre-op pain',13)+t(350,163,'crack',13)+t(350,212,'no contacts',13)+t(350,261,'no crown',13)+tag(380,40,'STAY',26))

add('S09-004','The CHEVY runs: Toronto initial RCT healed 86%, functional 95%; lower with a lesion, several roots, mid-treatment complications and lateral compaction.',
 'A car carrying a tooth, with gauges 86% healed and 95% functional.',
 car(220,200,CORAL)+root1(220,60,0.55,WHITE,PINK)+note(110,300,'86% healed',15,MINT)+note(330,300,'95% functional',15,SKY)+tag(390,60,'CHEVY',26))

add('S09-005','FIXABLE: Toronto retreatment healed 82%, functional 94%; poorly filled teeth did better because the cause could be fixed.',
 'A car on a lift with a wrench; notes say 82% healed, 94% functional, poor fill does better.',
 car(240,160,SKY)+R(150,190,180,14,GREY,4,3)+L(240,204,240,260,8)+g(R(-50,-8,100,16,GREY,6,3)+C(54,0,16,GREY,3),370,100,1,-30)
 +note(110,300,'82% healed',15,MINT)+note(330,300,'94% functional',15,SKY)+note(130,60,'poor fill: fixable',13,PINK)+tag(380,40,'FIXABLE',22))

add('S09-006','The BARON\'s surgery: apical surgery healed 74%, functional 94%; better over age 45, with a smaller crypt and an inadequate prior root filling.',
 'A man in a top hat and monocle beside badges 74% healed and 94% functional.',
 person(130,110,1.6,DARK,PINK,'smile')+R(104,58,52,40,DARK,4,3)+R(92,94,76,8,DARK,3,3)+C(144,138,9,'none',3)
 +note(340,120,'74% healed',16,MINT)+note(340,170,'94% functional',16,SKY)+note(340,240,'45+ · small crypt',13,SUN)+tag(110,320,'BARON',24,rot=0))

add('S09-007','A RUBY that lasts: about 92% of microsurgery cases healed at 5–7 years, and early healed cases stayed healed.',
 'A red gem labelled 92% on a long ribbon marked 5 to 7 years.',
 P('M240 80 L320 130 L240 260 L160 130 Z',CORAL)+P('M160 130 L320 130 M200 130 L240 80 L280 130 L240 260 L200 130','none',3)
 +R(60,280,360,24,SUN,12,3)+t(240,298,'5–7 years',14)+note(380,100,'~92%',20,MINT)+tag(100,60,'RUBY',28))

add('S09-008','The SETTER points at the scope: microsurgery about 94% vs 59% for traditional root-end surgery (meta-analysis).',
 'Two bars, microsurgery 94% and traditional 59%, with a pointing dog arrow towards the taller bar.',
 bars(200,300,[94,59],['micro','traditional'],[MINT,CORAL],h=180,bw=70,gap=50)
 +g(P('M-40 0 Q-40 -30 0 -30 Q40 -30 40 0 L40 20 L-40 20 Z','#d8b48a')+C(46,-24,18,'#d8b48a')+C(52,-28,3,INK,0)+L(-30,20,-30,44,6)+L(30,20,30,44,6)+L(-40,-10,-70,-30,5),100,240)
 +tag(100,60,'SETTER',24))

add('S09-009','MAG + MTA: magnification and an MTA root-end filling went with better surgical outcomes (meta-analysis).',
 'A magnifying glass and a mint MTA root-end filling, joined by a plus sign, with a check.',
 magnifier(130,150,50)+t(240,170,'+',48)+P('M300 80 L380 80 L370 240 L310 240 Z',WHITE)+R(318,206,44,34,MINT,4,3)+check(400,290,22)+tag(110,300,'MAG + MTA',22,rot=0))

add('S09-010','MEGA SALE count: of 1.46 million root-filled teeth, about 97% were still there at 8 years; most extractions were teeth without crowns.',
 'A big crowd of small teeth with a sale tag 97% at 8 years; the few lost ones have no crowns.',
 ''.join(root1(70+c*38,120+r*60,0.3,WHITE,None) for r in range(3) for c in range(10))
 +P('M330 30 L450 30 L450 90 L330 90 L310 60 Z',SUN)+t(388,68,'97%',20)+note(240,320,'1.46 M teeth · 8 yrs · lost: no crown',13,PINK)+tag(110,50,'MEGA SALE',22))

add('S09-012','A TIE: restored single implants and restored root-filled teeth survived equally.',
 'A tooth and an implant shake hands under a banner reading tie.',
 molar(140,90,1.2,face='happy')+implant(340,80,1.1)+P('M190 200 Q240 180 290 200','none',6)+tag(240,320,'TIE',30,rot=0))

add('S09-013','SMOKE hurts both: implants and endodontic restorations failed at similar rates (about 6%); smoking raised failure for both.',
 'A tooth and an implant side by side, each with 6%, and a cigarette sending smoke over both.',
 molar(130,100,1.0)+implant(320,90,0.9)+note(130,280,'~6%',16)+note(320,280,'~6%',16)
 +R(170,40,120,16,WHITE,3,3)+R(270,40,20,16,CORAL,3,3)+P('M290 36 Q310 20 300 6','none',3).replace(INK,GREY)+tag(240,330,'SMOKE',24,rot=0))

add('S09-014','A TAN that lasts 2 years: about 85% of cracked teeth with pulpitis survived 2 years after RCT; terminal tooth, several cracks and deep pockets lowered it.',
 'A cracked molar wearing sunglasses under a sun; badge 85% at 2 years.',
 C(400,70,30,SUN,3)+molar(220,100,1.4)+crack(214,96,226,200)+R(180,124,36,14,DARK,6,3)+R(224,124,36,14,DARK,6,3)
 +note(220,320,'~85% at 2 yrs',16,MINT)+note(360,250,'terminal · deep pocket',12,PINK)+tag(90,60,'TAN',28))

add('S09-015','1 IN 5: about 21% of cracked teeth with reversible pulpitis needed RCT within 6 months of crowning.',
 'Five crowned cracked teeth; one of them glows red and needs a root canal.',
 ''.join(molar(60+k*90,120,0.6,CORAL if k==4 else WHITE)+P(f'M{30+k*90} 110 Q{60+k*90} 84 {90+k*90} 110 Z',SUN,3) for k in range(5))
 +note(240,280,'~21% within 6 months',16,PINK)+tag(240,50,'1 IN 5',26,rot=0))

add('S09-016','HEAT SCALE of invasive resorption: success 100% for class 1–2, about 78% class 3, about 12.5% class 4 at 3 years.',
 'Bars falling from 100% for classes 1 and 2 to 78% for class 3 and 12.5% for class 4.',
 bars(80,300,[100,100,78,12.5],['class 1','class 2','class 3','class 4'],[MINT,MINT,SUN,CORAL],h=190,bw=56,gap=30)+tag(380,40,'HEAT SCALE',20))

add('S09-017','INTRUSION is worst: pulp necrosis risk climbs with injury severity, from concussion (lowest) to intrusion (highest), and is higher in mature teeth.',
 'A thermometer-like scale from concussion at the bottom to intrusion at the top.',
 R(220,50,40,250,WHITE,20)+R(226,60,28,230,'none',14,0)+P('M226 290 L254 290 L254 70 L226 70 Z',CORAL,3)
 +''.join(t(140,y,lab,13)+L(190,y-4,220,y-4,3) for y,lab in [(290,'concussion'),(230,'subluxation'),(170,'luxation'),(80,'intrusion')])
 +note(370,180,'mature: higher',14,PINK)+tag(380,60,'WORST',24))

add('S09-018','60 MIN DRY: after avulsion, PDL healing depends on dry time and storage; over 60 minutes dry predicts replacement resorption.',
 'A clock at 60 minutes beside a dried-out tooth turning to bone.',
 C(140,170,90,WHITE)+P('M140 170 L140 80 A90 90 0 1 1 139.9 80 Z',PINK,3)+L(140,170,140,100,5)+t(140,300,'> 60 min dry',16)
 +root1(350,80,1.0,'#d6c7a0',None)+''.join(L(330,150+k*30,370,150+k*30,2,GREY) for k in range(4))+note(350,300,'replacement',14,PINK)+tag(380,40,'DRY',26))

add('S09-019','FOUR ways to heal a root fracture: hard tissue, PDL, bone with PDL, or non-healing; depends on root development, displacement and splinting.',
 'A root with a horizontal fracture line and four small labels around it: hard tissue, PDL, bone + PDL, none.',
 root1(240,50,1.4,WHITE,PINK)+L(196,180,284,170,5,CORAL)
 +note(90,110,'hard tissue',13,MINT)+note(90,250,'PDL',13,SKY)+note(390,110,'bone + PDL',13,SUN)+note(390,250,'none',13,PINK)+tag(240,330,'4 HEALS',22,rot=0))

add('S09-020','PACE keeps up: MTA apexification healed in about 94% of immature teeth at 10 years.',
 'A running shoe beside an open-apex tooth with an MTA plug; badge 94% at 10 years.',
 P('M60 260 Q60 200 120 200 L180 230 Q240 240 240 270 L60 270 Z',CORAL)+L(60,270,240,270,6)
 +P('M300 60 L380 60 L394 260 L360 260 L352 230 L328 230 L320 260 L286 260 Z',WHITE)+R(326,212,28,30,MINT,6,3)
 +note(360,310,'94% at 10 yrs',15,SUN)+tag(110,80,'PACE',28))

add('S09-021','HOPELESS root: a vertical root fracture means extraction or root resection.',
 'A root split top to bottom with forceps beside it.',
 root1(200,50,1.5,WHITE,None)+crack(200,40,206,300)+g(L(0,0,40,-160,8)+L(30,0,-10,-160,8)+C(15,-60,8,GREY,3),360,300)+tag(110,60,'HOPELESS',22))

add('S09-022','GILLS need both: good root filling and good coronal restoration each help; both good gives the best periapical health.',
 'A fish with two gills, one labelled root filling and one crown, both checked.',
 P('M70 180 Q200 60 340 180 Q200 300 70 180 Z',SKY)+P('M340 180 L420 120 L420 240 Z',SKY)+C(130,160,8,INK,0)
 +P('M190 140 Q170 180 190 220','none',4)+P('M230 140 Q210 180 230 220','none',4)+note(190,280,'root fill',13,MINT)+note(300,280,'crown',13,MINT)+tag(240,50,'GILLS',26,rot=0))

add('S09-023','A COIN FLIP on the third try: teeth needing a second retreatment succeeded only about 47%.',
 'A coin in the air with heads and tails, labelled 47%.',
 C(240,170,80,SUN)+C(240,170,62,'none',3)+t(240,186,'47%',36)+''.join(L(240+k*20,270,250+k*20,300,3) for k in (-1,0,1))+tag(240,40,'COIN FLIP',24,rot=0))

add('S09-024','The LION survives: root-filled cracked teeth had 84% survival at 5 years; possibly worse with probing over 3 mm and terminal abutments.',
 'A lion-maned molar with 84% at 5 years.',
 ''.join(C(240+70*__import__('math').cos(k*0.52),150+70*__import__('math').sin(k*0.52),26,SUN,3) for k in range(12))+molar(240,100,1.0,face='happy')+crack(232,100,238,170)
 +note(240,300,'84% at 5 yrs',16,MINT)+note(400,300,'probing > 3 mm ↓',12,PINK)+tag(90,50,'LION',26))

add('S09-025','The BRIDGE LAGS: at 6+ years restored root-filled teeth and single implants survived about 97% each, fixed partial dentures about 82%.',
 'Three bars: RCT 97, implant 97, bridge 82.',
 bars(100,300,[97,97,82],['RCT','implant','bridge'],[MINT,SKY,CORAL],h=190,bw=70,gap=30)+tag(390,40,'BRIDGE LAGS',20))

add('S09-026','CLEAN CULTURE pays: teeth with apical periodontitis healed 94% when the canal culture was negative at filling, only 68% when bacteria remained.',
 'Two petri dishes: an empty one over a tall 94% bar and one with bugs over a 68% bar.',
 bars(150,300,[94,68],['culture –','culture +'],[MINT,CORAL],h=150,bw=70,gap=60)
 +f'<ellipse cx="80" cy="120" rx="44" ry="16" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'+t(80,170,'negative',13)
 +f'<ellipse cx="420" cy="120" rx="44" ry="16" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'+bug(410,116,7)+bug(430,120,7)+t(420,170,'positive',13)+tag(240,40,'CLEAN CULTURE',20,rot=0))

add('S09-027','ECR PATROL, 2026: survival 95% at 1 year, about 86% at 5; internal repair and lesions over 180° did worse.',
 'A line falling from 95% at year 1 to 86% at year 5, with a warning on lesions over 180 degrees.',
 L(70,60,70,280,4)+L(70,280,430,280,4)+P('M90 90 L420 150','none',6).replace(INK,TEAL)+C(90,90,8,TEAL,3)+C(420,150,8,TEAL,3)
 +t(110,80,'95%',16)+t(400,130,'86%',16)+t(90,306,'1 yr',13)+t(420,306,'5 yrs',13)+note(250,230,'>180° · internal repair ↓',13,PINK)+tag(360,40,'PATROL',22))

add('S09-028','Stay VITAL: regeneration healed over 81% whatever the pre-operative factor in a 20-study meta-analysis.',
 'An immature tooth with a growing root and a badge over 81%.',
 P('M200 50 L280 50 L292 240 L188 240 Z',WHITE)+P('M222 60 L258 60 L262 230 L218 230 Z',PINK,3)+P('M188 240 Q240 300 292 240','none',3,' stroke-dasharray="8 6"')
 +note(380,150,'>81%',20,MINT)+note(380,210,'any pre-op factor',13,SUN)+tag(100,60,'VITAL',26))

add('S09-029','KEEP IT VITAL: cracked teeth kept vital had 92.8–97.8% tooth survival at 1–6 years and 85.6–90.4% pulp survival at 1–3 years.',
 'A cracked molar with a healthy pink pulp and a heart; two bars for tooth and pulp survival ranges.',
 molar(140,90,1.3,pulp=PINK)+crack(134,90,146,180)+heart(140,60,0.6)
 +note(350,120,'tooth 92.8–97.8%',14,MINT)+note(350,180,'pulp 85.6–90.4%',14,PINK)+tag(350,300,'KEEP VITAL',22,rot=0))

add('S09-030','LONG HAUL: root-filled posterior teeth survived 91% at 4–7 years and 87% at 8–20 years; remaining tooth structure matters.',
 'A long road with two milestones: 91% at 4 to 7 years and 87% at 8 to 20 years.',
 P('M40 300 L200 120 L280 120 L440 300 Z','#c9d1d9')+L(240,130,240,300,4,WHITE,'14 10')
 +sign(120,140,'4–7 y','91%')+sign(370,140,'8–20 y','87%')+tag(240,50,'LONG HAUL',24,rot=0))

add('S09-031','CBCT PIE: after microsurgery, 59.5% complete and 28.4% limited healing on CBCT, a clinical success of 87.8%.',
 'A pie chart: 59.5% complete, 28.4% limited, the rest unhealed.',
 pie(190,190,110,[(0.595,MINT),(0.284,SKY),(0.121,CORAL)])+note(390,140,'complete 59.5%',13,MINT)+note(390,190,'limited 28.4%',13,SKY)+note(390,240,'success 87.8%',13,SUN)+tag(380,50,'CBCT PIE',22))

add('S09-032','A RAMEN bowl at 5 years: complete and partial pulpotomy in molars with symptomatic irreversible pulpitis succeeded 83% overall, no real difference.',
 'A noodle bowl with two chopsticks labelled complete and partial; 83% at 5 years.',
 P('M110 170 L370 170 Q360 300 240 300 Q120 300 110 170 Z',CORAL)+''.join(P(f'M{140+k*40} 170 Q{150+k*40} 140 {160+k*40} 170','none',3) for k in range(6))
 +L(300,40,250,170,6)+L(340,40,270,170,6)+t(120,90,'complete',13)+t(420,90,'partial',13)+note(240,330,'83% at 5 yrs',15,MINT)+tag(100,40,'RAMEN',24))

add('S09-034','TRANSPLANT 97: autotransplanted teeth with incomplete roots survived 97.4% at 1 year, 97.8% at 5 and 96.3% at 10.',
 'Three nearly equal bars for survival at 1, 5 and 10 years.',
 bars(110,300,[97.4,97.8,96.3],['1 yr','5 yrs','10 yrs'],[MINT,MINT,MINT],h=160,bw=70,gap=30)+tag(240,40,'TRANSPLANT',22,rot=0))

add('S09-035','The GAP CLOSES: bioceramic single-cone beat traditional obturation early (88.7 vs 76.4% at 6 months) but by 18 months it was 92.0 vs 90.7%.',
 'Two pairs of bars: at 6 months single-cone is clearly taller; at 18 months the bars are nearly equal.',
 bars(60,300,[88.7,76.4],['cone','trad.'],[SUN,GREY],h=170,bw=56,gap=14)+bars(280,300,[92.0,90.7],['cone','trad.'],[SUN,GREY],h=170,bw=56,gap=14)
 +t(125,345,'6 mo',14)+t(345,345,'18 mo',14)+tag(240,40,'GAP CLOSES',22,rot=0))

add('S09-036','BIO WINS the redo: in single-visit retreatment, 1-year success was 94.7% with a calcium silicate sealer vs 82.9% with AH Plus.',
 'Two bars: calcium silicate sealer 94.7% and epoxy sealer 82.9%.',
 bars(150,300,[94.7,82.9],['CaSi sealer','AH Plus'],[MINT,SKY],h=190,bw=70,gap=60)+tag(100,50,'BIO WINS',22))

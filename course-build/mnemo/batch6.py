from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def bugs(pts,r=9,fill=CORAL): return ''.join(bug(x,y,r,fill) for x,y in pts)

add('S05-002','SUNDAY QUEST: traumatized necrotic teeth with lesions held bacteria, mostly anaerobes; those without lesions were sterile.',
 'A sun shines over two dead front teeth: the one with a lesion is full of bugs, the one without is clean.',
 C(240,70,30,SUN)+''.join(L(240+44*__import__('math').cos(k*0.785),70+44*__import__('math').sin(k*0.785),240+58*__import__('math').cos(k*0.785),70+58*__import__('math').sin(k*0.785),4) for k in range(8))
 +root1(130,110,0.9,WHITE,GREY)+bugs([(130,150),(124,200)],7)+lesion(130,282,16)+root1(350,110,0.9,WHITE,GREY)
 +label(130,330,'lesion: bacteria',13,PINK)+label(350,330,'no lesion: sterile',13,MINT)+tag(400,62,'SUNDAY',22))

add('S05-004','FABRIC shift: over time canal flora moves from facultative to obligate anaerobes, most of all near the apex.',
 'A striped fabric strip changes colour from left to right along a timeline, from facultative to anaerobe bugs.',
 ''.join(R(60+k*60,130,60,100,[SUN,SUN,PINK,CORAL,DARK,DARK][k],0,3) for k in range(6))+arrow(60,260,420,260)
 +t(100,290,'facultative',14)+t(380,290,'anaerobes',14)+t(240,320,'time · deeper toward apex',13)+tag(240,80,'FABRIC',26))

add('S05-005','FIG DOOR: primary infections are mixed and anaerobic; persistent ones after treatment have fewer species, mostly Gram-positive like E. faecalis.',
 'A door with a fig on it: before treatment a crowd of bugs, after treatment one tough purple bug.',
 R(200,80,90,220,'#b98b5c',8)+C(270,200,6,SUN,2)+C(245,130,20,'#6b3f6b',3)
 +bugs([(80,140),(120,130),(100,170),(140,180),(70,200),(120,220),(150,150)],10)+t(110,270,'before: many',14)
 +bug(380,190,20,'#7b5ea7')+t(380,270,'after: few, Gram+',14)+tag(240,62,'FIG DOOR',24))

add('S05-006','BIOFILM CITY inside the root: intraradicular biofilms in most roots with apical periodontitis, extraradicular only about 6%.',
 'A root canal filled with tiny bug buildings like a city; outside the root tip only one small cluster.',
 root1(200,40,1.3,WHITE,None)+''.join(R(188,90+k*30,24,24,[CORAL,SUN,PINK][k%3],3,2) for k in range(6))
 +lesion(200,285,18)+bug(240,300,7)+label(360,140,'inside: most roots',14,MINT)+label(360,290,'outside: ~6%',14,PINK)+tag(100,80,'CITY',26))

add('S05-007','NEAR the cause of persistence: mostly bugs inside the canal; also extraradicular infection, true cysts, foreign bodies and cholesterol crystals.',
 'A root tip lesion ringed by five small icons: bugs in the canal, a star-shaped actinomyces colony, a cyst balloon, a splinter and a crystal.',
 root1(240,40,1.0,WHITE,SKY)+bugs([(240,120),(240,160)],8)+lesion(240,235,24)
 +g(''.join(L(0,0,18*__import__('math').cos(k*1.05),18*__import__('math').sin(k*1.05),4,CORAL) for k in range(6)),110,240)
 +C(370,240,20,SKY,3)+R(100,120,50,10,'#b98b5c',3,3)+P('M370 110 L385 140 L370 170 L355 140 Z',WHITE,3)
 +t(110,280,'outside',13)+t(370,280,'cyst',13)+t(125,108,'foreign',13)+t(370,98,'crystals',13)+tag(240,330,'NEAR 5 CAUSES',20,rot=0))

add('S05-008','EVEN starving, E. faecalis survives: it invades tubules, pumps out protons against high pH and forms biofilms.',
 'A muscular purple bug with a shield labelled pH sits in a dentinal tubule, ignoring an empty plate.',
 R(60,170,360,60,'#fbe9d1',30)+R(70,186,340,28,SKY,14,3)+bug(240,200,26,'#7b5ea7')+P('M262 170 Q300 150 310 190 L290 220 Q270 210 262 170 Z',GREY,3)+t(290,195,'pH',12)
 +f'<ellipse cx="120" cy="290" rx="44" ry="12" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'+t(120,320,'starved: fine',13)
 +tag(240,80,'TOUGH BUG',26))

add('S05-009','GRIEF from the black bugs: black-pigmented anaerobes went with pain, swelling, sinus tracts and foul odour.',
 'Black bugs gather at a swollen, crying tooth with stink lines.',
 molar(300,90,1.0,face='ouch')+bugs([(140,140),(170,170),(130,200),(180,220)],14,DARK)+P('M380 80 Q390 60 380 40 M410 90 Q420 70 410 50','none',3)
 +label(300,320,'pain · swelling · odour',14,PINK)+tag(130,62,'GRIEF',28))

add('S05-010','MIXED BAG abscess: endodontic abscesses are polymicrobial, mostly anaerobes, with variable antibiotic susceptibility.',
 'A drawstring bag spills many different-coloured bugs; a pill with a question mark sits beside it.',
 P('M140 120 Q120 300 240 300 Q360 300 340 120 Z','#d8b48a')+P('M150 120 Q240 100 330 120','none',4)
 +bugs([(200,190),(240,210),(280,180),(220,250),(270,250)],12)+bug(250,160,10,DARK)+bug(210,140,10,SKY)
 +pill(400,200,0.9,CORAL,WHITE,-20)+t(400,150,'?',32,CORAL)+tag(240,62,'MIXED BAG',24))

add('S05-011','0.5 mm REEF: inflammation turned severe and irreversible once bacteria were within about 0.5 mm of the pulp.',
 'A cavity of bugs reaches toward a pulp chamber; a ruler marks the last 0.5 mm.',
 molar(240,60,1.5,pulp=PINK)+P('M200 50 Q240 90 270 60 Z',DARK,3)+bugs([(232,74)],6)+L(268,62,262,96,3,CORAL)
 +label(380,90,'0.5 mm',16,SUN)+arrow(340,90,272,80)+tag(110,80,'REEF',28))

add('S05-012','LOCAL HASSLE: raised pulp pressure stays local; the pulp does not strangle itself.',
 'A pulp chamber with one red, swollen horn and a pressure gauge on it; the rest of the pulp is calm.',
 molar(240,60,1.6,pulp=MINT)+C(214,98,14,CORAL,3)+C(130,120,30,WHITE)+L(130,120,148,104,4,CORAL)+L(158,120,206,100,3)
 +label(380,200,'pressure stays here',14,PINK)+tag(380,62,'LOCAL',26))

add('S05-013','SHUNT: arteriovenous shunts and collateral circulation let the pulp keep pressure rises to the inflamed area.',
 'A road with a detour bypass around a red traffic jam.',
 P('M40 200 L440 200','none',30,' stroke-opacity="0.25"')+P('M120 200 Q240 100 360 200','none',14,' stroke="%s" stroke-opacity="0.8"'%TEAL if False else '')
 +P('M120 200 Q240 100 360 200','none',6)+C(240,200,30,CORAL,3)+t(240,250,'inflamed',14)+t(240,110,'shunt',15)+arrow(320,170,350,195,TEAL)
 +tag(110,80,'SHUNT',28))

add('S05-015','SPROUTS: inflammation makes CGRP and substance P nerve fibres sprout, widening the painful field.',
 'A nerve trunk sprouts many new branches near an inflamed spot, like a plant growing.',
 L(80,300,200,170,6)+''.join(P(f'M200 170 Q{240+k*20} {140-k*18} {300+k*30} {120-k*20}','none',4) for k in range(4))+C(330,180,24,CORAL,3)
 +''.join(C(300+k*30,118-k*20,6,MINT,2) for k in range(4))+label(380,280,'CGRP · SP',15,MINT)+tag(110,80,'SPROUTS',26))

add('S05-016','STASH of cytokines: IL-1 and TNF drive periapical bone loss.',
 'Two bulldozers labelled IL-1 and TNF push away bone at a root tip.',
 root1(240,40,1.0,WHITE,SKY)+C(240,240,40,DARK)+R(40,250,400,60,'#f3e3c3',10)
 +g(R(-40,-20,70,40,SUN,6)+C(-24,26,12,DARK)+C(16,26,12,DARK)+R(30,-14,16,40,GREY,3,3)+t(-5,6,'IL-1',14),130,200)
 +g(R(-30,-20,70,40,SUN,6)+C(-14,26,12,DARK)+C(26,26,12,DARK)+R(-46,-14,16,40,GREY,3,3)+t(5,6,'TNF',14),360,200)+tag(240,330,'STASH',24,rot=0))

add('S05-017','STERN T-cells: lymphocytes dominate periapical lesions, more T than B cells.',
 'A strict T-shaped officer stands taller than a B-shaped one in front of a lesion.',
 C(240,190,90,PINK,3)+R(150,110,90,30,TEAL,6)+R(180,140,30,110,TEAL,6)+P('M280 160 L280 250 L320 250 Q350 250 350 228 Q350 205 320 205 Q345 205 345 183 Q345 160 320 160 Z',SKY)
 +t(240,320,'T > B',22)+tag(380,62,'STERN',26))

add('S05-018','Leave DENTIN: remaining dentin thickness decides pulp survival after cavity prep; under 0.5 mm odontoblast injury rises.',
 'A cavity floor with a thin dentin layer over the pulp; a ruler marks 0.5 mm and odontoblasts look worried.',
 molar(240,60,1.5,pulp=PINK)+P('M190 40 L290 40 L285 80 L195 80 Z',BG,3)+L(195,80,285,80,3,CORAL)+label(380,90,'RDT > 0.5 mm',15,SUN)
 +tag(110,80,'LEAVE IT',24))

add('S05-019','+5.5 °C: a 5.5 degree rise inside the pulp damaged some monkey pulps irreversibly; bigger rises killed more.',
 'A thermometer reading plus 5.5 degrees next to a tooth fanned by flames.',
 R(120,60,40,210,WHITE,20)+R(130,140,20,120,CORAL,8,0)+C(140,280,26,CORAL,3)+t(200,150,'+5.5 °C',22,anchor='start')
 +molar(360,110,0.9,face='ouch')+P('M330 260 Q340 230 350 260 Q360 220 372 260 Q384 236 392 260 Z',SUN,3)+tag(370,62,'HOT',28))

add('S05-020','LOVE crack: bacteria can enter the cracked enamel and dentin of intact traumatized teeth, so a pulp can be infected without caries.',
 'An intact front tooth with a heart-shaped crack; bugs slip in through it.',
 root1(240,60,1.4,WHITE,GREY)+P('M230 90 C210 70 200 100 230 120 C260 100 250 70 230 90 Z','none',4)+L(230,120,240,170,4,CORAL)+bugs([(180,90),(160,120)],8)
 +label(380,250,'no caries',15,MINT)+tag(110,80,'LOVE',28))

add('S05-021','TWO KEYS to resorb a root: loss of the protective precementum or predentin, plus a stimulus such as infection or pressure.',
 'A padlocked root needs two keys: one labelled lost layer, one labelled stimulus.',
 root1(240,60,1.1,WHITE,SKY)+R(200,170,80,60,SUN,8)+P('M215 170 Q215 130 240 130 Q265 130 265 170','none',6)
 +g(C(0,0,14,GREY)+R(12,-4,60,8,GREY,2,3),90,140)+g(C(0,0,14,GREY)+R(12,-4,60,8,GREY,2,3),320,280)
 +label(110,190,'lost layer',14,PINK)+label(400,280,'stimulus',14,PINK)+tag(380,70,'TWO KEYS',24))

add('S05-022','NO DELIVERY: bloodborne bacteria did not settle in unfilled canals in an animal model, doubting anachoresis.',
 'A delivery van of bugs drives along a blood vessel past a tooth with an open canal; a sign reads no delivery.',
 P('M40 280 Q240 250 440 280','none',22,' stroke-opacity="0.5"')+root1(240,50,0.9,WHITE,SKY)
 +R(80,210,90,40,SKY,6)+R(150,220,30,30,SKY,4,3)+C(100,256,10,DARK)+C(160,256,10,DARK)+bug(110,230,7)+bug(135,230,7)
 +nosign(370,150,36)+tag(380,62,'NO DELIVERY',22))

add('S05-023','PRICE too high: the focal infection theory led to mass extractions; later evidence does not support it.',
 'A big price tag hangs on a heap of extracted teeth.',
 ''.join(molar(130+k*55+(k%2)*10,180+(k%2)*20,0.45) for k in range(5))+P('M300 70 L420 70 L440 110 L420 150 L300 150 Z',SUN)+C(316,110,8,WHITE,3)
 +t(370,118,'$$$',22)+label(240,320,'mass extractions: not supported',14,PINK)+tag(130,70,'PRICE',28))

from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))

add('S02-006','READ the mask: ibuprofen hid palpation in 40% and cold and percussion in 25% of vital teeth.',
 'An ibuprofen pill wearing a party mask stands in front of a tooth, hiding a snowflake and a hammer. A tag says READ.',
 molar(330,120,1.05,face='calm')+snow(250,110,18)+g(R(-6,-40,12,44,GREY,4,3)+R(-24,-54,48,20,GREY,6,3),258,250,1,-30)
 +pill(170,200,1.4,CORAL,WHITE,-15,'IBU')
 +P('M120 170 Q150 150 175 168 Q200 150 230 170 Q220 196 195 186 Q175 200 155 186 Q130 196 120 170 Z',INK,3)
 +C(158,176,7,WHITE,0)+C(196,176,7,WHITE,0)
 +tag(130,70,'READ',30)+label(380,322,'masks the tests',16))

add('S02-020','A FOWL with ice: the cold test still bites after acetaminophen with hydrocodone.',
 'A chicken holds an ice cube against a tooth that shouts OUCH, while a capsule with a crossed-out mask stands by.',
 g(C(0,0,40,WHITE)+C(26,-36,22,WHITE)+P('M44 -38 L62 -32 L44 -26 Z',SUN,3)+C(30,-40,4,INK,0)+P('M18 -58 Q22 -72 30 -60 Q34 -74 40 -58','none',3)+P('M-40 -10 Q-70 -30 -58 10 Q-70 30 -36 18',WHITE)+L(-10,38,-14,62)+L(10,38,14,62),110,200)
 +R(150,160,40,40,SKY,8)+snow(170,180,12,WHITE)
 +molar(320,110,1.05,face='ouch')+bubble(410,70,'OUCH!',20)
 +pill(290,290,0.9,SKY,WHITE,0,'APAP')+label(400,300,'no mask',15,MINT)
 +tag(110,70,'FOWL',30)+label(130,325,"Reader's group",15))

add('S07-034','OH, it is in the HEAD: acetaminophen barely touches COX; it works in the brain and cord (AM404 at TRPV1 and CB1).',
 'A head in profile with a capsule glowing inside the brain. Outside, a small COX sign is only lightly crossed.',
 P('M150 300 L150 240 Q110 230 112 190 L96 178 L114 160 Q100 70 200 60 Q300 56 310 150 Q314 220 260 250 L262 300 Z',PINK)
 +P('M150 120 Q160 80 210 80 Q270 82 280 130 Q282 170 240 176 Q200 182 170 168 Q146 156 150 120 Z',WHITE,3)
 +P('M180 110 Q200 100 210 120 M220 100 Q240 110 236 130 M190 140 Q210 130 230 150','none',3)
 +pill(215,132,0.8,SKY,WHITE,-20)+label(215,205,'TRPV1 · CB1',15,MINT)
 +R(350,200,100,56,WHITE,10)+t(400,237,'COX',24)+L(360,210,440,248,4,CORAL)
 +t(400,280,'weak',16,w=600)+tag(370,80,'OH!',30))

add('S07-035','QUACK goes the laughing gas: N2O releases your own opioids, which switch on descending noradrenaline; GABA-A calms.',
 'A laughing duck breathes from a nose hood marked N2O. An arrow runs down its spine to a calm tooth.',
 g(P('M-60 20 Q-70 -40 0 -40 Q40 -40 50 0 Q60 40 0 50 Q-50 50 -60 20 Z',SUN)+C(30,-60,32,SUN)+P('M58 -64 Q92 -60 92 -50 Q90 -40 58 -44 Z',CORAL,3)+C(36,-70,5,INK,0)+P('M20 -80 L30 -76','none',3)+P('M-30 0 Q-10 20 10 0','none',3),160,190)
 +R(210,104,40,26,GREY,8)+L(250,117,290,108,4)+R(270,60,70,48,SKY,10)+t(305,91,'N₂O',20)
 +t(90,90,'HA HA',18,CORAL,rot=-10)
 +arrow(90,255,90,320,TEAL,6)+label(250,295,'own opioids ↓ noradrenaline',14,MINT)
 +molar(410,180,0.7,face='calm')+tag(400,62,'QUACK',26))

add('S07-036','TRONSTAD sits on a THRONE of high pH: hydroxyl ions reach the root surface and the osteoclasts stop.',
 'A root wrapped in blue alkaline glow sits on a throne. A round osteoclast beside it sleeps, zzz. A meter reads pH high.',
 P('M150 300 L150 120 Q150 90 180 90 L180 60 L210 80 L240 50 L270 80 L300 60 L300 90 Q330 90 330 120 L330 300 Z',SUN)
 +C(240,190,70,SKY,3)+root1(240,120,0.75,WHITE,TEAL)
 +g(C(0,0,34,PINK)+P('M-16 -6 Q-10 -2 -4 -6 M4 -6 Q10 -2 16 -6','none',3)+P('M-8 12 Q0 16 8 12','none',3),400,250)
 +t(420,200,'z z z',20,DARK,rot=-12)+R(40,70,90,60,WHITE,10)+t(85,96,'pH',18)+t(85,120,'HIGH',18,TEAL)
 +label(85,300,'OH⁻ ions',16,MINT)+tag(240,335,'THRONE',24,rot=0))

add('S07-027','The CAR has a speed limit: ibuprofen 2400 mg, acetaminophen 4000 mg a day. NSAIDs first; opioids ride in the back only if needed.',
 'A small car between two speed-limit signs: IBU MAX 2400 and APAP MAX 4000. An opioid bottle sits in the back seat.',
 sign(80,60,'IBU MAX','2400')+sign(400,60,'APAP MAX','4000')
 +P('M150 250 L170 200 Q180 186 200 186 L290 186 Q310 186 320 200 L340 250 Z',CORAL)+R(140,240,210,40,CORAL,12)
 +R(190,196,44,38,SKY,6,3)+R(250,196,44,38,SKY,6,3)+R(262,206,18,26,WHITE,4,3)+t(271,226,'Rx',11)
 +C(185,284,20,DARK)+C(305,284,20,DARK)+tag(240,120,'CAR',30))

add('S07-011','The STANLEY CUP of nitrous: block success rose from 28% to 50% in irreversible pulpitis.',
 'A trophy cup holding a nose hood marked N2O, next to two bars at 28 and 50 percent.',
 P('M110 110 H230 Q230 190 170 200 Q110 190 110 110 Z',SUN)+P('M110 125 Q80 125 84 150 Q88 170 116 168 M230 125 Q260 125 256 150 Q252 170 224 168','none',4)
 +R(160,200,20,40,SUN,3)+R(130,240,80,22,SUN,6)+t(170,160,'N₂O',24)
 +bars(300,280,[28,50],['block','+ N₂O'],[GREY,TEAL],h=180)+tag(170,72,'CUP',30))

add('S07-014','MEN HIgh-five: ibuprofen 600 plus acetaminophen 1000 beat ibuprofen alone after treatment.',
 'Two smiling pills high-five: IBU 600 and APAP 1000. Sparks fly from their hands.',
 g(R(-40,-90,80,180,CORAL,40)+t(0,10,'IBU',22)+t(0,36,'600',20)+C(-14,-40,4,INK,0)+C(14,-40,4,INK,0)+P('M-12 -24 Q0 -14 12 -24','none',3),150,200)
 +g(R(-40,-90,80,180,SKY,40)+t(0,10,'APAP',20)+t(0,36,'1000',20)+C(-14,-40,4,INK,0)+C(14,-40,4,INK,0)+P('M-12 -24 Q0 -14 12 -24','none',3),330,200)
 +L(190,170,225,95,6)+L(290,170,255,95,6)+C(225,90,14,WHITE,3)+C(255,90,14,WHITE,3)
 +bolt(240,60,0.8)+tag(240,330,'MEN HI-5',24,rot=0))

add('S05-001','A CAKE for the germ-free rat: no bacteria, no lesion; ordinary rats with exposed pulps got necrosis.',
 'A rat inside a clear bubble eats cake beside a healthy tooth; outside, a tooth covered in bugs has a dark lesion.',
 C(140,190,110,'#e9f6fb',4)+g(P('M-50 20 Q-50 -20 0 -24 Q40 -26 50 0 L70 4 L50 14 Q40 30 0 30 Q-40 30 -50 20 Z',GREY)+C(-30,-26,12,GREY,3)+C(44,2,3,INK,0)+P('M-50 20 Q-80 30 -90 10','none',3),120,240,0.9)
 +R(150,170,50,30,PINK,6)+R(150,160,50,12,WHITE,4,3)+C(175,150,6,CORAL,3)
 +molar(130,110,0.55,face='happy')
 +molar(370,90,0.8,face='sad',pulp=DARK)+C(370,230,22,DARK,3)
 +bug(320,90)+bug(420,110)+bug(345,170,10)+tag(140,50,'CAKE',28))

add('S01-001','BENDER: the lesion hides in spongy bone; the film shows it only once it bends into the cortex.',
 'Two jaw slices. On the left a lesion inside spongy bone and a blank film with a question mark; on the right the lesion touches the cortex and the film shows a dark spot.',
 R(40,90,170,120,'#f3e3c3',20)+R(60,110,130,80,'#f9efd9',14,2)+C(125,150,22,CORAL,3)+film(70,230,110,80)+t(125,284,'?',36,WHITE)
 +R(270,90,170,120,'#f3e3c3',20)+R(290,110,130,80,'#f9efd9',14,2)+P('M330 110 Q356 96 380 110 Q392 140 370 160 Q344 170 330 150 Z',CORAL,3)+film(300,230,110,80)+C(355,270,20,INK,0)+C(355,270,20,'#111',0)
 +arrow(215,150,262,150,INK)+tag(240,58,'BENDER',28))

add('S05-014','BRAIN-STORM in the tubules: cold or heat moves the dentin fluid, which fires the nerve.',
 'A storm cloud drops snow onto a long tube. Arrows show fluid moving inside, and a lightning bolt strikes a nerve at the end.',
 P('M70 110 Q60 70 100 68 Q110 40 150 50 Q180 34 200 62 Q240 60 236 96 Q240 120 210 120 L90 122 Q66 124 70 110 Z',GREY)
 +snow(110,150,12)+snow(170,160,12)+R(60,200,300,50,'#fbe9d1',25)+R(70,212,280,26,SKY,13,3)
 +arrow(120,225,200,225,TEAL,5)+arrow(220,225,300,225,TEAL,5)
 +P('M360 225 Q390 200 400 230 Q410 260 440 240','none',6)+bolt(420,180,1.2)+tag(330,80,'BRAIN-STORM',22))

add('S06-002','ROW the file, balanced: clockwise to engage, counterclockwise with pressure to cut, and the file stays centred.',
 'A file stands in a curved canal like an oar, with a curved arrow each way and a balance scale on top.',
 P('M150 320 Q160 220 220 160 Q260 120 300 110','none',30,' stroke-linecap="round" opacity="0.25"')
 +P('M160 320 Q170 222 226 166 Q262 130 300 118','none',5)
 +L(240,40,240,120,5)+L(170,60,310,60,5)+P('M150 60 L170 60 L180 90 L140 90 Z',SUN,3)+P('M290 60 L310 60 L320 90 L280 90 Z',SUN,3)
 +C(240,40,8,SUN,3)+P('M100 170 Q70 210 100 250','none',5)+arrow(100,250,118,240)+t(70,212,'¼↻',18)
 +P('M380 170 Q410 210 380 250','none',5)+arrow(380,250,362,240)+t(415,212,'↺ +',18)
 +tag(380,320,'ROW',30,rot=3))

add('S07-002','KUTTLER cuts short: the apical constriction sits short of the foramen, and the foramen is off the root tip.',
 'A root tip with a pair of scissors closing at the narrowest point, just short of a side exit.',
 root1(200,40,1.3,WHITE,SKY)+P('M206 266 Q230 270 240 286','none',5)+C(242,290,6,CORAL,3)
 +L(160,250,240,250,3,CORAL,'6 6')
 +g(C(-30,-14,12,WHITE)+C(-30,14,12,WHITE)+L(-18,-8,40,10,6)+L(-18,8,40,-10,6),330,250)
 +label(380,200,'constriction',15,MINT)+label(380,320,'foramen off the tip',14)
 +tag(110,90,'CUT',30))

add('S01-003','GOLD MEN disagree: several examiners read the same film differently.',
 'Three small figures with gold crowns look at one film. Their bubbles say lesion, normal and not sure.',
 film(190,70,100,80)+C(240,120,14,'#111',0)
 +person(110,200,0.9,TEAL,hat='gold')+person(240,210,0.9,CORAL,hat='gold',face='o')+person(370,200,0.9,SKY,hat='gold',face='frown')
 +bubble(95,150,'lesion',14)+bubble(385,150,'normal',14)+bubble(240,320,'not sure',14,w=96)
 +tag(380,62,'GOLD MEN',22))

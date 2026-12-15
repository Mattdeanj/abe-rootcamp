from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))
def timeline(y,marks,col=TEAL,dy=34):
    o=L(50,y,430,y,5)
    for x,lab in marks: o+=C(x,y,10,col,3)+t(x,y+dy,lab,13)
    return o
def check(x,y,r=22): return C(x,y,r,MINT,3)+P(f'M{x-11} {y} L{x-3} {y+9} L{x+12} {y-9}','none',5)

add('S10-001','OAR-STAVE: row on to 4 years. Most lesions show healing by 1 year, but some take up to 4 years to heal completely.',
 'A rowing boat with two oars moves along a timeline from 1 year to 4 years; a lesion shrinks along the way.',
 timeline(250,[(80,'1 yr'),(200,'2'),(320,'3'),(420,'4 yrs')])
 +P('M140 160 L300 160 Q280 200 160 200 Z','#b98b5c')+L(170,150,120,220,5)+L(270,150,320,220,5)
 +''.join(C(80+k*113,318,r,DARK,2) for k,r in enumerate([16,11,7,3]))+tag(240,60,'ROW TO 4',24,rot=0))

add('S10-002','A STRING on the finger: the classic outcome criteria say keep recalling until healing is complete, up to 4 years.',
 'A finger with a string tied in a bow, beside a calendar showing 4 years.',
 R(100,120,60,180,PINK,30)+R(96,180,68,14,CORAL,6,3)+P('M164 186 Q200 160 196 200 Q200 230 164 192 Z',CORAL,3)
 +R(270,110,150,150,WHITE,10)+R(270,110,150,36,CORAL,10)+t(345,215,'4 yrs',30)+t(345,300,'until healed',15)+tag(110,60,'STRING',26))

add('S10-003','NEW WORDS: say healed, healing, disease or functional instead of success or failure.',
 'Four labels, healed, healing, disease and functional, replace the crossed-out words success and failure.',
 t(140,90,'success',22,INK)+L(80,84,200,84,4,CORAL)+t(340,90,'failure',22,INK)+L(290,84,390,84,4,CORAL)
 +label(140,170,'healed',18,MINT)+label(340,170,'healing',18,SKY)+label(140,250,'disease',18,PINK)+label(340,250,'functional',18,SUN)+tag(240,330,'NEW WORDS',24,rot=0))

add('S10-004','1 THEN 4: review clinically and radiographically at 1 year at least, and keep going up to 4 years if healing is incomplete.',
 'A timeline with a big checkpoint at 1 year and a second one at 4 years.',
 timeline(200,[(100,'1 yr'),(400,'4 yrs')],SUN,dy=56)+C(100,200,26,SUN,4)+C(400,200,26,SKY,4)+t(100,140,'review',15)+t(400,140,'if not healed',15)
 +tag(240,70,'1 THEN 4',26,rot=0))

add('S10-005','LOOKS FINE on film, not under the microscope: histology often showed inflammation where the radiograph looked normal.',
 'A clean-looking radiograph next to a microscope view full of red inflammatory cells.',
 film(60,90,150,160)+root1(135,110,0.6,'#9aa5b1',None)+t(135,290,'film: normal',15)
 +C(340,170,80,WHITE)+''.join(C(300+(k%4)*26,140+(k//4)*26,8,CORAL,2) for k in range(12))+t(340,290,'histology: inflamed',15)+tag(240,46,'LOOKS FINE?',24,rot=0))

add('S10-006','GREEN LIGHT: in cadaver teeth, radiographs and histology agreed better than the older study suggested.',
 'A traffic light showing green between a film and a microscope icon, with a handshake line.',
 R(200,60,80,220,DARK,16)+C(240,100,22,GREY,3)+C(240,170,22,GREY,3)+C(240,240,22,'#2fbf71',3)
 +film(60,130,90,90)+t(105,250,'film',14)+magnifier(380,170,34)+t(380,250,'histology',14)+tag(240,320,'GREEN LIGHT',22,rot=0))

add('S10-007','MURPHY\'s slow law: periapical healing often takes more than 1 year, so do not judge too early.',
 'A snail carries a shrinking lesion past the 1-year mark on a timeline.',
 timeline(270,[(100,'0'),(260,'1 yr'),(400,'2 yrs')])
 +P('M290 220 Q290 160 340 160 Q390 160 390 210 Q390 230 360 230 L250 230 Q240 230 250 220 Z',SUN)+C(345,195,26,'none',4)+L(250,220,236,190,4)+C(236,186,5,INK,0)
 +tag(110,80,'SLOW',28))

add('S10-008','The BORDER moves with CBCT: teeth judged healed on periapicals were often non-healed on CBCT (about 88% vs 77%).',
 'Two bars: 88% healed on periapicals and 77% on CBCT.',
 bars(150,300,[88,77],['periapical','CBCT'],[MINT,SKY],h=190,bw=70,gap=60)+tag(380,60,'BORDER',24))

add('S10-010','RUBY FAST: with a microscope and Super-EBA root-end fills about 97% of surgical cases healed within 1 year, most by 7 months.',
 'A red gem beside a timeline: most healed by 7 months, 97% by 1 year.',
 P('M120 70 L180 110 L120 200 L60 110 Z',CORAL)+timeline(270,[(80,'0'),(300,'7 mo'),(420,'1 yr')])+label(300,220,'most',14,SUN)+label(420,180,'~97%',16,MINT)+tag(330,70,'RUBY FAST',22))

add('S10-011','The RECALL TRAIN after trauma: injury-specific checks at about 2 weeks, 4 weeks, 6–8 weeks, 4 months, 6 months, 1 year, then yearly up to 5 years.',
 'A train track with stations labelled 2 wk, 4 wk, 6-8 wk, 4 mo, 6 mo, 1 yr and yearly to 5 yrs.',
 L(30,200,450,200,6)+''.join(L(40+k*30,190,40+k*30,210,3) for k in range(14))
 +''.join(C(x,200,10,SUN,3)+t(x,170 if k%2 else 240,lab,12) for k,(x,lab) in enumerate([(50,'2 wk'),(110,'4 wk'),(170,'6–8 wk'),(230,'4 mo'),(290,'6 mo'),(350,'1 yr'),(430,'→ 5 yrs')]))
 +tag(240,70,'RECALL TRAIN',22,rot=0))

add('S10-012','A METAL RING: replacement resorption is often heard (high percussion tone) before it shows on film; inflammatory resorption shows within weeks to months.',
 'A mirror handle taps a tooth that rings like a bell, with sound lines; a film beside it still looks normal.',
 root1(160,70,1.2,WHITE,PINK)+L(260,60,190,110,6)+R(250,40,40,30,GREY,6,3)
 +''.join(P(f'M{100-k*14} 110 Q{88-k*14} 140 {100-k*14} 170','none',3) for k in range(3))
 +film(320,120,110,120)+root1(375,135,0.5,'#9aa5b1',None)+t(375,270,'film: normal',13)+tag(110,320,'METAL RING',22,rot=0))

add('S10-013','LONGER WATCH, 2026: the newest trauma guidelines expand injury-specific follow-up, building on the 2020 recall schedule.',
 'A pair of binoculars over a longer timeline running from 2020 to now.',
 C(190,140,44,SKY)+C(290,140,44,SKY)+R(225,120,30,30,DARK,6,3)+timeline(270,[(80,'2020'),(420,'now +')],SUN)+tag(240,50,'LONGER WATCH',22,rot=0))

add('S10-014','SCAR or not? After apical surgery, 42% of persisting radiolucencies were scar tissue on histology, yet CBCT called every one non-healed.',
 'A CBCT scanner points at a radiolucency with a question mark; under the microscope it is a stitched scar.',
 cbct(120,170,0.9)+C(300,170,40,DARK,3)+t(300,182,'?',36,WHITE)+P('M360 170 L440 170','none',4)+''.join(L(370+k*16,160,370+k*16,180,3) for k in range(5))
 +label(300,280,'42% scar',18,SUN)+label(120,280,'CBCT: non-healed',14,PINK)+tag(380,70,'SCAR?',24))

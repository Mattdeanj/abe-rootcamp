from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))

add('S01-019','PATEL\'s PAIR: before treatment periapicals showed lesions in about 20% of roots, CBCT in about 48%.',
 'A flat film and a CBCT scanner side by side over two bars: 20% for the film and 48% for CBCT.',
 film(70,60,110,80)+C(125,100,10,'#6b7b8c',0)+cbct(370,120,0.7)
 +bars(150,300,[20,48],['periapical','CBCT'],[GREY,SKY],h=170,bw=70,gap=40)+tag(240,46,'20 vs 48',24,rot=0))

add('S01-020','ED in the LAND of real patients: in 32 root-filled teeth CBCT found vertical root fractures with 88% sensitivity and 75% specificity.',
 'A patient in a CBCT scanner beside a split root; badges 88% sensitivity and 75% specificity.',
 cbct(140,150,1.0)+person(140,130,0.7,TEAL,PINK,'o')
 +root1(330,60,1.1,WHITE,None)+crack(328,60,334,250)
 +label(140,300,'sens 88%',16,MINT)+label(330,300,'spec 75%',16,PINK)+tag(400,46,'REAL',24))

add('S01-021','CBCT GOGGLES change the view: with CBCT added the pulpal diagnosis changed in 19%, apical in 30%, etiology in 55% and the treatment plan in 49%.',
 'A pair of goggles above four bars: pulp 19, apical 30, cause 55, plan 49.',
 R(150,40,80,50,SKY,20)+R(250,40,80,50,SKY,20)+L(230,64,250,64,6)+L(150,64,120,56,6)+L(330,64,360,56,6)
 +bars(80,310,[19,30,55,49],['pulp','apical','cause','plan'],[PINK,SUN,CORAL,MINT],h=170,bw=56,gap=34)+tag(410,90,'GOGGLES',20))

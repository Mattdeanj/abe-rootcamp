from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))

add('S02-021','Keep up with the JONESES: go big. Refrigerant on a large #2 cotton pellet cooled the tooth more than a small pellet, a swab or a cotton roll.',
 'A big fluffy cotton pellet frosted with snowflakes sits on a tooth next to a deep-blue thermometer; a small swab beside a second tooth barely cools its thermometer.',
 molar(130,150,0.9)+C(130,128,40,WHITE,4)+P('M100 120 Q112 100 130 110 Q146 96 160 116','none',3)+snow(110,90,12)+snow(160,82,12)
 +R(200,100,24,150,WHITE,12)+R(206,150,12,94,TEAL,6,0)+C(212,256,16,TEAL,3)+label(130,320,'#2 pellet',15,MINT)
 +molar(350,170,0.7)+L(320,120,350,160,5)+C(350,162,8,WHITE,3)+snow(330,110,8)
 +R(410,150,22,120,WHITE,11)+R(415,236,12,30,CORAL,6,0)+C(421,276,14,CORAL,3)+label(360,320,'small swab',15,PINK)
 +tag(250,58,'KEEP UP: GO BIG',24))

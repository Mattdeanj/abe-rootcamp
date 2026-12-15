from parts import *
M={}
def add(i,hook,alt,body): M[i]=dict(hook=hook,alt=alt,svg=svg(body,alt))

add('S09-037','A WIDE DOOR keeps the pulp alive: after intrusion, a foramen of 1.2 mm or more kept the pulp far more often than 0.7 mm or less; after extrusion, over about 1.5 mm helps; the narrower the foramen, the worse.',
 'Two roots: one with a wide-open apex like a big doorway and a smiling pink pulp, one with a narrow apex and a grey dead pulp.',
 P('M90 50 L190 50 L210 260 L170 260 L160 230 L120 230 L110 260 L70 260 Z',WHITE)+P('M112 60 L168 60 L176 228 L104 228 Z',PINK,3)+C(130,110,4,INK,0)+C(150,110,4,INK,0)+P('M128 124 Q140 134 152 124','none',3)
 +P('M300 50 L380 50 L366 250 Q340 270 314 250 Z',WHITE)+P('M332 60 L348 60 L342 250 L338 250 Z',GREY,3)
 +label(140,300,'intrusion ≥ 1.2 mm',14,MINT)+label(140,330,'extrusion > 1.5 mm',14,MINT)+label(340,300,'≤ 0.7 mm: dies',14,PINK)+tag(240,30,'WIDE DOOR',24,rot=0))

add('S05-026','It GOES DEEP: after replantation, surface resorption that exposes dentinal tubules lets bacteria from a necrotic, infected pulp reach the PDL, and the resorption turns inflammatory.',
 'A root in cross-section: the cementum has a small bite; tubules run from the infected pulp with bugs to the bite, which grows into a large inflamed crater.',
 R(60,80,360,200,'#fbe9d1',20)+R(60,80,360,26,SUN,0,3)+t(240,99,'cementum',13)
 +R(170,214,140,66,DARK,10,3)+t(240,270,'necrotic pulp',14,WHITE)
 +''.join(L(210+k*20,220,210+k*20,110,3,GREY) for k in range(4))
 +P('M180 80 Q240 150 300 80 Z',CORAL)+bug(222,236,7)+bug(258,236,7)+arrow(130,200,200,120,CORAL,5)
 +label(110,320,'surface',14,SKY)+arrow(170,320,280,320)+label(370,320,'inflammatory',14,PINK)+tag(380,46,'GOES DEEP',20))

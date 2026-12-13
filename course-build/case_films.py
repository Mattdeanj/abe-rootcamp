# Builds citation-trainer/case_films.json: one schematic periapical film for each mock case whose
# Images text describes a clear periapical picture (job 75). Each drawing follows that case's Images text in
# mock-exam/cases.json; change both together. Scale is roughly 12 px per mm (root about 24 mm).
import json, os
from xray_parts import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WHITE='#fff'
def cone(x1,y1,x2,y2):  # gutta-percha cone traced through a sinus tract
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{GPC}" stroke-width="4" stroke-linecap="round"/>'
def voids(xs,ys): return ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{CAN}"/>' for x,y in zip(xs,ys))
def jlesion(d): return (f'<path d="{d}" stroke="{DARK}" stroke-width="20" fill="none" opacity=".45" stroke-linecap="round"/>'
                        f'<path d="{d}" stroke="{DARK}" stroke-width="10" fill="none" opacity=".9" stroke-linecap="round"/>')
MES_GP='M110 150 Q96 240 104 322'; DIS_GP='M190 150 Q204 240 196 322'
F={}
def add(cid,body,label): F[cid]=dict(svg=film(body,label),label=label)

add('m02',incisor(fill=False,extra=f'<path d="M144 190 L156 190 L154 282 L146 282 Z" fill="{GPC}"/>'+voids([150,149,151],[214,240,262])
    +f'<rect x="142" y="66" width="16" height="126" rx="5" fill="{WHITE}"/>')+blob(150,338,46,34)+cone(272,250,186,322),
    'Upper incisor with a cast post in the coronal half, a root filling with voids ending about 3 mm short, an 8 mm periapical radiolucency, and a gutta-percha cone pointing to the apex')
add('m04',molar(fill=True)+jlesion('M78 186 Q66 282 104 344'),
    'Root-filled lower molar with a J-shaped radiolucency running along the outer surface of the mesial root from the apex toward the crest')
add('m07',molar(fill=False)+blob(150,214,26,26)+f'<path d="M126 220 Q110 280 104 334 M174 220 Q190 280 196 334" stroke="{DARK}" stroke-width="16" fill="none" opacity=".8" filter="url(#xrles)"/>'
    +blob(104,338,20,16)+blob(196,338,20,16)+cone(272,300,168,224),
    'Lower molar with a furcation radiolucency joined to radiolucencies at both apices, a gutta-percha cone pointing up into the furcation, and normal crestal bone')
add('m08',incisor(cx=88)+openapex(cx=212,root_end=318)+blob(212,334,32,22),
    'Two upper central incisors: the left one with a long root, thick walls and a narrowing apex; the right one with a slightly shorter root, thin walls, a wide-open apex and a periapical radiolucency')
add('m10',molar(fill=False)+f'<path d="M102 284 Q101 300 103 318" stroke="{WHITE}" stroke-width="5" fill="none"/>',
    'Lower molar with canals prepared to length and a short bright file fragment in the apical third of the mesial canal; no periapical radiolucency')
add('m16',molar(fill=False)+f'<path d="M110 150 Q98 220 100 288" stroke="{GPC}" stroke-width="6" fill="none"/><path d="{DIS_GP}" stroke="{GPC}" stroke-width="6" fill="none"/>'
    +voids([102,100],[214,256])+blob(102,340,26,20),
    'Root-filled lower molar: the distal canal is filled to length, the mesial filling ends about 3 mm short with voids, and there is a 4 mm radiolucency at the mesial apex')
add('m19',incisor()+f'<path d="M116 214 L184 232" stroke="{DARK}" stroke-width="7"/><path d="M118 220 L118 226" stroke="{DARK}" stroke-width="3"/>',
    'Upper incisor with a horizontal fracture line crossing the middle third of the root; no periapical lesion')
add('m20',incisor(canal_w=9,extra=f'<path d="M137 56 Q150 44 163 56 L159 196 Q150 210 141 196 Z" fill="{ENAM}" stroke="{DARK}" stroke-width="3"/>')+blob(150,338,36,26),
    'Upper lateral incisor with an enamel-lined invagination running from the crown past the cementoenamel junction and ending blindly, a wide main canal, a closed apex and a 6 mm periapical radiolucency')
add('m25',incisor()+f'<circle cx="150" cy="212" r="18" fill="{CAN}"/>',
    'Upper incisor with a round, smooth-walled radiolucency centred on the canal in the middle third of the root; no periapical radiolucency')
add('m29',incisor(cx=92,root_end=290)+incisor(cx=208,root_end=292)+blob(150,304,112,50,DARK,.92)
    +f'<ellipse cx="150" cy="304" rx="116" ry="54" fill="none" stroke="{LD}" stroke-width="3" opacity=".55"/>',
    'Two lower incisors with one large, well-defined radiolucency about 15 mm across around both apices, with a thin radiopaque border')
add('m36',openapex(cx=150,root_end=300)+blob(150,318,40,26)+cone(262,236,186,306),
    'Lower premolar with a short root, thin walls, a wide-open apex, a periapical radiolucency, and a gutta-percha cone pointing to the apex')
add('m41',molar(fill=False,extra=f'<path d="M150 74 Q186 64 222 78 L220 112 L176 112 Z" fill="{WHITE}"/><path d="M170 108 Q182 124 196 112 L204 136 Q186 150 170 130 Z" fill="{DARK}" opacity=".85"/>')
    +blob(102,346,36,26,'#e3e8e9',.7),
    'Lower molar with deep caries under a restoration close to the pulp and a diffuse radiopacity around the mesial root apex, with the PDL space still visible')
add('m44',molar(fill=False)+jlesion('M222 186 Q234 282 196 344'),
    'Lower molar with a J-shaped radiolucency along the outer surface of the distal root to its apex; the mesial root, its periapex and the furcation look normal')
add('m48',incisor(fill=True,root_end=296)+f'<rect x="139" y="274" width="22" height="12" fill="{WHITE}"/>'
    +f'<path d="M158 312 q24 2 26 16 q-4 12 -18 9 q-10 9 -18 0 q-8 -11 10 -25 z" fill="{DARK}" opacity=".7"/>'
    +''.join(f'<path d="M{158+i*6} {316+(i%2)*4} q3 8 -2 14" stroke="{BONE}" stroke-width="2" fill="none"/>' for i in range(4)),
    'Upper incisor with a resected root, a bright root-end filling and a small, irregular radiolucency near but not touching the root end, with bone trabeculae growing into it')

# ---- round 2 (job 78) ----
def wpdl(x,y): return f'<path d="M{x-15} {y-26} Q{x-17} {y+13} {x} {y+13} Q{x+17} {y+13} {x+15} {y-26}" stroke="{DARK}" stroke-width="5" fill="none" opacity=".9"/>'
def caries(d,op=.92): return f'<path d="{d}" fill="{DARK}" opacity="{op}"/>'
def resto(d): return f'<path d="{d}" fill="{WHITE}"/>'
def upper(body): return f'<g transform="translate(30,385) scale(.8,-.8)">{body}</g>'  # crown down, apices at y about 121
SINUS=f'<path d="M10 10 L290 10 L290 100 Q150 56 10 100 Z" fill="{DARK}" opacity=".85"/><path d="M10 100 Q150 56 290 100" stroke="#e3e8e9" stroke-width="3" fill="none"/>'
PAL=f'<path d="M136 200 Q142 290 150 330 Q158 290 164 200" fill="{DENT}" stroke="{PDL}" stroke-width="3" opacity=".75"/>'

add('m01',molar(fill=False,extra=resto('M160 66 Q196 56 224 76 L222 100 L164 100 Z')+caries('M170 100 Q192 104 208 98 Q206 116 192 120 Q176 116 170 100 Z'))+wpdl(104,318),
    'Lower molar with a restoration and deep caries beneath it on the distal, close to the distal pulp horn, and a widened PDL space at the mesial apex; no clear periapical radiolucency')
add('m06',SINUS+upper(molar(fill=False,extra=PAL+resto('M76 72 Q108 52 140 56 L138 100 L80 100 Z')))+blob(113,120,22,18),
    'Upper molar below the sinus floor, with a deep mesial restoration near the pulp and a radiolucency at the mesiobuccal root apex')
add('m09',incisor(canal=False)+blob(150,338,26,20),
    'Upper incisor with no visible pulp chamber or canal and a 4 mm periapical radiolucency')
add('m17',molar(fill=False,extra=caries('M176 76 Q206 70 218 92 Q206 116 186 124 L178 112 Q170 96 176 76 Z'))+blob(196,336,18,14),
    'Lower molar with deep distal caries reaching the pulp and a small radiolucency at the distal root apex; the surrounding bone looks normal')
add('m18',molar(fill=False)+f'<path d="M102 286 Q101 302 103 318" stroke="{WHITE}" stroke-width="5" fill="none"/>',
    'Lower molar with the canals shaped and a short bright file fragment in the apical third of the mesial canal; no periapical radiolucency')
add('m26',molar(fill=False).replace(f'<rect x="110" y="110" width="80" height="50" rx="10" fill="{CAN}"/>',f'<rect x="110" y="110" width="80" height="50" rx="10" fill="{DENT}"/>')
    +f'<path d="M128 70 L172 70 L164 176 L150 196 L136 176 Z" fill="{DARK}" opacity=".85"/><circle cx="150" cy="206" r="5" fill="{WHITE}"/>'+blob(104,336,18,14),
    'Lower molar with a calcified pulp chamber, an access cavity that runs down into the furcation with a small radiopaque speck just below the pulp floor, and a small radiolucency at the mesial apex')
add('m30',molar(fill=False,extra=caries('M150 60 Q196 54 214 84 Q206 118 176 120 Q156 104 150 60 Z'))+blob(104,336,18,14)+blob(196,336,18,14),
    'Lower molar with caries reaching the pulp and small radiolucencies at both root apices; crestal bone normal and roots of average length')
add('m33',SINUS+upper(molar(fill=False,extra=PAL))+blob(150,118,22,16)+f'<path d="M150 366 L150 96" stroke="{WHITE}" stroke-width="3"/><rect x="141" y="358" width="18" height="9" fill="#e4572e"/>',
    'Upper molar with the palatal root apex close to the sinus floor and a radiolucency around it, and a file in the palatal canal running about 2 mm past the root end')
add('m35',molar(fill=False,extra=caries('M174 64 Q204 62 218 84 Q212 106 194 112 Q178 100 174 64 Z'))+wpdl(104,318)+wpdl(196,318),
    'Lower molar with deep caries close to the pulp and widened PDL spaces at the apices; no clear periapical radiolucency')
add('m39',incisor(cx=150)+blob(150,338,28,22)+cone(262,250,184,322),
    'Upper premolar with a periapical radiolucency and a gutta-percha cone pointing to its apex; crestal bone normal')
add('m40',incisor(cx=150,extra=caries('M150 44 Q176 40 186 64 Q180 92 160 96 Q150 70 150 44 Z'))+blob(150,338,26,20),
    'Upper premolar with deep caries reaching the pulp and a periapical radiolucency')
add('m45',openapex(cx=150,root_end=300)+f'<rect x="136" y="150" width="28" height="30" rx="3" fill="{WHITE}"/>'+blob(150,320,44,28),
    'Upper incisor with a short root, thin walls and an open apex, a bright MTA barrier in the cervical third of the canal, and a periapical radiolucency')
add('m46',incisor(cx=150)+blob(150,338,42,30),
    'Upper premolar with one straight canal and a 7 mm periapical radiolucency')
add('m47',incisor(cx=150,extra=resto('M116 52 Q150 34 184 52 L180 80 L120 80 Z')+caries('M146 78 Q166 80 170 92 Q162 108 152 112 Q140 98 146 78 Z'))+wpdl(150,318)+blob(150,336,18,12,DARK,.8),
    'Lower premolar with recurrent caries under a restoration reaching the pulp, a widened apical PDL space and a small periapical radiolucency')

# ---- round 3 (job 103) ----
def nopdl(t): return t.replace(f'stroke="{PDL}" stroke-width="4"',f'stroke="{DENT}" stroke-width="4"').replace('class="ld"','class="ld" visibility="hidden"')
add('m05',incisor()+f'<path d="M122 150 q14 -12 32 -2 q14 16 -2 30 q-18 10 -30 -6 z" fill="{DARK}" opacity=".7" filter="url(#xrles)"/>'
    +''.join(f'<circle cx="{128+i*6}" cy="{158+(i%3)*7}" r="2.5" fill="{DENT}" opacity=".7"/>' for i in range(5))
    +f'<path d="M145 140 L147 196 M155 140 L153 196" stroke="{DENT}" stroke-width="1.8" fill="none" opacity=".9"/>',
    'Upper incisor with an irregular, mottled radiolucency at the cervical third of the root; the canal outline runs intact through it')
add('m23',incisor(fill=True,extra=f'<rect x="141" y="66" width="18" height="170" rx="6" fill="{WHITE}"/>')+jlesion('M118 176 Q106 270 140 340')+cone(272,214,182,236),
    'Upper premolar with a long, wide post and a root filling, a J-shaped radiolucency running down the mesial root surface to the apex, and a gutta-percha cone pointing to mid-root')
add('m24',openapex(cx=88,root_end=300)+openapex(cx=212,root_end=300),
    'Two upper central incisors with short roots, thin root walls and wide-open apices; no fracture line and no displacement')
add('m28',incisor(canal=False,extra=f'<path d="M138 80 Q150 66 162 80 L157 188 L143 188 Z" fill="{CAN}"/>'
    f'<path d="M147 186 Q140 250 142 316" stroke="{CAN}" stroke-width="5" fill="none"/><path d="M147 186 Q140 250 142 314" stroke="{WHITE}" stroke-width="1.6" fill="none"/>'
    f'<path d="M153 188 Q166 250 157 316" stroke="{CAN}" stroke-width="2.4" fill="none"/>')+blob(150,338,28,20),
    'Lower premolar whose canal narrows abruptly in the middle third and divides into two; a file sits in the buccal canal only, and there is a periapical radiolucency')
add('m32',fused()+f'<path d="M108 280 Q116 318 131 337 Q150 350 169 337 Q184 318 192 280" stroke="{DARK}" stroke-width="7" fill="none" opacity=".9"/>',
    'Lower second molar with fused, conical roots, a single wide canal shadow and a widened PDL space at the apex')
add('m42',nopdl(incisor(cx=92,top=70,root_end=340))+incisor(cx=208,top=30,root_end=300),
    'Two upper central incisors: the left one sits higher in the bone than its neighbour, with no PDL space or lamina dura around its root; closed apex, no fracture')

json.dump(F,open(os.path.join(ROOT,'citation-trainer','case_films.json'),'w'),ensure_ascii=False)
if os.environ.get('XRAY_PREVIEW'):
    open(os.environ['XRAY_PREVIEW'],'w').write('<!DOCTYPE html><html><body style="margin:0;display:flex;flex-wrap:wrap;gap:6px;background:#fff">'+''.join('<div style="width:230px">'+v['svg']+'<div style="font:12px sans-serif">'+k+'</div></div>' for k,v in F.items())+'</body></html>')
print(len(F))

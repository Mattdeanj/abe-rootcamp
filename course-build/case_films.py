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
    +f'<path d="M150 298 q24 2 26 16 q-4 12 -18 9 q-10 9 -18 0 q-8 -11 10 -25 z" fill="{DARK}" opacity=".7"/>'
    +''.join(f'<path d="M{150+i*6} {302+(i%2)*4} q3 8 -2 14" stroke="{BONE}" stroke-width="2" fill="none"/>' for i in range(4)),
    'Upper incisor with a resected root, a bright root-end filling and a small, irregular radiolucency beside the apex with bone trabeculae growing into it')

json.dump(F,open(os.path.join(ROOT,'citation-trainer','case_films.json'),'w'),ensure_ascii=False)
if os.environ.get('XRAY_PREVIEW'):
    open(os.environ['XRAY_PREVIEW'],'w').write('<!DOCTYPE html><html><body style="margin:0;display:flex;flex-wrap:wrap;gap:6px;background:#fff">'+''.join('<div style="width:230px">'+v['svg']+'<div style="font:12px sans-serif">'+k+'</div></div>' for k,v in F.items())+'</body></html>')
print(len(F))

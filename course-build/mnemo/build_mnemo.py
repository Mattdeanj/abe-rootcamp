#!/usr/bin/env python3
"""Build citation memory pictures: writes citation-trainer/img/mn/<id>.svg and the mnemo entries in pics.json.
Each batch file defines M = {id: {hook, alt, svg}}. pics.json values: {"t": hook, "alt": alt, "f": "mn"} for these;
older string values (webp pictures) stay until replaced."""
import os, sys, json, glob, importlib, xml.dom.minidom
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ROOT=os.path.dirname(os.path.dirname(HERE)); A=os.path.join(ROOT,'citation-trainer')
os.makedirs(os.path.join(A,'img','mn'),exist_ok=True)
P=os.path.join(A,'pics.json'); pics=json.load(open(P))
import re, unicodedata
from parts import tag as mktag
from name_links import LINKS, BRIDGE, AT
FAB=os.path.join(HERE,'fable')  # Matt, Dec 21: every picture redrawn as a richer scene (same tag, same hook)
FALT=json.load(open(os.path.join(FAB,'alt.json'))) if os.path.exists(os.path.join(FAB,'alt.json')) else {}
CIT={c['id']:c for c in json.load(open(os.path.join(A,'citations.json')))}
BODY={'American Association of Endodontists':'AAE','European Society of Endodontology':'ESE'}
NAME={'S06-006':'Patiño','S07-006':'Fan','S05-008':'Evans'}
fold=lambda s:unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
def lead(i):
    """the name a hook starts with: first author (or guideline body) as the course cites it"""
    if i in NAME: return NAME[i]
    a=CIT[i]['authors']
    for k,v in BODY.items():
        if a.startswith(k): return v
    if a.startswith('AAE'): return 'AAE'
    return re.split(r' et al|,|;| &| \(',a)[0].strip()
def retag(svg,old,new,at=None):
    """swap the yellow pun tag's words, shrinking the type and keeping the tag on the card"""
    rx=re.compile(r'<g transform="rotate\(([-\d.]+) ([\d.]+) ([\d.]+)\)"><rect [^>]*fill="#f4c95d"[^>]*/><text [^>]*font-size="([\d.]+)"[^>]*>'+re.escape(old)+r'</text></g>')
    m=rx.search(svg); assert m, (old, 'tag not found')
    rot,x,y,size=float(m[1]),float(m[2]),float(m[3]),float(m[4])
    size=min(size,440/(len(new)*0.66+28/size)) if len(new)*size*0.66+28>440 else size
    if at: x,y,size=at; rot=-3
    w=len(new)*size*0.66+28; x=min(max(x,w/2+12),468-w/2)
    g=lambda v:int(v) if float(v).is_integer() else round(v,1)
    return svg[:m.start()]+mktag(g(x),g(y),new,g(size),rot=g(rot))+svg[m.end():]
def link(i,v):
    """Matt, Dec 21: name -> sound-alike -> key concept, in every hook"""
    h=v['hook']
    if i in LINKS:
        L=LINKS[i]; name=L[3] if len(L)>3 else lead(i)
        v['svg']=retag(v['svg'],L[0],L[1],AT.get(i))
        k=h.find(': '); rest=h[k+2:] if 0<k<80 else h
        v['hook']=name+' → '+L[2]+': '+rest
    elif i in BRIDGE: v['hook']=lead(i)+' ('+BRIDGE[i]+') → '+h
    else:
        name=lead(i)
        if not fold(h).startswith(fold(name.split()[0])): v['hook']=name+' → '+h
    return v
n=0
for f in sorted(glob.glob(os.path.join(HERE,'batch*.py'))):
    m=importlib.import_module(os.path.basename(f)[:-3])
    for i,v in m.M.items():
        v=link(i,dict(v))
        fp=os.path.join(FAB,i+'.svg')
        if os.path.exists(fp) and i in FALT: v['svg']=open(fp).read(); v['alt']=FALT[i]
        xml.dom.minidom.parseString(v['svg'])  # a broken SVG shows as a broken image in the app
        open(os.path.join(A,'img','mn',i+'.svg'),'w').write(v['svg'])
        pics[i]={'t':v['hook'],'alt':v['alt'],'f':'mn'}; n+=1
json.dump(dict(sorted(pics.items())),open(P,'w'),ensure_ascii=False,indent=1)
print(n,'memory pictures;',sum(1 for v in pics.values() if isinstance(v,str)),'old pictures left')

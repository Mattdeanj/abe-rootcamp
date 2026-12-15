#!/usr/bin/env python3
"""Build citation memory pictures: writes citation-trainer/img/mn/<id>.svg and the mnemo entries in pics.json.
Each batch file defines M = {id: {hook, alt, svg}}. pics.json values: {"t": hook, "alt": alt, "f": "mn"} for these;
older string values (webp pictures) stay until replaced."""
import os, sys, json, glob, importlib, xml.dom.minidom
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ROOT=os.path.dirname(os.path.dirname(HERE)); A=os.path.join(ROOT,'citation-trainer')
os.makedirs(os.path.join(A,'img','mn'),exist_ok=True)
P=os.path.join(A,'pics.json'); pics=json.load(open(P))
n=0
for f in sorted(glob.glob(os.path.join(HERE,'batch*.py'))):
    m=importlib.import_module(os.path.basename(f)[:-3])
    for i,v in m.M.items():
        xml.dom.minidom.parseString(v['svg'])  # a broken SVG shows as a broken image in the app
        open(os.path.join(A,'img','mn',i+'.svg'),'w').write(v['svg'])
        pics[i]={'t':v['hook'],'alt':v['alt'],'f':'mn'}; n+=1
json.dump(dict(sorted(pics.items())),open(P,'w'),ensure_ascii=False,indent=1)
print(n,'memory pictures;',sum(1 for v in pics.values() if isinstance(v,str)),'old pictures left')

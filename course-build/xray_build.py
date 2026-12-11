# Builds citation-trainer/xray.json: schematic periapical "films" for the radiograph drill (job 25)
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W,H=300,380
BG='#20292d'; BONE='#5d6a6e'; DENT='#c9d1d3'; ENAM='#eef2f3'; CAN='#6e7a7e'; GPC='#f7f7f2'; DARK='#2b3539'; PDL='#3c474b'
LD='#dfe5e6'  # lamina dura: thin radiopaque line of socket bone around each root
def film(body,label):
    # periapical look: dark film base, mottled trabecular bone (turbulence), slight blur, darker edges
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            '<defs><filter id="xrtex" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.11 0.16" numOctaves="3" seed="7"/>'
            '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.25 -0.45"/></filter>'
            '<filter id="xrsoft"><feGaussianBlur stdDeviation="0.8"/></filter><filter id="xrles" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.2"/></filter>'
            '<radialGradient id="xrvig" cx="50%" cy="48%" r="70%"><stop offset="55%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity=".55"/></radialGradient>'
            '<linearGradient id="xrbone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f5c60"/><stop offset=".5" stop-color="#66747a"/><stop offset="1" stop-color="#55636a"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>'
            f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="10" fill="url(#xrbone)"/>'
            f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="10" filter="url(#xrtex)" opacity=".32"/>'
            f'<g filter="url(#xrsoft)">{body}</g>'
            f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="10" fill="url(#xrvig)"/></svg>')
def ld(d): return f'<path class="ld" d="{d}" fill="none" stroke="{LD}" stroke-width="11" opacity=".5"/>'
def incisor(cx=150,top=40,root_end=330,canal=True,fill=False,canal_w=5,extra=''):
    # crown + root outline (single root)
    crown=f'<path d="M{cx-36} {top+20} Q{cx} {top-14} {cx+36} {top+20} L{cx+30} {top+110} L{cx-30} {top+110} Z" fill="{ENAM}"/>'
    rd=f'M{cx-30} {top+105} L{cx-17} {root_end-12} Q{cx} {root_end+6} {cx+17} {root_end-12} L{cx+30} {top+105} Z'
    root=ld(rd)+f'<path d="{rd}" fill="{DENT}" stroke="{PDL}" stroke-width="4"/>'
    pulp=f'<path d="M{cx-12} {top+40} Q{cx} {top+28} {cx+12} {top+40} L{cx+canal_w/2} {root_end-14} L{cx-canal_w/2} {root_end-14} Z" fill="{GPC if fill else CAN}"/>' if canal else ''
    return root+crown+pulp+extra
def blob(cx,cy,rx,ry,col=DARK,op=1):
    # radiolucencies have soft, diffuse edges on a real film; canal-coloured shapes (resorption) stay sharper
    f=' filter="url(#xrles)"' if col==DARK else ''
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}"{f}/>'
def molar(fill=True,extra=''):
    t=f'<path d="M70 70 Q150 30 230 70 L226 170 L74 170 Z" fill="{ENAM}"/>'
    md='M80 165 Q70 260 92 330 L118 330 Q120 240 140 190 L160 190 Q180 240 182 330 L208 330 Q230 260 220 165 Z'
    t=ld(md)+t+f'<path d="{md}" fill="{DENT}" stroke="{PDL}" stroke-width="4"/>'
    t+=f'<rect x="110" y="110" width="80" height="50" rx="10" fill="{GPC if fill else CAN}"/>'
    t+=f'<path d="M110 150 Q96 240 104 322" stroke="{GPC if fill else CAN}" stroke-width="6" fill="none"/><path d="M190 150 Q204 240 196 322" stroke="{GPC if fill else CAN}" stroke-width="6" fill="none"/>'
    return t+extra
X=[]
def add(id,title,svg,q,ans,cites):
    X.append(dict(id=id,title=title,svg=svg,q=q,ans=ans,cites=cites))

add('x01','Lower incisor, deep restoration',film(incisor(extra='')+blob(150,338,34,26)+f'<rect x="120" y="70" width="60" height="30" rx="6" fill="#fff"/>','Single-rooted tooth with a large restoration and a round periapical radiolucency'),
    'What do you see, and what do you do next?',
    ['Deep restoration close to the pulp','Well-defined periapical radiolucency at the apex, lamina dura lost','Likely pulp necrosis with apical periodontitis: confirm with cold and EPT before diagnosing','A lesion this visible has eroded the cortex; smaller cancellous lesions can be missed'],['S01-001','S04-001','S02-001'])
add('x02','Lateral radiolucency',film(incisor()+blob(185,210,20,30),'Single root with a radiolucency on the side of the mid-root'),
    'The pulp does not respond to testing. What explains the lateral lesion?',
    ['Radiolucency beside the mid-root, not at the apex','Lateral (accessory) canal carrying infection from the necrotic pulp','Rule out a vertical root fracture or periodontal pocket by probing','Expect it to heal after RCT'],['S07-001','S02-016'])
add('x03','Ballooned canal',film(incisor(extra=blob(150,200,22,28,CAN)),'Canal with a smooth, symmetric oval enlargement in the mid-root'),
    'What is this, and how do you confirm it?',
    ['Smooth, symmetric enlargement centred on the canal; canal outline lost through it','Internal resorption','A shifted film keeps it centred on the canal','RCT stops it (blood supply comes through the canal); warm/thermoplastic or bioceramic fill'],['S04-014'])
add('x04','Mottled cervical area',film(incisor()+f'<path d="M122 150 q14 -12 32 -2 q14 16 -2 30 q-18 10 -30 -6 z" fill="{DARK}" opacity=".7"/>'+''.join(f'<circle cx="{128+i*6}" cy="{158+(i%3)*7}" r="2.5" fill="{DENT}" opacity=".7"/>' for i in range(5)),'Irregular mottled radiolucency at the neck of the tooth with the canal outline visible through it'),
    'What do you see, and what would you order next?',
    ['Irregular, mottled radiolucency at the cervical root','Canal outline runs intact through it: external, not internal','External cervical resorption','Limited CBCT to classify height, spread and pulp proximity (Heithersay, Patel)'],['S04-018','S04-012','S04-013','S01-007'])
add('x05','Short root after replantation',film(incisor(root_end=275)+f'<path d="M132 262 q18 24 36 0 l6 16 q-24 26 -48 0 z" fill="{DARK}"/>'+blob(150,284,28,16),'Root shorter than expected with a ragged end and an adjacent radiolucency'),
    'This incisor was replanted 3 months ago and RCT was not started. What happened?',
    ['Root shortened with an irregular radiolucency in root and bone','Inflammatory (infection-related) external resorption','Bacteria in the necrotic pulp drive resorption through damaged cementum','Start RCT now with calcium hydroxide; the process can stop'],['S05-021','S06-033','S10-012'])
add('x06','PDL space gone',film(incisor().replace(f'stroke="{PDL}" stroke-width="4"',f'stroke="{BONE}" stroke-width="2"')+f'<path d="M128 230 L133 318 Q150 336 167 318 L172 230 Q150 246 128 230 Z" fill="#7d8a8e"/>'+''.join(f'<path d="M{132+i*7} {236+(i%2)*30} q6 20 -2 40" stroke="#9aa6a9" stroke-width="2" fill="none"/>' for i in range(6)),'Root with no visible PDL space and bone-like texture invading the root'),
    'Avulsed, stored dry for 2 hours, replanted 2 years ago. What do you see?',
    ['No PDL space; bone pattern growing into the root','Replacement resorption (ankylosis)','Clinically: metallic percussion sound, no mobility, infraocclusion in a growing patient','Decoronation when infraocclusion progresses in a child'],['S09-018','S10-012','S06-032'])
add('x07','Post and a halo',film(incisor(fill=True,canal_w=10,extra=f'<rect x="143" y="70" width="14" height="120" rx="4" fill="#fff"/>')+f'<path d="M118 160 Q110 280 150 348 Q190 280 182 160" stroke="{DARK}" stroke-width="12" fill="none" opacity=".85"/>','Root-filled tooth with a long post and a radiolucency running down both sides of the root to the apex'),
    'There is a 9 mm narrow pocket on the buccal. What do you think?',
    ['Long post; radiolucency hugging the root on both sides (halo / J shape)','With a narrow isolated pocket: vertical root fracture','CBCT may show bone loss pattern; artefacts limit it; flap to confirm','Prognosis hopeless for the root: extraction or root resection'],['S02-016','S01-011','S09-021'])
add('x08','Furcation lesion after RCT',film(molar(extra=blob(150,215,24,22)+f'<circle cx="150" cy="185" r="6" fill="#fff"/>'),'Root-filled molar with a small radiopaque speck and radiolucency in the furcation'),
    'The access was done last month. What is the speck in the furcation?',
    ['Radiopaque material in the furcation with a furcal radiolucency','Furcal perforation with extruded material','Repair as soon as possible with MTA/calcium silicate','Prognosis worse when large, delayed, or near the crest'],['S08-010','S08-011'])
add('x09','Bright line in a canal',film(molar(fill=False,extra=f'<path d="M106 270 Q103 295 104 318" stroke="#fff" stroke-width="5" fill="none"/>'),'Molar with a short bright line in the apical third of the mesial canal'),
    'What is this, and what are the options?',
    ['Separated instrument in the apical third of the mesial root','Options: remove (ultrasonics, if visible), bypass, or fill to it and monitor','Retained fragment did not lower healing much; a pre-op lesion matters more','Tell the patient and document'],['S08-008','S08-009','S08-006'])
add('x10','Dense bone at the apex',film(incisor()+blob(150,345,38,26,'#e3e8e9',.75),'Single root with a diffuse radiopacity around the apex'),
    'The tooth has irreversible pulpitis. What is the radiopacity?',
    ['Diffuse radiopacity around the apex, PDL space visible','Condensing osteitis: bone reaction to low-grade inflammation','Differential: idiopathic osteosclerosis (normal pulp), cemento-osseous dysplasia','Usually regresses after RCT'],['S04-005','S04-006'])
add('x11','Line across the root',film(incisor()+f'<path d="M118 220 L182 236" stroke="{DARK}" stroke-width="5"/>','Single root with a thin dark line crossing the middle third'),
    'Trauma this morning; the crown is mobile. What do you see?',
    ['Horizontal root fracture in the middle third','Take more angles or an occlusal film: visible only near-parallel to the beam','Reposition, flexible splint 4 weeks, monitor the pulp','Most mid-root fractures heal'],['S01-012','S09-019','S06-032'])
add('x12','Root filling off centre',film(molar(fill=True,extra=f'<path d="M98 160 Q88 240 98 322" stroke="{CAN}" stroke-width="4" fill="none" stroke-dasharray="4 5"/>'+blob(98,336,22,16)),'Root-filled molar with an unfilled canal shadow in the mesial root and an apical radiolucency'),
    'Root filled 3 years ago, now tender. What might have been missed?',
    ['Root filling sits off-centre in the mesial root with an unfilled canal shadow beside it','Apical radiolucency on that root','Missed canal (MB2 in an upper molar, MM or ML in a lower molar)','Limited CBCT to find it; non-surgical retreatment'],['S07-005','S01-013','S09-005'])

# ---- round 2 (job 33) ----
def openapex(cx=150,top=40,root_end=285):
    crown=f'<path d="M{cx-36} {top+20} Q{cx} {top-14} {cx+36} {top+20} L{cx+30} {top+110} L{cx-30} {top+110} Z" fill="{ENAM}"/>'
    root=f'<path d="M{cx-30} {top+105} L{cx-26} {root_end} L{cx-14} {root_end} L{cx-15} {top+105} Z M{cx+30} {top+105} L{cx+26} {root_end} L{cx+14} {root_end} L{cx+15} {top+105} Z" fill="{DENT}" stroke="{PDL}" stroke-width="3"/>'
    pulp=f'<path d="M{cx-15} {top+40} L{cx+15} {top+40} L{cx+14} {root_end} L{cx-14} {root_end} Z" fill="{CAN}"/>'
    return root+crown+pulp
add('x13','Wide-open apex',film(openapex()+blob(150,305,40,26),'Short root with thin walls, a wide canal open at the end, and a periapical radiolucency'),
    'A 9-year-old with a necrotic incisor after trauma. What do you see, and what are the options?',
    ['Immature root: thin dentin walls, wide canal, open (blunderbuss) apex','Periapical radiolucency: pulp necrosis with apical periodontitis','Pulp tests are unreliable in immature teeth','Options: regenerative endodontics (continued root development possible) or an MTA apical plug'],['S02-007','S06-025','S06-044','S06-024','S09-020'])
add('x14','Filling past the apex',film(incisor(fill=True,root_end=320)+blob(150,340,30,22,DARK,.8)+f'<path d="M146 318 L148 350 L156 352 L154 318 Z" fill="{GPC}"/>'+f'<circle cx="168" cy="356" r="6" fill="{GPC}"/>','Root filling extending beyond the apex into a periapical radiolucency, with a small sealer puff'),
    'The tooth had a lesion before treatment. How does the extent of fill affect outcome?',
    ['Gutta-percha and sealer extruded beyond the apex into the lesion','In teeth with lesions, fills ending 0-2 mm short healed best; overfills healed less often','Review at 1 year; surgery only if disease persists'],['S09-011','S10-001'])
add('x15','Short fill and a leaking crown',film(incisor(fill=False,extra=f'<path d="M139 80 L161 80 L155 250 L145 250 Z" fill="{GPC}"/>'+''.join(f'<circle cx="150" cy="{110+i*35}" r="3" fill="{CAN}"/>' for i in range(4))+f'<path d="M114 60 L186 60 L182 74 L118 74 Z" fill="#fff"/><path d="M178 66 l10 0 l-2 18 z" fill="{DARK}"/>')+blob(150,338,30,22),'Root filling ending well short with voids, a restoration with a gap at the margin, and an apical radiolucency'),
    'Root filled 4 years ago, now a lesion. Why might it have failed?',
    ['Root filling about 4-5 mm short with voids: canal not fully cleaned or sealed','Open margin on the coronal restoration: coronal leakage','Both a good root filling and a good restoration improve periapical health','Plan: new restoration and non-surgical retreatment'],['S09-011','S09-022','S06-016','S09-005'])
add('x16','Healing after surgery?',film(incisor(fill=True,root_end=300)+f'<rect x="138" y="296" width="24" height="10" fill="#fff"/>'+f'<path d="M128 316 q22 -10 44 2 q10 16 -6 28 q-20 8 -36 -6 q-8 -12 -2 -24 z" fill="{DARK}" opacity=".55"/>'+f'<path d="M128 316 q22 -10 44 2" stroke="#c9d1d3" stroke-width="2" fill="none"/>','Root-end filled tooth with an irregular small radiolucency at the resected apex, partly bordered by bone'),
    'One year after apical surgery, no symptoms. Is this a failure?',
    ['Resected root with a root-end filling; small, irregular, asymmetric radiolucency not touching the root end','Fits incomplete healing (scar tissue) by Rud and Molven criteria','Scar often looks like disease: CBCT overcalls it','No symptoms: keep reviewing, do not re-operate'],['S10-009','S10-014'])
add('x17','Canal that disappears',film(incisor(canal=True,canal_w=2,extra=f'<rect x="130" y="66" width="40" height="60" rx="6" fill="{DENT}"/>'),'Incisor with no visible pulp chamber and only a faint thin canal line in the apical half'),
    'Hit 6 years ago; the crown is yellow and the tooth tests negative. No lesion. Do you treat it?',
    ['Pulp canal obliteration: chamber and coronal canal calcified','Only a minority develop necrosis; no RCT without signs of disease','If a lesion or symptoms appear: CBCT and consider guided endodontics to find the canal','Yellow crown alone is not an indication'],['S04-011','S06-043','S01-007'])
add('x18','Tooth within a tooth',film(incisor(canal=True,extra=f'<path d="M136 56 Q150 44 164 56 L158 170 Q150 182 142 170 Z" fill="{ENAM}" stroke="{DARK}" stroke-width="3"/>')+blob(150,338,26,20),'Lateral incisor with an enamel-lined invagination from the crown into the root, and an apical radiolucency'),
    'A peg-shaped lateral with a deep palatal pit, swelling, no caries. What is it?',
    ['Enamel-lined invagination extending into the root: dens invaginatus','Oehlers type by depth (type I to III)','Infection can enter through the invagination while the main pulp is still vital: test it','Treat the invagination alone if the pulp is vital; CBCT helps plan'],['S07-007','S01-007'])
add('x19','Lucencies under vital lower incisors',film(incisor(cx=100)+incisor(cx=200)+blob(100,332,24,18,DARK,.8)+blob(200,334,22,18,DARK,.8)+f'<circle cx="200" cy="334" r="8" fill="#e3e8e9" opacity=".8"/>','Two lower incisors, each with an apical radiolucency, one with a radiopaque centre'),
    'A 45-year-old woman, no symptoms, both incisors respond normally to cold. What is it?',
    ['Apical radiolucencies, one with a radiopaque centre, on teeth with normal pulps','Periapical cemento-osseous dysplasia (early to mixed stage)','Pulp tests decide: vital teeth need no RCT','Monitor; avoid unnecessary treatment or biopsy'],['S04-006','S02-001','S04-007'])
add('x20','Sinus floor and a molar',film(f'<path d="M14 14 L286 14 L286 40 Q150 20 14 40 Z" fill="{DARK}" opacity=".9"/>'+f'<path d="M60 40 Q104 0 150 40 Z" fill="#9aa6a9" opacity=".8"/>'+f'<path d="M14 40 Q150 20 286 40" stroke="#e3e8e9" stroke-width="3" fill="none"/>'+'<g transform="translate(0,380) scale(1,-1)">'+molar(fill=False)+'</g>'+blob(102,64,24,18,DARK,.85),'Upper molar with a radiolucency at the mesiobuccal root apex and a domed soft-tissue thickening in the sinus above'),
    'Blocked nose on one side for weeks; ENT found nothing. What do you see?',
    ['Periapical lesion on a molar root next to the sinus floor','Thickened sinus lining (mucositis) over the root','Odontogenic sinusitis from a necrotic pulp; test the tooth','CBCT shows more than periapicals; RCT resolves the sinus findings when it is the cause'],['S04-008','S01-008','S01-007'])

# ---- round 3 (job 50) ----
def fused(extra=''):
    t=f'<path d="M70 70 Q150 30 230 70 L226 170 L74 170 Z" fill="{ENAM}"/>'
    fd='M84 165 Q96 270 132 330 L168 330 Q204 270 216 165 Z'
    t=ld(fd)+t+f'<path d="{fd}" fill="{DENT}" stroke="{PDL}" stroke-width="4"/>'
    t+=f'<rect x="110" y="110" width="80" height="50" rx="10" fill="{CAN}"/>'
    t+=f'<path d="M128 160 Q138 250 147 320 L153 320 Q162 250 172 160 Z" fill="{CAN}"/>'
    return t+extra
add('x21','One wide root on a lower second molar',film(fused()+blob(150,342,30,18,DARK,.7),'Lower molar with fused, conical roots, one wide canal shadow and a small apical radiolucency'),
    'A 38-year-old of East Asian descent with irreversible pulpitis. What anatomy do you expect?',
    ['Roots fused into one conical mass with a single wide canal shadow','Suspect a C-shaped canal system: most common in East Asian populations','Limited CBCT is justified when anatomy is this unclear','Clean the fins with activated irrigation; avoid strip perforation on the thin lingual groove'],['S07-006','S01-007','S06-013'])
add('x22','Shorter crown after a fall',film(incisor(cx=95,top=40)+incisor(cx=205,top=78,root_end=344).replace(f'stroke="{PDL}" stroke-width="4"',f'stroke="{BONE}" stroke-width="2"').replace('class="ld"','class="ld" visibility="hidden"'),'Two incisors: the right one sits higher in the bone with its crown shorter and no visible PDL space'),
    'A 16-year-old fell 2 hours ago. The right incisor looks shorter and has a metallic percussion sound. What do you see?',
    ['Right incisor displaced apically: crown edge higher than its neighbour','PDL space lost around the root: the tooth is driven into bone','Intrusive luxation of a mature tooth: pulp necrosis is almost certain','Reposition by guideline, splint, and start RCT with calcium hydroxide within about 2 weeks'],['S09-017','S06-038','S06-033'])
add('x23','Transplanted tooth one year on',film(molar(fill=False).replace(f'<rect x="110" y="110" width="80" height="50" rx="10" fill="{CAN}"/>',f'<rect x="126" y="124" width="48" height="26" rx="8" fill="{CAN}"/>').replace('stroke-width="6"','stroke-width="3"'),'Molar with a normal PDL space, a small pulp chamber and narrow canals'),
    'A third molar was transplanted into the first molar site of a 14-year-old a year ago. It tests negative to cold but is symptom-free. Is the pulp dead?',
    ['Continuous PDL space and lamina dura: periodontal healing, no resorption','Chamber and canals narrowing: pulp canal obliteration from revascularization','A negative cold test alone is not necrosis here; no RCT without signs of disease','Survival of transplanted immature teeth is about 96% at 10 years'],['S07-033','S04-011','S09-034'])
add('x24','File past the end of the root',film(incisor(root_end=320)+f'<path d="M148 60 L148 340" stroke="#fff" stroke-width="3"/><rect x="138" y="52" width="20" height="10" fill="#e4572e"/>'+blob(150,338,26,20),'Working length film with the file tip extending beyond the root apex into a radiolucency'),
    'Working length film during treatment of a necrotic tooth. What is wrong, and what risk does it carry?',
    ['File tip about 2 mm beyond the radiographic apex','Working length too long: confirm with an apex locator and shorten','Over-instrumentation of necrotic canals pushes bacteria and debris out (bacteremia, flare-up)','With an overlong length, irrigant can be extruded: sodium hypochlorite accident'],['S06-007','S03-016','S08-012'])

# ---- round 4 (job 58) ----
add('x25','A line across the root',film(incisor()+f'<path d="M118 228 L182 214" stroke="{DARK}" stroke-width="6"/>','Single incisor with a dark horizontal line crossing the middle third of the root'),
    'A 19-year-old was hit in the face 3 days ago. The incisor is slightly mobile and responds to cold. What do you see, and what decides the outcome?',
    ['Thin radiolucent line crossing the root in the middle third: horizontal root fracture','A fracture shows only when the beam runs nearly parallel to its plane: take more than one angle','Reposition if displaced and splint flexibly; treat the coronal segment only if it becomes necrotic','Healing type depends on root development, displacement and splinting'],['S01-012','S09-019','S06-038'])
add('x26','Ballooned canal that breaks through',film(incisor()+blob(150,200,22,30,CAN)+blob(180,204,16,20,DARK,.9),'Incisor whose canal widens into an oval in the mid-root, with the defect reaching the side of the root and a radiolucency beside it'),
    'The tooth is symptom-free with a pink spot near the gingiva. What do you see, and what changes the prognosis?',
    ['Oval enlargement of the canal centred on it: internal resorption, confirm with a shifted film','Here the defect reaches the root surface with a lateral lesion: perforating internal resorption','Prognosis is that of a perforation: size, location relative to the crestal bone and time to repair','Remove the pulp tissue, then repair the perforating defect with a calcium silicate cement; perforations repaired with MTA healed in about 86%'],['S04-014','S08-010','S08-011'])
add('x27','Small shadow after apical surgery',film(incisor(root_end=300,fill=True)+f'<rect x="140" y="278" width="20" height="12" fill="#fff"/>'+f'<path d="M150 300 q20 2 22 14 q-4 10 -16 8 q-8 8 -16 0 q-6 -10 10 -22 z" fill="{DARK}" opacity=".75"/>','Root-filled incisor with a shortened root, a bright root-end filling and a small irregular radiolucency beside the apex'),
    'One year after microsurgery the patient has no symptoms and no sinus tract. Healed or not?',
    ['Root resected with a dense root-end filling in place','Small, irregular radiolucency set off to the side of the apex','Fits incomplete healing (scar tissue) in the Rud, Andreasen and Jensen scheme','Many such lesions are scar tissue on histology; review at intervals rather than re-operate'],['S10-009','S10-014','S10-004'])
mhalf=(f'<path d="M70 70 Q110 46 150 52 L150 170 L74 170 Z" fill="#fff"/>'
       f'<path d="M80 165 Q70 260 92 330 L118 330 Q120 240 140 190 L150 168 Z" fill="{DENT}" stroke="{PDL}" stroke-width="4"/>'
       f'<path d="M104 150 Q96 240 104 322" stroke="{GPC}" stroke-width="6" fill="none"/>'
       f'<rect x="168" y="176" width="54" height="150" rx="20" fill="{BONE}" opacity=".5"/>')
add('x28','A molar with only one root',film(mhalf,'Lower molar region with only the mesial half and mesial root present, restored with a crown, and bone filling the distal site'),
    'Two years ago the distal root of this lower molar was removed because of a vertical root fracture. What do you check?',
    ['Mesial half kept as a single-rooted tooth under a crown; distal site filled with bone','The distal root was hopeless once fractured, so root resection was the alternative to extraction','Check the furcation side of the mesial root for a narrow pocket or new lesion','Full cuspal coverage matters: uncrowned root-filled teeth were lost about six times more often'],['S09-021','S02-016','S06-017'])

json.dump(X,open(os.path.join(ROOT,'citation-trainer','xray.json'),'w'),ensure_ascii=False)
if os.environ.get('XRAY_PREVIEW'):  # optional contact sheet of every film, e.g. XRAY_PREVIEW=/tmp/films.html
    open(os.environ['XRAY_PREVIEW'],'w').write('<!DOCTYPE html><html><body style="margin:0;display:flex;flex-wrap:wrap;gap:6px;background:#fff">'+''.join('<div style="width:190px">'+x['svg']+'<div style="font:12px sans-serif">'+x['id']+'</div></div>' for x in X)+'</body></html>')
print(len(X))

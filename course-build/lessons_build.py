import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F='font-family="\'Source Sans 3\',system-ui,sans-serif"'
def box(x,y,w,h,fill,stroke,txt,sub='',tc='#14181a',r=10,fs=15):
    t=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
    lines=txt.split('|')
    cy=y+h/2-(len(lines)-1)*9-(8 if sub else 0)
    for i,l in enumerate(lines):
        t+=f'<text x="{x+w/2}" y="{cy+i*18+5}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{tc}">{l}</text>'
    if sub:
        for j,sl in enumerate(sub.split('|')):
            t+=f'<text x="{x+w/2}" y="{cy+len(lines)*18+2+j*16}" text-anchor="middle" font-size="13" fill="{tc}" opacity=".8">{sl}</text>'
    return t
def arrow(x1,y1,x2,y2,c='#5b676b',lab='',lx=None,ly=None):
    t=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2" marker-end="url(#ah)"/>'
    if lab: t+=f'<text x="{lx if lx is not None else (x1+x2)/2+6}" y="{ly if ly is not None else (y1+y2)/2-4}" font-size="13" fill="{c}" font-weight="600">{lab}</text>'
    return t
def svg(w,h,body,label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" {F} xmlns="http://www.w3.org/2000/svg"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5b676b"/></marker></defs>{body}</svg>'
FILM='#1d2a30';BONE='#eef2ea';GP='#e4572e';GPS='#fbe3da';OK='#2747c4';OKS='#e2e8fb';GR='#f3f6f7';LN='#c9d3d6'

# 1 Diagnostic terminology: two-axis diagnosis board
b=''
b+=f'<text x="20" y="28" font-size="15" font-weight="700" fill="{OK}">Pulp diagnosis</text>'
pul=[('Normal pulp','cold: brief response'),('Reversible pulpitis','cold: sharp, resolves fast'),('Symptomatic irreversible','lingering pain, spontaneous'),('Asymptomatic irreversible','deep caries/exposure, no pain'),('Pulp necrosis','no response'),('Previously treated','root filled'),('Previously initiated','pulpotomy / pulpectomy')]
for i,(a,s) in enumerate(pul):
    y=40+i*46; fill=OKS if i<4 else GR
    b+=box(20,y,300,40,fill,LN,a,s,fs=14)
b+=f'<text x="400" y="28" font-size="15" font-weight="700" fill="{GP}">Apical diagnosis</text>'
ap=[('Normal apical tissues','no percussion pain, intact lamina dura'),('Symptomatic apical periodontitis','pain on biting or percussion'),('Asymptomatic apical periodontitis','radiolucency, no symptoms'),('Acute apical abscess','rapid onset, swelling'),('Chronic apical abscess','sinus tract, little pain'),('Condensing osteitis','diffuse radiopacity')]
for i,(a,s) in enumerate(ap):
    y=40+i*46+23
    b+=box(400,y,300,40,GPS if i else GR,LN,a,s,fs=14)
b+=f'<text x="360" y="360" text-anchor="middle" font-size="22" font-weight="700" fill="#14181a">+</text>'
b+=f'<text x="360" y="378" text-anchor="middle" font-size="13" fill="#5b676b">every tooth gets one of each</text>'
L1=svg(720,390,b,'Pulp diagnoses on the left and apical diagnoses on the right; each tooth gets one of each')

# 2 CBCT decision ladder
b=''
b+=box(20,30,200,70,GR,LN,'Clinical exam','history, tests, probing')
b+=arrow(220,65,262,65)
b+=box(264,30,200,70,GR,LN,'2D periapicals','two angles, bitewing')
b+=arrow(464,65,506,65)
b+=box(508,30,192,70,OKS,OK,'Question answered?','',tc=OK)
b+=arrow(604,100,604,150,OK,'Yes',612,130)
b+=box(508,152,192,56,OKS,OK,'Stop: no CBCT','',tc=OK)
b+=arrow(508,90,400,188,GP)
b+=f'<text x="424" y="128" text-anchor="end" font-size="13" fill="{GP}" font-weight="600">No, and the answer would</text><text x="424" y="144" text-anchor="end" font-size="13" fill="{GP}" font-weight="600">change the treatment</text>'
b+=box(150,190,320,74,FILM,FILM,'Limited-FOV CBCT','smallest field, lowest dose that answers it',tc=BONE)
b+=f'<rect x="150" y="282" width="550" height="54" rx="10" fill="{GPS}" stroke="{GP}"/><text x="425" y="304" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">ALADAIP: as low as diagnostically acceptable,</text><text x="425" y="323" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">indication-oriented and patient-specific</text>'
L2=svg(720,350,b,'Exam and 2D films first; CBCT only when the question is unanswered and the answer would change treatment')

# 3 VPT ladder: pulp tissue removed increases
b=''
steps=[('Selective caries|removal','leave firm dentin|over pulp'),('Direct pulp cap','pinpoint exposure,|bleeding controlled'),('Partial pulpotomy','remove 2–3 mm|of inflamed pulp'),('Full pulpotomy','remove coronal pulp|to orifices'),('Pulpectomy (RCT)','remove all|pulp tissue')]
for i,(a,s) in enumerate(steps):
    x=20+i*138; h=96+i*34; y=320-h
    col=OKS if i<4 else GR
    b+=f'<rect x="{x}" y="{y}" width="128" height="{h}" rx="10" fill="{col}" stroke="{OK if i<4 else LN}" stroke-width="1.5"/>'
    for j,l in enumerate(a.split('|')): b+=f'<text x="{x+64}" y="{y+22+j*17}" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">{l}</text>'
    for j,l in enumerate(s.split('|')): b+=f'<text x="{x+64}" y="{y+22+len(a.split("|"))*17+4+j*15}" text-anchor="middle" font-size="13" fill="#3d4a4e">{l}</text>'
b+=arrow(30,30,690,30,GP)
b+=f'<text x="30" y="20" font-size="13" font-weight="600" fill="{GP}">More pulp removed</text>'
b+=f'<text x="20" y="342" font-size="13" fill="{OK}" font-weight="600">Blue = vital pulp therapy with a calcium silicate cement (MTA, Biodentine)</text>'
L3=svg(720,352,b,'Vital pulp therapy options from selective caries removal to pulpectomy, removing more pulp at each step')

# 4 Periapical lesion histology: Nair 1996 bar + cyst types
b=''
segs=[('Granuloma','50%',50,OK),('Abscess','35%',35,GP),('Pocket cyst','6%',6,'#8a6bd1'),('True cyst','9%',9,FILM)]
x=20
for n,p,v,c in segs:
    w=680*v/100
    b+=f'<rect x="{x}" y="40" width="{w}" height="46" fill="{c}"/>'
    if v>=30: b+=f'<text x="{x+w/2}" y="68" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">{n} {p}</text>'
    x+=w
b+=f'<text x="20" y="28" font-size="14" font-weight="700" fill="#14181a">Periapical lesions removed with extracted teeth (Nair 1996)</text>'
b+=f'<text x="700" y="104" text-anchor="end" font-size="13" fill="#3d4a4e">Cysts 15%: pocket 6% and true 9%</text>'
# pocket cyst drawing
def root(cx,top):
    return f'<path d="M{cx-34} {top} L{cx-22} {top+150} Q{cx} {top+170} {cx+22} {top+150} L{cx+34} {top}" fill="{BONE}" stroke="#8a9a9e" stroke-width="2"/><path d="M{cx-6} {top} L{cx-3} {top+152} L{cx+3} {top+152} L{cx+6} {top}" fill="#c9a07a"/>'
b+=root(180,130)
b+=f'<path d="M140 300 Q180 250 220 300 Q230 350 180 360 Q130 350 140 300z" fill="none" stroke="#8a6bd1" stroke-width="5"/>'
b+=f'<text x="180" y="384" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">Pocket (bay) cyst</text><text x="180" y="402" text-anchor="middle" font-size="13" fill="#3d4a4e">lumen open to the canal: can heal after RCT</text>'
b+=root(520,130)
b+=f'<ellipse cx="520" cy="335" rx="52" ry="32" fill="none" stroke="{FILM}" stroke-width="5"/><text x="520" y="384" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">True cyst</text><text x="520" y="402" text-anchor="middle" font-size="13" fill="#3d4a4e">closed lumen, separate from the canal: may need surgery</text>'
L4=svg(720,412,b,'Nair 1996: half of periapical lesions were granulomas, a third abscesses and 15% cysts; pocket cysts open to the canal, true cysts are closed')

# 5 Trauma splint chart (IADT 2020)
rows=[('Subluxation','up to 2 wk','only if needed for comfort',2),('Extrusion','2 wk','flexible splint',2),('Avulsion','2 wk','flexible splint',2),('Lateral luxation','4 wk','flexible splint',4),('Intrusion','4 wk','after repositioning',4),('Root fracture','4 wk','up to 4 months if cervical',4),('Alveolar fracture','4 wk','',4)]
b=f'<text x="20" y="24" font-size="14" font-weight="700" fill="#14181a">Splint time by injury (IADT 2020; check against AAE 2026)</text>'
for i,(n,t,note,wk) in enumerate(rows):
    y=40+i*40
    b+=f'<text x="20" y="{y+22}" font-size="14" font-weight="700" fill="#14181a">{n}</text>'
    w=wk*75
    b+=f'<rect x="170" y="{y+6}" width="{w}" height="24" rx="5" fill="{GP if wk==4 else OK}"/>'
    b+=f'<text x="{176+w}" y="{y+23}" font-size="13" font-weight="700" fill="#14181a">{t}</text>'
    if note: b+=f'<text x="{176+w+(78 if t.startswith("up") else 48)}" y="{y+23}" font-size="13" fill="#3d4a4e">{note}</text>'
for k in range(5):
    b+=f'<line x1="{170+k*75}" y1="36" x2="{170+k*75}" y2="320" stroke="{LN}" stroke-dasharray="3 4"/><text x="{170+k*75}" y="334" text-anchor="middle" font-size="13" fill="#5b676b">{k} wk</text>'
L5=svg(720,344,b,'Splint durations: two weeks for subluxation, extrusion and avulsion; four weeks for lateral luxation, intrusion, root and alveolar fractures')

# 6 Resorption map on a tooth
b=''
b+=f'<path d="M300 30 Q360 10 420 30 L430 120 L412 330 Q360 370 308 330 L290 120 Z" fill="{BONE}" stroke="#8a9a9e" stroke-width="2"/>'
b+=f'<path d="M352 60 L356 330 L364 330 L368 60 Z" fill="#c9a07a"/>'
b+=f'<line x1="270" y1="120" x2="450" y2="120" stroke="#8a9a9e" stroke-dasharray="4 4"/><text x="460" y="124" font-size="13" fill="#5b676b">bone crest</text>'
# lesions
b+=f'<circle cx="298" cy="135" r="14" fill="{GP}"/>'   # ECR
b+=f'<ellipse cx="360" cy="210" rx="18" ry="26" fill="{FILM}"/>'  # internal
b+=f'<path d="M410 260 q8 6 0 12 q8 6 0 12 q8 6 0 12" stroke="{OK}" stroke-width="6" fill="none"/>'  # inflammatory
b+=f'<path d="M318 300 l-10 8 l8 6 l-10 8" stroke="#8a6bd1" stroke-width="6" fill="none"/>'  # replacement
lab=[(298,135,30,110,'External cervical (invasive)','below the epithelial attachment; pink spot',GP,'end'),
(360,210,30,210,'Internal','ballooned canal; stays centred on angled films',FILM,'end'),
(418,278,470,250,'External inflammatory','bowl-shaped; stops after RCT',OK,'start'),
(312,312,30,320,'Replacement (ankylosis)','root replaced by bone; metallic percussion','#8a6bd1','end')]
for x,y,tx,ty,t,s,c,anc in lab:
    lx=tx+(250 if anc=='end' else 0)
    b+=f'<line x1="{x}" y1="{y}" x2="{lx+(6 if anc=="end" else -6)}" y2="{ty-4}" stroke="{c}" stroke-width="1.5"/>'
    b+=f'<text x="{lx}" y="{ty-8}" text-anchor="{anc}" font-size="14" font-weight="700" fill="{c}">{t}</text><text x="{lx}" y="{ty+9}" text-anchor="{anc}" font-size="13" fill="#3d4a4e">{s}</text>'
L6=svg(720,380,b,'Where each type of root resorption sits: external cervical at the neck, internal in the canal, inflammatory and replacement on the root surface')

lessons=[
{"id":"diagnosis","title":"Diagnostic terminology","section":4,"minutes":6,
 "lead":"Every diagnosis on the exam has two parts: one pulp term and one apical term from the AAE consensus list. Say both, every time.",
 "svg":L1,"caption":"Pick one term from each column. Example: symptomatic irreversible pulpitis with symptomatic apical periodontitis.",
 "points":["Lingering pain to cold (more than a few seconds) or spontaneous pain separates symptomatic irreversible from reversible pulpitis.",
  "A normal periapical film does not mean normal bone: lesions confined to cancellous bone are often invisible (Bender & Seltzer).",
  "Cold is the most accurate sensibility test (Petersson), and clinical diagnosis matches histology well in most cases (Ricucci 2014).",
  "Irreversible pulpitis no longer means root canal treatment by default: grading pulpitis (Wolters) supports vital pulp therapy for many of these teeth.",
  "The AAE and ESE were drafting a joint revision of these terms in 2025. Check whether the final version is out before your exam."],
 "table":{"head":["Term","Cold test","Percussion","Radiograph"],"rows":[
  ["Normal pulp","Brief, mild response","Normal","Normal"],
  ["Reversible pulpitis","Sharp, resolves in seconds","Normal","Normal"],
  ["Symptomatic irreversible pulpitis","Lingering pain; may be spontaneous","Normal or tender","Normal or widened PDL"],
  ["Pulp necrosis","No response","Varies","Varies"],
  ["Symptomatic apical periodontitis","—","Painful","Lesion may or may not show"],
  ["Asymptomatic apical periodontitis","—","Not painful","Radiolucency"],
  ["Chronic apical abscess","—","Little or none","Radiolucency + sinus tract"],
  ["Condensing osteitis","—","Varies","Diffuse radiopacity"]]},
 "cites":["S04-001","S02-001","S02-003","S01-001","S04-017","S04-005"]},
{"id":"cbct","title":"When to order a CBCT","section":1,"minutes":5,
 "lead":"CBCT is selective, not routine: order a limited field of view only when the exam and 2D films leave a question that would change treatment.",
 "svg":L2,"caption":"The 2025 AAE/AAOMR update keeps this order: clinical exam, then 2D films, then CBCT only if needed.",
 "points":["Quote the 2025 AAE/AAOMR joint position statement (published January 2026), which replaced the 2015 version and cut the list to 12 recommendations.",
  "Periapicals miss lesions confined to cancellous bone and many posterior maxillary lesions hidden by the sinus and zygoma (Low 2008).",
  "Before treatment, periapicals showed a lesion in about 20% of roots and CBCT in about 48% (Patel 2012).",
  "CBCT changed the treatment plan in about 62% of cases (Ee 2014); with CBCT added, the pulpal diagnosis changed in 19%, the apical diagnosis in 30%, the etiology in 55% and the treatment plan in 49% (Chogle 2020). It also finds MB2 canals reliably (Blattner 2010).",
  "For vertical root fracture CBCT beats periapicals: accuracy 0.86 vs 0.66 on extracted teeth (Hassan 2009), and 88% sensitivity with 75% specificity in patients (Edlund 2011). Root filling artifacts lower its specificity.",
  "Lead aprons and thyroid collars are no longer generally recommended for CBCT under the 2025 update, though state rules may still require them."],
 "table":{"head":["Situation","Why CBCT can help"],"rows":[
  ["Signs and symptoms that disagree with 2D films","Shows lesions hidden in cancellous bone or behind the sinus"],
  ["Complex anatomy (MB2, dens invaginatus, calcified canals)","Locates canals before access"],
  ["Planning apical surgery","Shows the mandibular canal, sinus and cortical plate thickness"],
  ["Trauma: root and alveolar fractures, luxations","Fracture lines not parallel to the beam"],
  ["Resorption","Stages external cervical resorption in 3D"],
  ["Persistent problems after treatment","Missed canals, perforations, unhealed lesions"]]},
 "tablenote":"These are common indications from the AAE/AAOMR statements; read the 2025 update for its exact 12 recommendations.",
 "cites":["S01-007","S01-016","S01-008","S01-019","S01-009","S01-010","S01-021","S01-013","S01-011","S01-020","S01-006"]},
{"id":"vpt","title":"Vital pulp therapy","section":6,"minutes":7,
 "lead":"Keep the pulp when you can: current AAE and ESE guidance supports capping or pulpotomy with a calcium silicate cement, even in mature teeth with signs of irreversible pulpitis.",
 "svg":L3,"caption":"Each step removes more pulp. Choose the least invasive one that leaves healthy, controllable tissue.",
 "points":["In deep caries, selective (partial) removal that leaves firm dentin over the pulp avoids an exposure (ESE 2019).",
  "If bleeding cannot be controlled with NaOCl in a few minutes, go one step deeper, from cap to partial pulpotomy to full pulpotomy.",
  "MTA forms a more predictable dentin bridge with less inflammation than calcium hydroxide (Nair 2008).",
  "Full pulpotomy in molars with irreversible pulpitis matched root canal treatment at 5 years (Asgary 2015), and the AAE 2021 position statement supports it. Pooled pulpotomy success in irreversible pulpitis is about 86%, higher with open apices (Ather 2022; Cushley 2019).",
  "In a 2023 RCT of 60 molars with irreversible pulpitis, Biodentine full pulpotomy and RCT both succeeded in 93% at 1 year, and pulpotomy patients had less day-1 pain and higher satisfaction (Taha 2023).",
  "A 2024 meta-analysis of pulpotomy in mature teeth with irreversible pulpitis found 92.9% clinical and 78.5% radiographic success beyond 2 years, with no significant difference from root canal treatment or between full and partial pulpotomy (Li 2024).",
  "The result lasts beyond the first year. Five years after an RCT of complete versus partial pulpotomy for symptomatic irreversible pulpitis, overall success was 83% with no significant difference between the two, and secondary caries predicted failure (Ramani & Sangwan 2025).",
  "Partial pulpotomy of traumatic exposures succeeded in about 96% of teeth, regardless of exposure size or time since injury (Cvek 1978).",
  "Protect the pulp while you prepare the tooth: a 5.5 °C rise in intrapulpal temperature caused irreversible damage in some monkey pulps (Zach & Cohen 1965)."],
 "table":{"head":["Procedure","Indication","Evidence"],"rows":[
  ["Selective caries removal","Deep caries, reversible pulpitis, no exposure","ESE 2019; ESE S3 2023"],
  ["Direct pulp cap","Small exposure with controllable bleeding","Bogen 2008; Nair 2008"],
  ["Partial pulpotomy","Traumatic or carious exposure, inflamed surface pulp","Cvek 1978"],
  ["Full pulpotomy","Irreversible pulpitis signs, bleeding controlled at the orifices","Asgary 2015; AAE 2021"],
  ["Pulpectomy (RCT)","Bleeding not controllable, or necrosis","—"]]},
 "cites":["S06-040","S06-041","S06-045","S06-037","S06-036","S06-022","S06-019","S06-021","S06-023","S06-020","S04-017","S09-032","S05-019"]},
{"id":"lesions","title":"What a periapical lesion is","section":4,"minutes":5,
 "lead":"Most periapical lesions are granulomas or abscesses that heal after root canal treatment; only about 9% are true cysts that may not (Nair 1996).",
 "svg":L4,"caption":"You cannot tell these apart on a radiograph. Only histology separates a granuloma from a cyst.",
 "points":["Apical periodontitis is caused by bacteria in the root canal: germ-free rats with exposed pulps did not develop lesions (Kakehashi 1965).",
  "Bone loss comes from host cytokines such as IL-1 and TNF that activate osteoclasts (Stashenko 1990).",
  "Pocket cysts open into the canal and can heal after treatment; true cysts are self-sustaining and may need surgery (Nair 1996).",
  "A small share of lesions treated as endodontic are non-endodontic, so biopsy anything that does not heal (Kontogiannis 2015).",
  "Lesion size alone does not predict a cyst; treat non-surgically first and reassess.",
  "Under the microscope a chronic lesion is mostly lymphocytes, with more T cells than B cells (Stern 1981).",
  "Older biopsy series called far more lesions cysts: of 2,308 lesions, about 48% were granulomas and 42% cysts (Bhaskar 1966). Serial sectioning later showed far fewer true cysts (Nair 1996).",
  "Fish described four zones around infected bone: infection, contamination, irritation and stimulation. Bone resorbs in the zone of irritation and repairs from the zone of stimulation once the infection is removed (Fish 1939)."],
 "table":{"head":["Lesion","Share (Nair 1996)","Heals after RCT?"],"rows":[
  ["Granuloma","About 50%","Usually"],["Abscess","About 35%","Usually"],["Pocket cyst","About 6%","Usually"],["True cyst","About 9%","Often not; may need surgery"]]},
 "cites":["S04-002","S05-001","S05-007","S05-016","S04-007","S10-005","S05-017","S04-019","S05-025"]},
{"id":"trauma","title":"Dental trauma essentials","section":6,"minutes":8,
 "lead":"Name the current guideline (AAE 2026, built on IADT 2020), then give the splint time, pulp plan and recall schedule for the injury in front of you.",
 "svg":L5,"caption":"Flexible splints for all injuries. Times are from IADT 2020; the AAE 2026 full text was not available to confirm.",
 "points":["Avulsion prognosis depends on the periodontal ligament: dry time over 60 minutes means the PDL is likely non-viable and replacement resorption is expected (Andreasen 1995).",
  "Store an avulsed tooth in milk, saline, saliva or a balanced salt solution, never water, and replant as soon as possible.",
  "Closed-apex avulsed teeth: start root canal treatment within about 2 weeks of replantation to prevent inflammatory resorption (Trope 1992).",
  "Open-apex teeth can revascularize, so monitor them and treat only on signs of necrosis.",
  "A negative pulp test soon after trauma is not proof of necrosis: treat the tooth as vital and wait unless a periapical radiolucency, a sinus tract or an abscess appears (Bhaskar & Rappaport 1973). Necrosis risk depends on the injury and root development (Andreasen & Pedersen 1985).",
  "A wide apical foramen protects the pulp: after intrusion, teeth with a foramen of 1.2 mm or more kept their pulps far more often than those of 0.7 mm or less, after extrusion pulps did better with a foramen over about 1.5 mm, and after extrusion or lateral luxation the narrower the foramen, the higher the necrosis risk (Andreasen 1986)."],
 "table":{"head":["Injury","Splint","Pulp management"],"rows":[
  ["Subluxation","Up to 2 weeks, only for comfort","Monitor"],
  ["Extrusion","2 weeks","Mature: RCT if necrosis; immature: monitor"],
  ["Lateral luxation","4 weeks","Mature: necrosis likely, RCT when indicated; immature: monitor"],
  ["Intrusion","4 weeks","Mature: start RCT within about 2 weeks"],
  ["Avulsion, closed apex","2 weeks","Start RCT within about 2 weeks"],
  ["Avulsion, open apex","2 weeks","Monitor for revascularization"],
  ["Root fracture","4 weeks (up to 4 months if cervical)","Treat the coronal segment only if it becomes necrotic"]]},
 "tablenote":"From IADT 2020. Check splint times and recall intervals against the AAE 2026 guidelines before relying on them.",
 "cites":["S06-042","S06-038","S06-032","S09-018","S06-033","S05-026","S09-017","S09-037","S02-008","S09-019","S10-011"]},
{"id":"resorption","title":"Root resorption","section":4,"minutes":6,
 "lead":"Name the resorption type from where it sits and how it looks on two angled films, then match the treatment to the cause.",
 "svg":L6,"caption":"Shift the cone: internal resorption stays centred on the canal; external lesions move with the angle (Gartner 1976).",
 "points":["Resorption needs damage to the protective cementum or predentin plus a stimulus such as infection or pressure (Tronstad 1988).",
  "After replantation, injury to the root surface first causes surface resorption. If those cavities expose dentinal tubules and the pulp is necrotic and infected, bacteria reach the PDL through the tubules and the resorption turns inflammatory (Andreasen 1981).",
  "External inflammatory resorption is driven by infection in the canal and stops after root canal treatment; in replanted dog teeth, extirpation and calcium hydroxide started within 1–2 weeks prevented it (Trope 1992).",
  "Replacement resorption (ankylosis) follows a dead PDL and cannot be stopped; dry time over 60 minutes predicts it after avulsion (Andreasen 1995).",
  "External cervical resorption: stage it with Heithersay's classes or the 3D CBCT classification (Patel 2018); classes 1–2 respond well to TCA, curettage and restoration.",
  "For prognosis, a 2026 multi-centre study of 296 ECR teeth found 95% survival at 1 year and about 86% at 5 years. Lesions spreading over 180 degrees around the root (Patel) and internal repair did worse, while Heithersay class did not predict survival (Patel 2026).",
  "Intracoronal bleaching with 30% hydrogen peroxide can pass through cementum defects and trigger cervical resorption (Rotstein 1991)."],
 "table":{"head":["Type","Cause","Radiograph","Treatment"],"rows":[
  ["External inflammatory","Infected canal + damaged root surface","Bowl-shaped, with adjacent bone loss","Root canal treatment"],
  ["Replacement (ankylosis)","Dead PDL after trauma","Root replaced by bone, no PDL space","None stops it; monitor, plan for loss"],
  ["External cervical","Trauma, orthodontics, bleaching","Irregular; canal outline visible through it","Classes 1–3: repair; class 4: often extraction"],
  ["Internal","Inflamed pulp tissue","Smooth ballooning, centred on the canal","Root canal treatment"]]},
 "cites":["S04-014","S09-027","S05-021","S05-026","S06-033","S09-018","S04-012","S04-013","S04-018","S06-031","S09-016","S08-016"]}
]

# 7 Outcomes: healed rates bar chart
rows=[('Initial RCT','Toronto, de Chevigny 2008',86,OK),('Initial RCT','Ng 2011 (loose criteria)',89,OK),('Retreatment','Toronto, de Chevigny 2008',82,OK),('Microsurgery','Setzer 2010 meta-analysis',94,GP),('Traditional surgery','Setzer 2010 meta-analysis',59,'#8a9a9e'),('Apical surgery','Toronto, Barone 2010',74,GP)]
b=f'<text x="20" y="24" font-size="14" font-weight="700" fill="#14181a">Percent of teeth healed, by treatment and study</text>'
for i,(n,src,v,c) in enumerate(rows):
    y=40+i*44
    b+=f'<text x="20" y="{y+16}" font-size="14" font-weight="700" fill="#14181a">{n}</text><text x="20" y="{y+32}" font-size="13" fill="#5b676b">{src}</text>'
    w=v*4.2
    b+=f'<rect x="230" y="{y+6}" width="{w}" height="26" rx="5" fill="{c}"/><text x="{236+w}" y="{y+25}" font-size="14" font-weight="700" fill="#14181a">{v}%</text>'
for k in (0,50,100):
    b+=f'<line x1="{230+k*4.2}" y1="36" x2="{230+k*4.2}" y2="306" stroke="{LN}" stroke-dasharray="3 4"/><text x="{230+k*4.2}" y="322" text-anchor="middle" font-size="13" fill="#5b676b">{k}%</text>'
b+=f'<text x="20" y="346" font-size="13" fill="#3d4a4e">Functional retention (asymptomatic and in use) is higher still: about 94–95% in the Toronto studies.</text>'
L7=svg(720,356,b,'Healing rates: initial treatment about 86 to 89 percent, retreatment 82, microsurgery 94, traditional surgery 59, Toronto surgery 74')

# 8 Microsurgery root end
b=''
b+=f'<path d="M110 20 L130 20 L150 230 L90 230 Z" fill="{BONE}" stroke="#8a9a9e" stroke-width="2"/>'
b+=f'<path d="M90 230 L150 230 L142 268 Q120 290 98 268 Z" fill="none" stroke="#8a9a9e" stroke-width="2" stroke-dasharray="5 4"/>'
b+=f'<path d="M116 20 L118 280 L122 280 L124 20 Z" fill="#c9a07a"/>'
b+=f'<rect x="113" y="196" width="14" height="34" fill="{GP}"/>'
b+=f'<line x1="70" y1="230" x2="170" y2="230" stroke="{FILM}" stroke-width="2.5"/>'
lab=[(127,200,'Root-end fill: MTA or another calcium silicate','less leakage than amalgam, IRM and Super EBA',OK),
(127,220,'Ultrasonic 3 mm class I root-end prep','parallel to the long axis of the root',GP),
(160,230,'Resect 3 mm of the apex','removes about 98% of apical ramifications and 93% of lateral canals',FILM),
(146,258,'Bevel 0–10°','fewer exposed dentinal tubules than the old 45° bevel','#5b676b')]
for i,(x,y,t,s2,c) in enumerate(lab):
    ty=70+i*66
    b+=f'<line x1="{x+4}" y1="{y}" x2="250" y2="{ty-4}" stroke="{c}" stroke-width="1.5"/>'
    b+=f'<text x="256" y="{ty-6}" font-size="15" font-weight="700" fill="{c}">{t}</text><text x="256" y="{ty+12}" font-size="13" fill="#3d4a4e">{s2}</text>'
L8=svg(720,320,b,'Root-end microsurgery: 3 mm resection with a near-zero bevel, 3 mm ultrasonic preparation, calcium silicate root-end filling')

# 9 Medical history tiles
tiles=[('Heart: endocarditis risk','Premedicate only the','highest risk (AHA 2021)',GP),
('Prosthetic joints','Antibiotics generally not','recommended (ADA 2015)',OK),
('Blood thinners','Do not stop routinely;','use local hemostasis',OK),
('Antiresorptives','MRONJ risk: choose RCT','over extraction or surgery',GP),
('Diabetes','Lower healing of lesions,','more tooth loss',GP),
('Pacemakers, ICDs','Apex locators and pulp','testers were safe in tests',OK)]
b=''
for i,(t,l1,l2,c) in enumerate(tiles):
    x=20+(i%3)*232; y=20+(i//3)*150
    b+=f'<rect x="{x}" y="{y}" width="216" height="134" rx="12" fill="{GR}" stroke="{LN}"/><rect x="{x}" y="{y}" width="216" height="8" rx="4" fill="{c}"/>'
    b+=f'<text x="{x+14}" y="{y+40}" font-size="15" font-weight="700" fill="#14181a">{t}</text><text x="{x+14}" y="{y+72}" font-size="13.5" fill="#3d4a4e">{l1}</text><text x="{x+14}" y="{y+92}" font-size="13.5" fill="#3d4a4e">{l2}</text>'
b+=f'<text x="20" y="324" font-size="13" fill="#3d4a4e"><tspan fill="{GP}" font-weight="700">Orange</tspan> = changes what you do. <tspan fill="{OK}" font-weight="700">Blue</tspan> = usually no change to routine care.</text>'
L9=svg(720,336,b,'Six common medical history findings and how each changes endodontic care')

# 10 Microbiology timeline + flora
ev=[('1965','Kakehashi','No bacteria,','no lesion'),('1976','Sundqvist','Necrotic pulps with','lesions held bacteria'),('1981','Möller','Infected necrosis,','not sterile necrosis'),('1982','Fabricius','Flora shift to','strict anaerobes'),('2006','Nair','Causes of','persistent disease')]
b=f'<line x1="40" y1="60" x2="690" y2="60" stroke="{LN}" stroke-width="3"/>'
for i,(yr,who,a1,a2) in enumerate(ev):
    x=75+i*142
    b+=f'<circle cx="{x}" cy="60" r="9" fill="{GP}"/><text x="{x}" y="38" text-anchor="middle" font-size="15" font-weight="700" fill="#14181a">{yr}</text>'
    b+=f'<text x="{x}" y="92" text-anchor="middle" font-size="14" font-weight="700" fill="{GP}">{who}</text><text x="{x}" y="110" text-anchor="middle" font-size="13" fill="#3d4a4e">{a1}</text><text x="{x}" y="126" text-anchor="middle" font-size="13" fill="#3d4a4e">{a2}</text>'
b+=box(20,160,330,150,OKS,OK,'Primary infection','many species (polymicrobial)|mostly Gram-negative anaerobes|Prevotella, Porphyromonas, Fusobacterium',tc='#14181a')
b+=box(370,160,330,150,GPS,GP,'Persistent infection','few species|mostly Gram-positive facultatives|E. faecalis, also Candida',tc='#14181a')
L10=svg(720,322,b,'Landmark studies showing bacteria cause apical periodontitis, and how primary and persistent root canal flora differ')

lessons+=[
{"id":"outcomes","title":"Outcomes and prognosis","section":9,"minutes":7,
 "lead":"Quote numbers with their source: initial treatment heals about 83-86% of the time, and about 95% of root-filled teeth stay in function (Ng 2011; de Chevigny 2008).",
 "svg":L7,"caption":"Healed means no lesion and no symptoms. Functional means the tooth is retained and without symptoms, even if a lesion remains.",
 "points":["Use Friedman and Mor's terms: healed, healing, diseased, and functional, instead of success and failure.",
  "A pre-operative lesion is the main factor that lowers healing (Toronto, Ng 2011). Other factors are patency to the terminus, extent of fill and a good coronal restoration.",
  "In retreatment, teeth with poor original fillings do better than well-filled ones, because the cause of failure can be corrected (de Chevigny 2008).",
  "Tooth retention is high: 97% of 1.46 million root-filled teeth were retained at 8 years, and most extractions were teeth without crowns (Salehrabi & Rotstein 2004). For posterior teeth, pooled survival was 91% at 4–7 years and 87% at 8–20 years; the tooth factors named were remaining coronal structure, ferrule, crown-to-root ratio, periodontal disease, proximal contacts and cracks (Patel 2024).",
  "Single-tooth implants and restored root-filled teeth had similar survival, about 97% at 6+ years, and both beat fixed partial dentures (Iqbal & Kim 2007; Doyle 2007; Torabinejad 2007). This is the answer when an examiner asks whether to extract and place an implant.",
  "Disinfection drives healing: teeth with a negative culture at root filling healed in 94% vs 68% with bacteria left (Sjögren 1997). One visit and two visits heal about the same (Sathorn 2005 meta-analysis).",
  "Know the weakness of the evidence: of 306 outcome studies of nonsurgical treatment, only 6 were high-quality randomized trials and most were case series (Torabinejad 2005)."],
 "table":{"head":["Factor","Effect on outcome","Cite"],"rows":[
  ["Pre-operative periapical lesion","Lower healing","de Chevigny 2008; Ng 2011"],
  ["Fill 0–2 mm short of the apex","Best healing in teeth with lesions","Sjögren 1990"],
  ["Adequate coronal restoration","Improves periapical health","Gillen 2011"],
  ["No crown on a posterior tooth","More extractions","Salehrabi & Rotstein 2004"],
  ["Bacteria left at root filling","94% vs 68% healing","Sjögren 1997"],
  ["Diabetes","Lower healing of lesions","Fouad & Burleson 2003"],
  ["Second retreatment","Much lower success (about 47%)","Allen 1989"]]},
 "cites":["S09-026","S09-025","S06-046","S09-004","S09-005","S09-001","S09-003","S09-010","S09-011","S09-022","S09-012","S10-003","S09-030","S09-033","S09-008","S09-006"]},
{"id":"microsurgery","title":"Endodontic microsurgery","section":6,"minutes":6,
 "lead":"Modern microsurgery heals about 94% of cases, compared with 59% for traditional root-end surgery (Setzer 2010). The difference comes from magnification, ultrasonic preparation and calcium silicate fills.",
 "svg":L8,"caption":"Each part of the technique has its own citation. Name it when you describe the step.",
 "points":["Resecting 3 mm removes about 98% of apical ramifications and 93% of lateral canals (Kim & Kratchman 2006).",
  "Ultrasonic tips make a 3 mm class I preparation along the canal with little or no bevel (Carr 1997).",
  "MTA leaked less than amalgam, IRM and Super EBA as a root-end fill (Torabinejad 1994), and magnification plus MTA predicted better outcomes (Tsesis 2013).",
  "Judge healing with Rud's categories: complete, incomplete (scar tissue), uncertain or unsatisfactory. About 97% of microsurgery cases healed within a year, most by 7 months (Rubinstein & Kim 1999), and about 92% were still healed at 5–7 years (Rubinstein & Kim 2002).",
  "Check the mandibular canal and sinus on CBCT first. About 20% of patients had temporary numbness after mandibular molar surgery and about 1% permanent (Wesson & Gale 2003).",
  "Probe before you plan surgery. In a cohort reviewed on CBCT 12–48 months after microsurgery, clinical success was 87.8%; a combined endodontic-periodontal lesion carried 8.6 times the risk of failure, and an adequate root-end filling raised the chance of success 5.3 times (Zhang 2023)."],
 "table":{"head":["Step","Traditional surgery","Microsurgery"],"rows":[
  ["Magnification","None or loupes","Operating microscope"],
  ["Osteotomy","8–10 mm","3–4 mm"],
  ["Bevel","About 45°","0–10°"],
  ["Root-end preparation","Bur, often off-axis","Ultrasonic, 3 mm along the canal"],
  ["Root-end filling","Amalgam","MTA, Super EBA or bioceramic"],
  ["Healing","About 59%","About 94%"]]},
 "tablenote":"Healing rates are from the Setzer 2010 meta-analysis.",
 "cites":["S06-035","S09-008","S06-028","S06-029","S06-030","S09-009","S09-007","S10-009","S10-010","S08-013","S09-031"]},
{"id":"medhx","title":"Medical history that changes treatment","section":3,"minutes":6,
 "lead":"For each condition, the examiner wants to hear what you would do, and the guideline behind your answer.",
 "svg":L9,"caption":"Quote the current guideline, not the older one: AHA 2021 for endocarditis, AAOMS 2022 for MRONJ.",
 "points":["The AHA 2021 update kept the 2007 highest-risk list. The standard dose is amoxicillin 2 g 30–60 minutes before treatment, and clindamycin is no longer recommended for penicillin allergy.",
  "Patients with prosthetic joints generally do not need antibiotic prophylaxis (ADA 2015).",
  "Do not routinely stop aspirin, clopidogrel or anticoagulants. Control bleeding locally (Napeñas 2009).",
  "With antiresorptives, root canal treatment is preferred over extraction. MRONJ risk is low at osteoporosis doses and higher at cancer doses (AAOMS 2022).",
  "Jaw pain that local anesthesia does not relieve may be cardiac (Kreiner 2007).",
  "Patients ask whether an infected tooth harms the rest of the body. The focal infection theory led to mass extractions and later evidence does not support it (Price 1925). An umbrella review found an association between apical periodontitis and cardiovascular disease, without proof of causation (Jakovljevic 2020)."],
 "table":{"head":["Condition","What you do","Cite"],"rows":[
  ["Prosthetic valve, prior IE, some congenital defects, transplant with valvulopathy","Antibiotic prophylaxis","AHA 2021 (Wilson)"],
  ["Prosthetic joint","Usually no prophylaxis","ADA 2015 (Sollecito)"],
  ["Warfarin, DOAC, aspirin, clopidogrel","Continue; local hemostasis","Napeñas 2009"],
  ["Bisphosphonate or denosumab","Prefer RCT; avoid surgery if you can","AAOMS 2022"],
  ["Diabetes","Expect slower healing; review closely","Fouad & Burleson 2003"],
  ["Pacemaker or ICD","Apex locator and EPT are acceptable","Wilson & Baumgartner 2006"]]},
 "cites":["S03-018","S03-001","S03-002","S03-010","S03-011","S03-007","S03-003","S03-012","S03-013","S05-023","S03-006"]},
{"id":"micro","title":"Microbiology of endodontic disease","section":5,"minutes":6,
 "lead":"Bacteria cause apical periodontitis. Primary infections are mixed and mostly anaerobic, and persistent infections are fewer, hardier Gram-positive species (Figdor & Sundqvist 2007).",
 "svg":L10,"caption":"These landmark studies, in this order, answer the question \"how do we know bacteria cause it?\"",
 "points":["Exposed pulps in germ-free rats healed with dentin bridges, while pulps in normal rats became necrotic with lesions (Kakehashi 1965).",
  "Sterile necrotic pulp tissue does not cause apical periodontitis; infected tissue does (Möller 1981).",
  "Over time the canal flora shifts toward obligate anaerobes, especially at the apex (Fabricius 1982).",
  "E. faecalis survives starvation and high pH, invades tubules and forms biofilms, which is why it is linked to persistent infection (Evans 2002).",
  "Most persistent lesions come from bacteria left inside the canal. Less often they come from extraradicular infection (actinomycosis), true cysts, foreign bodies or cholesterol crystals (Nair 2006).",
  "Anachoresis, the seeding of a pulp from the bloodstream, is a doubtful route of infection: bloodborne bacteria did not localize to unfilled canals in an animal model (Delivanis 1981).",
  "An empty space is not itself the irritant: sterile hollow tubes implanted in rat tissue caused little inflammation, while contaminated ones did (Torneck 1966)."],
 "table":{"head":["","Primary infection","Persistent infection"],"rows":[
  ["Number of species","Many","Few, often one or two"],
  ["Main types","Gram-negative obligate anaerobes","Gram-positive facultatives"],
  ["Examples","Prevotella, Porphyromonas, Fusobacterium","E. faecalis, Candida albicans"],
  ["Linked symptoms","Black-pigmented species: pain, swelling, odour (Griffee 1980)","Often asymptomatic lesion"]]},
 "cites":["S05-001","S05-002","S05-003","S05-004","S05-005","S05-006","S05-008","S05-007","S05-009","S05-022","S05-024"]}
]

# 11 Complications: perforation zones + separated file decision
b=''
b+=f'<path d="M60 40 Q130 20 200 40 L205 120 L188 330 Q130 360 72 330 L55 120 Z" fill="{BONE}" stroke="#8a9a9e" stroke-width="2"/>'
b+=f'<clipPath id="tc"><path d="M60 40 Q130 20 200 40 L205 120 L188 330 Q130 360 72 330 L55 120 Z"/></clipPath><g clip-path="url(#tc)"><rect x="40" y="20" width="180" height="90" fill="{OKS}"/><rect x="40" y="110" width="180" height="44" fill="{GPS}"/><rect x="40" y="154" width="180" height="200" fill="{OKS}"/></g><path d="M60 40 Q130 20 200 40 L205 120 L188 330 Q130 360 72 330 L55 120 Z" fill="none" stroke="#8a9a9e" stroke-width="2"/><path d="M124 60 L127 330 L133 330 L136 60 Z" fill="#c9a07a"/><circle cx="160" cy="138" r="7" fill="{GP}"/>'
b+=f'<line x1="40" y1="132" x2="206" y2="132" stroke="#8a9a9e" stroke-dasharray="4 4"/>'
b+=f'<text x="212" y="80" font-size="14" font-weight="700" fill="{OK}">Coronal</text><text x="212" y="96" font-size="13" fill="#3d4a4e">good: seal and restore</text>'
b+=f'<text x="212" y="136" font-size="14" font-weight="700" fill="{GP}">Crestal</text><text x="212" y="152" font-size="13" fill="#3d4a4e">at the bone crest (dashed line):</text><text x="212" y="168" font-size="13" fill="#3d4a4e">worst, a pocket can form</text>'
b+=f'<text x="212" y="240" font-size="14" font-weight="700" fill="{OK}">Mid-root and apical</text><text x="212" y="256" font-size="13" fill="#3d4a4e">good if repaired soon</text>'
b+=f'<text x="30" y="372" font-size="13" fill="#3d4a4e">Perforation prognosis (Fuss &amp; Trope 1996): small, fresh, away from the crest is best.</text>'
b+=f'<text x="420" y="34" font-size="14" font-weight="700" fill="#14181a">Separated instrument</text>'
b+=box(420,48,280,52,GR,LN,'Can you see it with','the microscope?',fs=14)
b+=arrow(500,100,470,146,OK,'Yes',448,128); b+=arrow(620,100,650,146,GP,'No',650,128)
b+=box(400,148,170,78,OKS,OK,'Retrieve or bypass','removed or bypassed|85% vs 48% (Nevares)',fs=14)
b+=box(580,148,130,78,GPS,GP,'Leave it,','fill to it|and monitor',fs=14)
b+=f'<rect x="400" y="246" width="310" height="80" rx="10" fill="{GR}" stroke="{LN}"/><text x="555" y="272" text-anchor="middle" font-size="13.5" font-weight="700" fill="#14181a">A fragment alone did not lower healing.</text><text x="555" y="292" text-anchor="middle" font-size="13" fill="#3d4a4e">The pre-op lesion decides the outcome (Spili 2005).</text><text x="555" y="312" text-anchor="middle" font-size="13" fill="#3d4a4e">Tell the patient, and record it.</text>'
L11=svg(720,384,b,'Perforation zones by prognosis, and a decision path for a separated instrument')

# 12 Irrigation sequence
b=f'<text x="20" y="24" font-size="14" font-weight="700" fill="#14181a">One common irrigation sequence</text>'
st=[('During shaping','NaOCl','dissolves tissue,|kills and removes biofilm',GP,190),('After shaping','17% EDTA','removes the|smear layer',OK,150),('Final rinse','NaOCl','or saline; activate|with ultrasonics (PUI)',GP,150),('Optional','CHX','only after drying or|a saline flush',"#8a6bd1",150)]
x=20
for when,name,sub,c,w in st:
    b+=f'<text x="{x}" y="52" font-size="13" fill="#5b676b">{when}</text>'
    b+=box(x,60,w-10,110,c+'22' if c.startswith('#') and len(c)==7 else GR,c,name,sub,fs=17)
    x+=w+12
b+=f'<rect x="20" y="196" width="680" height="64" rx="10" fill="{GPS}" stroke="{GP}"/><text x="360" y="222" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">Never mix NaOCl and chlorhexidine in the canal</text><text x="360" y="242" text-anchor="middle" font-size="13" fill="#3d4a4e">They form a brown precipitate with para-chloroaniline that blocks tubules (Basrani 2007).</text>'
b+=f'<text x="20" y="290" font-size="13" fill="#3d4a4e">Even modern files leave 35% or more of canal walls untouched (Peters 2001), so the irrigant has to do the rest.</text>'
L12=svg(720,302,b,'Irrigation sequence: sodium hypochlorite during shaping, EDTA for the smear layer, a final activated rinse, and chlorhexidine only after a flush')

# 13 Pain and antibiotics
b=f'<text x="20" y="24" font-size="14" font-weight="700" fill="#14181a">Analgesic ladder (Hargreaves &amp; Keiser)</text>'
ld=[('Ibuprofen 600 mg','start here',OKS,OK),('+ Acetaminophen 1000 mg','better than ibuprofen alone',OKS,OK),('+ Opioid','only for severe pain',GPS,GP)]
for i,(t,s2,f,c) in enumerate(ld):
    y=220-i*78; x=20+i*40
    b+=box(x,y,260,64,f,c,t,s2,fs=14)
b+=f'<text x="410" y="24" font-size="14" font-weight="700" fill="#14181a">Antibiotics? (ADA 2019)</text>'
b+=box(410,40,290,74,GR,LN,'Pulpitis, apical periodontitis,','localized abscess',fs=14)
b+=f'<text x="555" y="134" text-anchor="middle" font-size="15" font-weight="700" fill="{OK}">No antibiotics: treat the tooth</text>'
b+=box(410,160,290,74,GPS,GP,'Spreading swelling, fever,','malaise, trismus',fs=14)
b+=f'<text x="555" y="254" text-anchor="middle" font-size="15" font-weight="700" fill="{GP}">Antibiotics plus drainage or treatment</text>'
b+=f'<text x="20" y="304" font-size="13" fill="#3d4a4e">The cause has to be removed. Antibiotics did not reduce pain in untreated pulpitis (Nagle 2000).</text>'
L13=svg(720,316,b,'Analgesic ladder from ibuprofen to an opioid, and when antibiotics are indicated')

lessons+=[
{"id":"complications","title":"Procedural complications","section":8,"minutes":7,
 "lead":"For each complication, say how you would prevent it, how you would manage it, and what it does to prognosis, and back each with a citation.",
 "svg":L11,"caption":"A crestal perforation has the worst prognosis because it can communicate with the sulcus and form a pocket.",
 "points":["NaOCl extrusion causes immediate severe pain, swelling and bleeding. Stop, reassure, give analgesics, apply cold then warm compresses, and give antibiotics only if infection is likely (Hülsmann & Hahn 2000).",
  "Rotary NiTi breaks from torsional overload or cyclic fatigue (Sattapan 2000). A glide path lowers the risk.",
  "Repair perforations quickly with MTA or another calcium silicate. About 86% healed (Mente 2014).",
  "Flare-ups happen in about 3–8% of cases. They are more common with pre-op pain and necrotic teeth with lesions, and they do not differ between single and multiple visits (Walton & Fouad 1992; Tsesis 2008).",
  "About 5% of patients have persistent pain after treatment (Nixdorf 2010). Consider non-odontogenic causes before retreating."],
 "table":{"head":["Complication","Prevention","Management"],"rows":[
  ["NaOCl accident","Side-vented needle, short of WL, never bind","Supportive care, compresses, analgesics"],
  ["Separated instrument","Glide path, single-use files, no force","Retrieve, bypass, or leave and monitor"],
  ["Perforation","Read the anatomy; CBCT when unclear","Immediate MTA repair"],
  ["Flare-up","Thorough debridement, occlusal relief if tender","Drain if swollen, analgesics"],
  ["Vertical root fracture","Limit spreader force; preserve dentin","Extraction or root resection"]]},
 "cites":["S08-012","S08-007","S06-005","S08-006","S08-009","S08-010","S08-011","S08-001","S08-002","S08-017"]},
{"id":"irrigation","title":"Irrigation and shaping","section":6,"minutes":6,
 "lead":"Shaping makes room for the irrigant, and the irrigant does most of the disinfection, because files never touch all of the canal wall.",
 "svg":L12,"caption":"Protocols vary. The examiner wants your reason for each solution and its order.",
 "points":["Schilder's goals: a continuously tapering preparation that is narrowest apically, keeps the canal's original path, and leaves the foramen in place and small (Schilder 1974).",
  "For hand instrumentation of curved canals, the balanced-force rotation technique cuts while keeping the file centred and reduces transportation (Roane 1985).",
  "NaOCl dissolves tissue through saponification and chloramination (Estrela 2002). Higher concentration, heat, agitation and surfactant all increase dissolution (Stojicic 2010).",
  "6% NaOCl was the only irrigant tested that both killed and removed biofilm (Clegg 2006).",
  "EDTA followed by NaOCl removes the smear layer (Yamada 1983). Passive ultrasonic irrigation clears debris from irregularities better than syringe alone (van der Sluis 2007).",
  "Between visits, a 7-day calcium hydroxide dressing killed bacteria that survived instrumentation, and a 10-minute dressing did not (Sjögren 1991). Remove the dressing thoroughly before obturation: residual calcium hydroxide changes the sealer's setting and film thickness (Hosoya 2004).",
  "Files leave walls untouched whatever the technique, and curved canals are cleaned worst (Walton 1976), so irrigation does the cleaning that instruments cannot.",
  "Stiff files straighten curved canals, leaving a narrow elbow and an apical zip (Weine 1975).",
  "Diluting sodium hypochlorite and loading it with organic matter both weaken its antibacterial effect, so use plenty and refresh it often (Harrison & Hand 1981)."],
 "table":{"head":["Solution","Job","Cite"],"rows":[
  ["NaOCl 0.5–6%","Dissolves tissue, kills and removes biofilm","Zehnder 2006; Clegg 2006"],
  ["17% EDTA","Removes the smear layer","Yamada 1983"],
  ["2% chlorhexidine","Substantive antimicrobial; does not dissolve tissue","Zehnder 2006"],
  ["Calcium hydroxide (dressing)","Kills residual bacteria over 7 days","Sjögren 1991"],
  ["1.5% NaOCl then EDTA (regeneration)","Kills bacteria while sparing stem cells","Martin 2014"]]},
 "cites":["S06-001","S06-004","S06-003","S06-006","S06-008","S06-009","S06-010","S06-011","S06-012","S06-013","S06-014","S07-021","S06-002","S08-018","S06-049","S06-048","S06-050"]},
{"id":"pain","title":"Pain, anesthesia and antibiotics","section":7,"minutes":6,
 "lead":"Treat the cause first. Use NSAIDs as the base of pain control, and give antibiotics only for spreading or systemic infection.",
 "svg":L13,"caption":"Antibiotics do not replace drainage or removing the source of infection.",
 "points":["An inferior alveolar nerve block often fails in irreversible pulpitis. After a failed block, articaine buccal infiltration worked most often, at about 84% (Kanaa 2012). In a network meta-analysis of 28 RCTs, a supplemental injection after a failed block (RR 2.02) and an extra injection given with the block from the start (RR 1.86) both improved success over the block alone, with no significant difference between them (Rujirawan 2025).",
  "Taking ibuprofen before treatment (Parirokh 2010) or using nitrous oxide (Stanley 2012) raised block success in irreversible pulpitis. So did a systemic corticosteroid given before treatment (RR 1.66; Alajlan 2024).",
  "Ibuprofen 600 mg with acetaminophen 1000 mg relieved pain better than ibuprofen alone (Menhinick 2004). The ADA 2024 pain guideline makes NSAIDs, with or without acetaminophen, first line and keeps opioids for when these fail or NSAIDs are contraindicated (Carrasco-Labra 2024).",
  "Know the doses and the maximum. The ADA 2024 guideline uses ibuprofen 400 mg or naproxen sodium 440 mg, with or without acetaminophen 500 mg, or acetaminophen 1000 mg alone when NSAIDs are contraindicated. Maximum daily dose: ibuprofen 2400 mg, naproxen sodium 1100 mg, acetaminophen 4000 mg (Carrasco-Labra 2024). Ask about NSAID cautions: GI, kidney and heart disease (Aminoshariae 2016).",
  "Know how they work. NSAIDs block cyclooxygenase, so less prostaglandin is made where the tissue is inflamed. Acetaminophen is a very weak COX inhibitor with little anti-inflammatory effect; it works mainly in the brain and spinal cord, through its metabolite AM404 at TRPV1 and cannabinoid CB1 receptors, helped by descending serotonin pathways (Ohashi & Kohno 2020). That is why the two add together.",
  "Nitrous oxide relieves pain by releasing the body's own opioids, which switch on descending noradrenaline pathways to the spinal cord. It calms anxiety through the benzodiazepine site of GABA-A receptors, and its anaesthetic effect likely involves NMDA blockade (Emmanouil & Quock 2007).",
  "The ADA 2019 guideline advises against antibiotics for pulpitis, apical periodontitis or a localized abscess. Penicillin added nothing to drainage of a localized abscess (Fouad 1996). The ESE position statement agrees (Segura-Egea 2018).",
  "When antibiotics are indicated, amoxicillin is first line. Abscess isolates were nearly all covered by amoxicillin-clavulanate or clindamycin, but fewer by metronidazole alone (Baumgartner & Xia 2003). The AAE 2017 guidance: amoxicillin 500 mg three times daily for 3-7 days, adding clavulanate if there is no improvement. For penicillin allergy, the ADA 2019 chairside guide gives cephalexin when there is no history of anaphylaxis, angioedema or hives, otherwise azithromycin or clindamycin (Lockhart 2019).",
  "Tell patients pain usually drops a lot within a day and is minimal by a week after treatment (Pak & White 2011 systematic review). About 40% report some pain after obturation, rarely severe, and it is more likely with pre-operative pain and in women (Ng 2004)."],
 "table":{"head":["Situation","Do this","Cite"],"rows":[
  ["Block fails in a hot tooth","Articaine buccal infiltration, then intraosseous","Kanaa 2012"],
  ["Moderate to severe post-op pain","Ibuprofen + acetaminophen","Menhinick 2004"],
  ["Localized swelling","Incise and drain or open the tooth; no antibiotic","ADA 2019; Fouad 1996"],
  ["Fever, spreading cellulitis, trismus","Drainage plus antibiotics; escalate if the airway is at risk","ADA 2019"],
  ["Pulpitis pain","Pulpotomy or pulpectomy, not antibiotics","Nagle 2000"],
  ["Maximum daily dose","Ibuprofen 2400 mg; acetaminophen 4000 mg","Carrasco-Labra 2024"],
  ["How does acetaminophen work?","Mainly central: AM404 at TRPV1 and CB1; weak COX block","Ohashi & Kohno 2020"],
  ["How does nitrous oxide work?","Opioid release, descending noradrenaline; GABA-A for anxiety","Emmanouil & Quock 2007"]]},
 "cites":["S07-029","S08-019","S07-027","S07-028","S07-008","S07-009","S07-010","S07-011","S07-013","S07-014","S07-016","S07-017","S07-018","S07-019","S07-030","S07-031","S08-004","S07-034","S07-035","S03-014"]}
]

# 14 Vertucci types
def vroot(x,paths,lab,sub):
    t=f'<path d="M{x-26} 40 Q{x} 30 {x+26} 40 L{x+18} 230 Q{x} 246 {x-18} 230 Z" fill="{BONE}" stroke="#8a9a9e" stroke-width="2"/>'
    for p in paths: t+=f'<path d="{p}" fill="none" stroke="{GP}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    t+=f'<text x="{x}" y="270" text-anchor="middle" font-size="15" font-weight="700" fill="#14181a">{lab}</text><text x="{x}" y="288" text-anchor="middle" font-size="13" fill="#3d4a4e">{sub}</text>'
    return t
def P(x,pts): return 'M'+' L'.join(f'{x+dx} {y}' for dx,y in pts)
b=''
types=[('I','1-1',[[(0,44),(0,232)]]),
('II','2-1',[[(-9,44),(-9,120),(0,170),(0,232)],[(9,44),(9,120),(0,170)]]),
('III','1-2-1',[[(0,44),(0,90),(-8,120),(-8,160),(0,190),(0,232)],[(0,90),(8,120),(8,160),(0,190)]]),
('IV','2-2',[[(-9,44),(-7,230)],[(9,44),(7,230)]]),
('V','1-2',[[(0,44),(0,140),(-7,230)],[(0,140),(7,230)]]),
('VI','2-1-2',[[(-9,44),(-9,100),(0,135),(0,165),(-7,230)],[(9,44),(9,100),(0,135)],[(0,165),(7,230)]]),
('VII','1-2-1-2',[[(0,44),(0,75),(-8,100),(-8,130),(0,155),(0,180),(-7,230)],[(0,75),(8,100),(8,130),(0,155)],[(0,180),(7,230)]]),
('VIII','3-3',[[(-12,44),(-9,230)],[(0,44),(0,232)],[(12,44),(9,230)]])]
for i,(l,sub,ps) in enumerate(types):
    x=50+i*88; b+=vroot(x,[P(x,p) for p in ps],'Type '+l,sub)
b+=f'<text x="20" y="20" font-size="13" fill="#3d4a4e">Canals entering the root (top) and leaving it at the apex (bottom). Vertucci 1984, cleared teeth.</text>'
L14=svg(720,300,b,'Vertucci canal types I to VIII drawn as roots with their canal paths')

# 15 Ray & Trope
rows=[('Good root filling + good restoration',91,OK),('Poor root filling + good restoration',68,OK),('Good root filling + poor restoration',44,GP),('Poor root filling + poor restoration',18,GP)]
b=f'<text x="20" y="24" font-size="14" font-weight="700" fill="#14181a">Teeth without periapical inflammation, % (Ray &amp; Trope 1995, approximate)</text>'
for i,(n,v,c) in enumerate(rows):
    y=44+i*54
    b+=f'<text x="20" y="{y+21}" font-size="14" font-weight="600" fill="#14181a">{n}</text>'
    w=v*3.1; b+=f'<rect x="300" y="{y+4}" width="{w}" height="26" rx="5" fill="{c}"/><text x="{306+w}" y="{y+23}" font-size="14" font-weight="700" fill="#14181a">{v}%</text>'
b+=f'<text x="20" y="276" font-size="13" fill="#3d4a4e">Blue = good restoration. Gillen 2011 meta-analysis: both matter; best when both are good.</text>'
L15=svg(720,290,b,'Ray and Trope: good restorations had far less periapical inflammation, whatever the root filling quality')

# 16 Crack spectrum
def tooth(x,crack,lab,sub,col):
    t=f'<path d="M{x-40} 60 Q{x-40} 30 {x-20} 32 Q{x} 40 {x+20} 32 Q{x+40} 30 {x+40} 60 L{x+34} 130 L{x+22} 250 L{x+6} 252 L{x} 160 L{x-6} 252 L{x-22} 250 L{x-34} 130 Z" fill="{BONE}" stroke="#8a9a9e" stroke-width="2"/>'
    t+=f'<path d="{crack}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round"/>'
    t+=f'<text x="{x}" y="280" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">{lab}</text><text x="{x}" y="298" text-anchor="middle" font-size="13" fill="#3d4a4e">{sub}</text>'
    return t
b=''
items=[('M{x} 36 L{x} 70','Craze line','enamel only','#8a9a9e'),
('M{a} 34 L{b} 110','Fractured cusp','cusp breaks off',OK),
('M{x} 38 L{x} 150','Cracked tooth','crown, may reach root',GP),
('M{x} 38 L{x} 252','Split tooth','separates in two','#c42747'),
('M{c} 180 L{c} 250','Vertical root fracture','starts in the root',FILM)]
for i,(c,l,sub,col) in enumerate(items):
    x=80+i*140; c=c.replace('{x}',str(x)).replace('{a}',str(x+22)).replace('{b}',str(x+36)).replace('{c}',str(x+14))
    b+=tooth(x,c,l,sub,col)
b+=f'<text x="20" y="18" font-size="13" fill="#3d4a4e">AAE classification of longitudinal fractures (Rivera &amp; Walton). Prognosis worsens left to right.</text>'
L16=svg(720,310,b,'Five longitudinal fracture types from craze line to vertical root fracture')

# 17 Regenerative steps
b=''
v1=[('Anesthetic, dam','little or no filing'),('1.5% NaOCl','20 mL, 5 min'),('Saline, then dry',''),('Dressing','Ca(OH)2 or TAP'),('Seal and wait','1 to 4 weeks')]
v2=[('Plain anesthetic','no vasoconstrictor'),('17% EDTA','20 mL'),('Induce bleeding','2 mm past apex'),('Clot + collagen','matrix'),('Calcium silicate','3–4 mm, then bond')]
b+=f'<text x="20" y="26" font-size="15" font-weight="700" fill="{OK}">Visit 1: disinfect</text><text x="20" y="176" font-size="15" font-weight="700" fill="{GP}">Visit 2: no signs of infection, regenerate</text>'
for i,(a,s2) in enumerate(v1): b+=box(20+i*138,38,128,86,OKS,OK,a,s2,fs=13.5)
for i,(a,s2) in enumerate(v2): b+=box(20+i*138,188,128,86,GPS,GP,a,s2,fs=13.5)
b+=f'<text x="20" y="300" font-size="13" fill="#3d4a4e">From the AAE clinical considerations. Still infected at visit 2: repeat visit 1.</text>'
L17=svg(720,312,b,'Two-visit regenerative endodontic procedure: disinfect, then induce bleeding and seal')

# 18 Pain diagnosis flow
b=''
b+=box(230,16,260,52,GR,LN,'Can you reproduce the pain','with tests on one tooth?',fs=14)
b+=arrow(300,68,170,110,OK,'Yes',210,90); b+=arrow(420,68,550,110,GP,'No',492,90)
b+=box(40,112,260,60,OKS,OK,'Likely odontogenic','diagnose with AAE terms',fs=14)
b+=box(420,112,280,60,GPS,GP,'Anesthetize the suspect tooth','Does the pain stop?',fs=14)
b+=arrow(500,172,430,214,OK,'Yes',448,196); b+=arrow(620,172,640,214,GP,'No',640,196)
b+=box(300,216,220,64,OKS,OK,'Odontogenic, maybe','referred: test neighbours',fs=13.5)
b+=box(530,216,180,64,GPS,GP,'Non-odontogenic?','do not treat the tooth',fs=13.5)
b+=f'<text x="20" y="312" font-size="13" fill="#3d4a4e">Non-dental causes: myofascial, neuropathic, sinus, cardiac (not relieved by anesthesia), headache.</text>'
L18=svg(720,324,b,'Decision flow for tooth pain: reproduce it, then use local anesthesia to separate dental from non-dental pain')

lessons+=[
{"id":"anatomy","title":"Canal anatomy and access","section":7,"minutes":6,
 "lead":"Expect more canals than you see: most maxillary first molars have an MB2, and most mesial roots have an isthmus.",
 "svg":L14,"caption":"Vertucci's types describe how canals split and join inside one root. Types II and IV are common in mandibular incisors and premolars.",
 "points":["About 95% of maxillary first molars had two mesiobuccal canals on sectioning (Kulild & Peters 1990). CBCT finds MB2 reliably (Blattner 2010).",
  "Krasner & Rankow's laws guide access: the chamber is central and concentric to the crown at the CEJ, and orifices sit at the junction of the floor and walls (Krasner & Rankow 2004).",
  "Isthmuses are common in the MB roots of maxillary molars and the mesial roots of mandibular molars, especially 3–5 mm from the apex (Weller 1995). This is why 3 mm root-end resections and preparations matter in surgery.",
  "The apical constriction lies about 0.5–0.7 mm from the major foramen (Kuttler 1955). Apex locators place the foramen within 0.5 mm in about 96% of canals (Shabahang 1996).",
  "Watch for variations that differ by ethnicity: radix entomolaris and C-shaped canals (Calberson 2007; Fan 2004), and dens invaginatus (Oehlers types, Hülsmann 1997).",
  "More than half of maxillary first molar mesiobuccal roots hold a second canal (Weine 1969)."],
 "table":{"head":["Tooth","What to look for","Cite"],"rows":[
  ["Maxillary first molar","MB2 in most teeth","Kulild & Peters 1990"],
  ["Mandibular first molar","Mesial isthmus; middle mesial canal; distolingual root in some groups","Weller 1995; Calberson 2007"],
  ["Mandibular incisors","Two canals (Vertucci type II or III) in a sizable share","Vertucci 1984"],
  ["Mandibular second molar","C-shaped canals, mostly in East Asian patients","Fan 2004"],
  ["Maxillary lateral incisor","Dens invaginatus","Hülsmann 1997"]]},
 "cites":["S06-043","S07-001","S07-005","S01-013","S07-003","S07-004","S07-002","S06-007","S07-006","S07-007","S07-032"]},
{"id":"restoration","title":"Obturation and restoration","section":6,"minutes":6,
 "lead":"The root filling and the coronal restoration both decide the outcome, and a crown on a posterior tooth is what keeps it in the mouth.",
 "svg":L15,"caption":"Quote Ray & Trope for coronal leakage, then add that later work (Gillen 2011) found both matter.",
 "points":["Schilder's warm vertical compaction aims to fill the canal and its irregularities in three dimensions (Schilder 1967).",
  "Fill to 0–2 mm short of the radiographic apex. Teeth with lesions healed best at that length, and less often when overfilled or more than 2 mm short (Sjögren 1990).",
  "Root-filled teeth without crowns were lost about six times more often than crowned ones (Aquilino & Caplan 2002). Most extractions in a 1.46-million-tooth study were teeth without crowns (Salehrabi & Rotstein 2004).",
  "A 1.5–2 mm circumferential ferrule improves fracture resistance (Juloski 2012). A post retains the core; it does not strengthen the root.",
  "Avoid heavy spreader force: forces above about 7 kg fractured roots in vitro (Holcomb 1987)."],
 "table":{"head":["Factor","Effect","Cite"],"rows":[
  ["Coronal seal","Strong effect on periapical health","Ray & Trope 1995; Gillen 2011"],
  ["Length of fill","0–2 mm short heals best","Sjögren 1990"],
  ["Crown on posterior tooth","About 6 times fewer losses","Aquilino & Caplan 2002"],
  ["Ferrule","1.5–2 mm improves fracture resistance","Juloski 2012"],
  ["Lateral compaction force","Excessive force can fracture roots","Holcomb 1987"]]},
 "cites":["S06-039","S06-015","S06-016","S09-022","S09-011","S06-017","S09-010","S06-018","S08-015"]},
{"id":"endoperio","title":"Endo-perio lesions and cracked teeth","section":4,"minutes":7,
 "lead":"A single narrow deep pocket on a root-filled or heavily restored tooth is a fracture until proven otherwise; on a tooth with a necrotic pulp it may be an endodontic lesion draining through the sulcus.",
 "svg":L16,"caption":"Name the fracture type, because each has its own treatment and prognosis.",
 "points":["Simon, Glick and Frank (1972) separate primary endodontic, primary periodontal and combined lesions. Pulp status is the key test.",
  "The 2017 World Workshop classifies endo-periodontal lesions by root damage (fracture, perforation, resorption) and periodontitis status (Herrera 2018).",
  "Report the periodontal findings on the standard scales: mobility on Miller's index (0–3) and furcation involvement on Glickman's classes (I–IV).",
  "A primary endodontic lesion usually heals with root canal treatment alone. Reassess the pocket before any periodontal treatment.",
  "Cracked tooth: sharp pain on biting and release, and to cold (Cameron 1964). Crown it; about 21% with reversible pulpitis still needed RCT within 6 months (Krell & Rivera 2007). After RCT, cracked teeth had about 84% survival at 5 years; probing over 3 mm and terminal abutments did worse (Leong 2020). Cuspal coverage matters with or without RCT: root-filled cracked teeth without a full crown had an 11.3-fold higher risk of extraction, and vital cracked teeth restored without cuspal coverage had more pulpal complications (RR 3.2) than crowned ones (Zhang 2024).",
  "Vertical root fracture: narrow pocket, sinus tract near the margin, J-shaped lesion, usually post-retained (Tamse 1999; Pitts & Natkin 1983). The root is hopeless (Tamse 2006)."],
 "table":{"head":["Type","Findings","Treatment"],"rows":[
  ["Craze line","Enamel only, no symptoms","None"],
  ["Fractured cusp","Pain on biting, cusp moves","Remove cusp, cuspal coverage"],
  ["Cracked tooth","Pain on biting and release, cold sensitive","Crown; RCT if irreversible pulpitis"],
  ["Split tooth","Segments separate, deep pocket","Extract, or remove the small segment"],
  ["Vertical root fracture","Narrow pocket, J-shaped lesion, sinus tract","Extraction or root resection"]]},
 "cites":["S09-024","S04-003","S04-004","S02-014","S02-015","S04-015","S09-015","S09-014","S02-016","S02-017","S09-021","S09-029","S02-019"]},
{"id":"regen","title":"Regenerative endodontics and apexification","section":6,"minutes":6,
 "lead":"For a necrotic immature tooth, regenerative endodontics can heal the lesion and may let the root keep growing; an MTA apical plug heals just as well but leaves a thin root.",
 "svg":L17,"caption":"Gentle disinfection protects the stem cells of the apical papilla, which the procedure depends on.",
 "points":["Revascularized teeth gained more root length and width than MTA or calcium hydroxide apexification, with high survival (Jeeruphan 2012).",
  "Use 1.5% NaOCl followed by 17% EDTA, which spares stem cells better than stronger hypochlorite (Martin 2014).",
  "Use an anesthetic without vasoconstrictor at the second visit so that bleeding can be induced (Petrino 2010).",
  "An MTA apical plug healed about 90% of cases (Mente 2013), and about 94% at 10 years (Pace 2014).",
  "Avoid long-term calcium hydroxide apexification: it weakens dentin and raises the risk of cervical root fracture (Andreasen 2002).",
  "Neither option is superior for healing: an umbrella review of 12 systematic reviews found comparable success, above 85%, for regeneration and apexification, with regeneration better for root thickening and lengthening on weak evidence (Tewari 2025).",
  "Healing after regeneration exceeded 81% whatever the pre-operative factor, but root development failed more often after trauma (RR 3.59), in incisors (RR 1.90) and with an apical lesion (RR 2.55) (Vitali 2025)."],
 "table":{"head":["Option","Pros","Cons"],"rows":[
  ["Regenerative endodontics","Root may lengthen and thicken; possible vitality","Less predictable root growth; discolouration; more visits"],
  ["MTA apical plug","Predictable healing; 1–2 visits","No further root development; thin walls stay weak"],
  ["Calcium hydroxide apexification","Historic option","Many visits over months; weakens dentin"]]},
 "tablenote":"Goals of regenerative treatment: primary, healing of the lesion; secondary, thicker and longer root; tertiary, a positive response to pulp testing.",
 "cites":["S06-044","S06-025","S06-026","S06-027","S06-024","S09-020","S07-022","S02-007","S06-047","S09-028"]},
{"id":"anesthesia","title":"Anesthesia and diagnosing pain","section":2,"minutes":6,
 "lead":"First prove the pain comes from a tooth. Then expect the block to fail in a hot tooth and have a supplemental plan ready.",
 "svg":L18,"caption":"An anesthetic test that does not relieve the pain points away from the tooth.",
 "points":["Pulpal pain often refers, most often to an adjacent tooth, and more so as pain intensity rises (Falace 1996).",
  "Myofascial trigger points, most often in the masseter, refer pain to the teeth (Wright 2000). About 5% of teeth have persistent pain 6 months after endodontic treatment, about half of it non-odontogenic (Nixdorf 2010).",
  "Cardiac ischemia can present as jaw or tooth pain that local anesthesia does not relieve (Kreiner 2007).",
  "An inflamed pulp is hyperalgesic: inflammation makes nerve fibres containing CGRP and substance P sprout, which enlarges the nociceptive field (Byers 1990).",
  "The IANB fails often in irreversible pulpitis (Reader, Nusstein & Drum). Articaine buccal infiltration was the most successful supplement at about 84% (Kanaa 2012). Pre-op ibuprofen and nitrous oxide raise success, and so does a pre-operative systemic corticosteroid (Alajlan 2024). A supplemental injection improves success whether you give it after the block fails or together with the block (Rujirawan 2025).",
  "Nerve injury after blocks was over-represented with 4% articaine (Hillerup & Jensen 2006). Prilocaine and benzocaine can cause methemoglobinemia (Haas 2002)."],
 "table":{"head":["Problem","What to do","Cite"],"rows":[
  ["Block fails in irreversible pulpitis","Articaine buccal infiltration, then intraosseous or PDL","Kanaa 2012"],
  ["Anxious patient, hot tooth","Pre-op ibuprofen; consider nitrous oxide","Parirokh 2010; Stanley 2012"],
  ["Pain not localized","Test neighbours, both arches; anesthetic testing","Falace 1996"],
  ["Pain reproduced from a muscle","Treat as myofascial; refer; no dental treatment","Wright 2000"],
  ["Jaw pain with exertion","Consider cardiac origin; refer urgently","Kreiner 2007"]]},
 "cites":["S02-011","S04-010","S04-009","S03-013","S07-008","S07-009","S07-010","S07-011","S07-012","S03-015","S05-015","S07-030","S07-031"]}
]

# 19 PAI scale + reading rules
b=''
b+=f'<text x="20" y="26" font-size="15" font-weight="700" fill="{OK}">Periapical Index (Ørstavik 1986): score against reference films</text>'
pai=[('1','Normal','intact|lamina dura'),('2','Small changes','bone structure|altered'),('3','Changes with','some mineral|loss'),('4','Periodontitis','well-defined|radiolucency'),('5','Severe','with exacerbating|features')]
for i,(n,a,sub) in enumerate(pai):
    x=20+i*138; fill=[GR,GR,GPS,GPS,GPS][i]
    b+=f'<rect x="{x}" y="40" width="128" height="120" rx="10" fill="{fill}" stroke="{LN}" stroke-width="1.5"/>'
    b+=f'<text x="{x+64}" y="76" text-anchor="middle" font-size="28" font-weight="700" fill="{GP if i>=2 else OK}">{n}</text>'
    b+=f'<text x="{x+64}" y="102" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">{a}</text>'
    for j,l in enumerate(sub.split('|')): b+=f'<text x="{x+64}" y="{122+j*16}" text-anchor="middle" font-size="13" fill="#3d4a4e">{l}</text>'
b+=f'<text x="20" y="196" font-size="15" font-weight="700" fill="{GP}">Why films miss things</text>'
tips=[('Cancellous bone hides lesions','visible only once the cortex|is eroded (Bender &amp; Seltzer)'),('One angle is not enough','two angulations improve|reading (Brynolf)'),('Fractures need a parallel beam','within a few degrees|of the plane (Rud &amp; Omnell)'),('Readers disagree','under half agreement between|examiners (Goldman)')]
for i,(a,sub) in enumerate(tips):
    x=20+(i%2)*345; y=210+(i//2)*72
    b+=box(x,y,335,62,OKS if i%2==0 else GR,LN,a,sub,fs=14)
L19=svg(720,360,b,'Periapical Index scores 1 to 5, and four reasons periapical films miss lesions or fractures')

# 20 Healing timeline
b=''
b+=f'<line x1="40" y1="90" x2="690" y2="90" stroke="#5b676b" stroke-width="3"/>'
for x,t,sub in [(60,'Treatment','baseline film'),(230,'6 months','early check'),(420,'1 year','minimum review (ESE)'),(640,'4 years','last call on healing')]:
    b+=f'<circle cx="{x}" cy="90" r="9" fill="{GP}"/><text x="{x}" y="64" text-anchor="middle" font-size="15" font-weight="700" fill="#14181a">{t}</text><text x="{x}" y="118" text-anchor="middle" font-size="13" fill="#3d4a4e">{sub}</text>'
b+=f'<text x="20" y="160" font-size="15" font-weight="700" fill="{OK}">Outcome terms (Friedman &amp; Mor 2004)</text>'
oc=[('Healed','normal clinical|and radiographic',OKS,OK),('Healing','lesion smaller,|no symptoms',OKS,OK),('Disease','new, larger, or same|lesion at 4 years',GPS,GP),('Functional','retained and|symptom-free',GR,LN)]
for i,(a,sub,f,st) in enumerate(oc):
    b+=box(20+i*172,174,162,76,f,st,a,sub,fs=15)
b+=f'<text x="360" y="284" text-anchor="middle" font-size="13" fill="#5b676b">CBCT shows more persistent lesions than periapicals do.</text>'
L20=svg(720,300,b,'Follow-up timeline from treatment to 4 years, and the four outcome terms healed, healing, disease and functional')

# 21 Pulp test accuracy bars
b=''
b+=f'<text x="20" y="26" font-size="15" font-weight="700" fill="{OK}">Overall accuracy of sensibility tests (Petersson 1999)</text>'
for i,(t,v) in enumerate([('Cold',86),('EPT',81),('Heat',71)]):
    y=44+i*48; w=v*5
    b+=f'<text x="20" y="{y+24}" font-size="15" font-weight="700" fill="#14181a">{t}</text><rect x="80" y="{y}" width="{w}" height="34" rx="6" fill="{OK if i==0 else OKS}" stroke="{OK}"/><text x="{80+w+8}" y="{y+23}" font-size="15" font-weight="700" fill="{OK}">{v}%</text>'
b+=f'<text x="20" y="214" font-size="15" font-weight="700" fill="{GP}">When a test can mislead</text>'
for i,(a,sub) in enumerate([('Immature teeth','EPT unreliable;|cold is better (Fuss)'),('Recent trauma','no response, still vital|(Bhaskar &amp; Rappaport)'),('Ibuprofen taken','blunts cold and|percussion (Read)'),('Calcified canal','weak or no response|(Robertson)')]):
    b+=box(20+i*172,228,162,70,GPS,GP,a,sub,fs=14)
L21=svg(720,312,b,'Cold 86 percent, EPT 81 and heat 71 percent accurate; four situations where pulp tests mislead')

lessons+=[
{"id":"radiographs","title":"Reading periapical radiographs","section":1,"minutes":6,
 "lead":"Take at least two angles, read them against a fixed scale, and remember what a periapical film cannot show.",
 "svg":L19,"caption":"PAI makes your readings repeatable; the second row explains most missed diagnoses.",
 "points":["A lesion confined to cancellous bone is often invisible; it shows once it erodes the cortex or the cortical-cancellous junction (Bender & Seltzer 1961).",
  "Reading more than one film, at different angles, improves interpretation (Brynolf 1967). Use the buccal object (SLOB) rule to place canals and lesions.",
  "Examiners agreed with each other on the same films less than half the time, and with themselves about three-quarters of the time (Goldman 1974). A reference scale such as the PAI helps (Ørstavik 1986).",
  "A root fracture shows only when the beam runs within a few degrees of the fracture plane (Rud & Omnell 1970), so a normal film does not rule one out.",
  "Periapicals missed about a third of lesions in posterior maxillary teeth compared with CBCT (Low 2008). Digital films match film quality at a lower dose (Soh 1993).",
  "What shows on a film is cortical bone loss: the radiograph understates the true size of a lesion and its look changes with angulation (Bender 1982)."],
 "table":{"head":["Question","2D film enough?","Cite"],"rows":[
  ["Routine diagnosis","Yes: two periapicals plus a bitewing","Brynolf 1967"],
  ["Lesion suspected but not seen","Often not: consider limited CBCT","Bender & Seltzer 1961; Low 2008"],
  ["Suspected vertical fracture","Often not: CBCT axial slices help","Rud & Omnell 1970; Hassan 2009"],
  ["Scoring healing over time","Yes, with the PAI","Ørstavik 1986"],
  ["Scoring on CBCT","Use CBCT-PAI","Estrela 2008"]]},
 "tablenote":"Say the angles you took and what each showed: examiners want a systematic read, not just the answer.",
 "cites":["S01-001","S01-002","S01-003","S01-004","S01-005","S01-012","S01-008","S01-015","S01-011","S01-017"]},
{"id":"healing","title":"Judging healing after treatment","section":10,"minutes":6,
 "lead":"Review at 1 year at least, and keep following an incompletely healed lesion for up to 4 years before calling it disease.",
 "svg":L20,"caption":"Use healed, healing, disease and functional rather than success and failure.",
 "points":["Most healing shows by 1 year, but some lesions took up to 4 years (Ørstavik 1996; Murphy 1991).",
  "Strindberg's criteria (1956) set the classic standard; the ESE (2006) asks for review at least at 1 year and up to 4 years if healing is incomplete.",
  "Friedman & Mor (2004) replaced success and failure with healed, healing, disease and functional.",
  "Normal-looking radiographs can hide histologic inflammation (Brynolf 1967), though cadaver work found closer agreement (Green 1997).",
  "On CBCT fewer teeth look healed than on periapicals (van der Borden 2013; Patel 2012). After surgery, use Rud and Molven's complete, incomplete (scar), uncertain and unsatisfactory.",
  "A persisting lesion after surgery is not always disease: on re-operation 42% were scar with no inflammation, yet CBCT called them all non-healed (Kruse 2017)."],
 "table":{"head":["Situation","Review","Cite"],"rows":[
  ["Routine RCT","1 year; up to 4 years if healing incomplete","ESE 2006; Ørstavik 1996"],
  ["Apical surgery","1 year with Rud/Molven criteria","Rud 1972; Rubinstein & Kim 1999"],
  ["Trauma","Injury-specific schedule, often to 5 years","IADT 2020; AAE 2026"],
  ["Persistent lesion at 4 years","Classify as disease; retreat or surgery","Strindberg 1956; Friedman & Mor 2004"]]},
 "cites":["S10-001","S10-002","S10-003","S10-004","S10-005","S10-006","S10-007","S10-008","S10-009","S10-010","S10-011","S10-013","S10-014","S01-014"]},
{"id":"pulptests","title":"Pulp testing and its limits","section":2,"minutes":5,
 "lead":"Cold is the single most accurate sensibility test, but no test reads histology: combine tests, compare with controls and know when they mislead.",
 "svg":L21,"caption":"A negative cold or EPT result is a more reliable sign of necrosis than a positive result is of health.",
 "points":["Cold was about 86% accurate, EPT 81% and heat 71% (Petersson 1999). Refrigerant spray works better than ice (Jones 2002). Spray it onto a large #2 cotton pellet: in a lab test it cooled the tooth more than a smaller pellet, a cotton swab or a cotton roll (Jones 1999).",
  "Laser Doppler and pulse oximetry measure blood flow and were the most accurate tests in a meta-analysis, but are rarely used clinically (Mainkar & Kim 2018; Gazelius 1986).",
  "Clinical diagnosis matched histology in about 96% of normal or reversible cases and 84% of irreversible pulpitis (Ricucci 2014), better than the older view (Seltzer 1963).",
  "Immature teeth often do not respond to EPT (Fuss 1986). Traumatized teeth may not respond while still vital; start RCT only with a periapical radiolucency, sinus tract or abscess (Bhaskar & Rappaport 1973).",
  "Ask what the patient took, and know both sides. Ibuprofen before the exam masked responses in vital teeth with pulpitis: palpation in 40%, percussion in 25% and cold in 25% (Read 2014). Acetaminophen 1000 mg with hydrocodone 10 mg did not change cold responses over 60 minutes in irreversible pulpitis (Fowler 2014, Reader's group at Ohio State)."],
 "table":{"head":["Test","Measures","Watch out for"],"rows":[
  ["Cold (refrigerant)","Nerve response (A-delta)","Calcified or immature teeth"],
  ["EPT","Nerve response (A-delta)","Immature teeth; full crowns"],
  ["Heat","Nerve response (C fibres too)","Least accurate; use to reproduce heat pain"],
  ["Laser Doppler / pulse oximetry","Blood flow","Availability; trauma cases benefit most"]]},
 "cites":["S02-001","S02-002","S02-003","S02-004","S02-005","S02-006","S02-007","S02-008","S02-009","S02-010","S02-012","S02-013","S02-020","S02-021"]}]

# 22 Retreatment decision flow
b=''
b+=box(20,12,380,52,GR,LN,'Root-filled tooth with a periapical lesion','first rule out fracture and non-dental pain',fs=15)
b+=arrow(210,64,210,90)
b+=box(20,92,380,52,OKS,OK,'Is it disease?','symptoms, or lesion new, larger or unchanged at 4 years',tc=OK)
b+=arrow(400,118,478,118,OK,'No',428,110)
b+=box(480,92,300,52,GR,LN,'Monitor','smaller lesion, no symptoms: healing')
b+=arrow(210,144,210,170,OK,'Yes',220,162)
b+=box(20,172,380,52,OKS,OK,'Restorable, with no vertical root fracture?','ferrule, periodontal support, no narrow deep pocket',tc=OK)
b+=arrow(400,198,478,198,GP,'No',428,190)
b+=box(480,172,300,52,GPS,GP,'Extract','then implant or bridge')
b+=arrow(210,224,210,250,OK,'Yes',220,242)
b+=box(20,252,380,52,OKS,OK,'Cause in the canal and reachable from the crown?','poor root filling, missed canal, leaking restoration',tc=OK)
b+=arrow(400,278,478,278,OK,'Yes',426,270)
b+=box(480,252,300,52,OKS,OK,'Nonsurgical retreatment','82% healed (de Chevigny 2008)')
b+=arrow(210,304,210,330,GP,'No',220,322)
b+=box(20,332,380,52,FILM,FILM,'Apical microsurgery','about 94% success (Setzer 2010)',tc=BONE)
b+=arrow(400,358,478,358,'#5b676b')
b+=box(480,332,300,52,GR,LN,'Surgery not feasible?','intentional replantation (Torabinejad 2015)')
L22=svg(800,396,b,'Decision flow for a root-filled tooth with a lesion: monitor if healing, extract if unrestorable or fractured, retreat if the cause is in the canal and reachable, otherwise microsurgery')

# 23 Restorability: ferrule schematic + checklist
DEN='#f4e6c8'
b=''
b+=f'<rect x="40" y="215" width="220" height="155" fill="{BONE}" stroke="{LN}"/>'
b+=f'<rect x="40" y="193" width="220" height="22" fill="{GPS}" stroke="{LN}"/>'
b+=f'<path d="M112 190 L122 340 Q150 366 178 340 L188 190 Z" fill="{DEN}" stroke="#8a9a9e" stroke-width="2"/>'
b+=f'<path d="M104 190 L98 120 Q100 64 150 62 Q200 64 202 120 L196 190 Z" fill="#dfe5e8" stroke="#5b676b" stroke-width="2"/>'
b+=f'<path d="M112 190 L118 160 L182 160 L188 190 Z" fill="{DEN}" stroke="#8a9a9e" stroke-width="1.5"/>'
b+=f'<path d="M118 160 L124 98 L176 98 L182 160 Z" fill="{OKS}" stroke="{OK}" stroke-width="1.5"/>'
b+=f'<rect x="146" y="290" width="8" height="52" fill="{GP}"/>'
b+=f'<rect x="144" y="112" width="12" height="178" fill="#8a9a9e"/>'
b+=f'<line x1="206" y1="160" x2="246" y2="160" stroke="{GP}" stroke-width="1.5"/><line x1="206" y1="190" x2="246" y2="190" stroke="{GP}" stroke-width="1.5"/><line x1="238" y1="162" x2="238" y2="188" stroke="{GP}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>'
b+=f'<text x="272" y="170" font-size="15" font-weight="700" fill="{GP}">Ferrule 1.5–2 mm</text><text x="272" y="187" font-size="13" fill="#3d4a4e">sound dentine, all round</text>'
def lab(x1,y1,y,t,sub=''):
    s=f'<line x1="{x1}" y1="{y1}" x2="266" y2="{y}" stroke="#5b676b" stroke-width="1.2"/><text x="272" y="{y+5}" font-size="14" font-weight="700" fill="#14181a">{t}</text>'
    if sub: s+=f'<text x="272" y="{y+21}" font-size="13" fill="#3d4a4e">{sub}</text>'
    return s
b+=lab(198,84,78,'Crown','cuspal coverage')
b+=lab(172,128,124,'Core')
b+=lab(156,250,244,'Post','retains the core only')
b+=lab(154,318,312,'Root filling')
b+=f'<text x="46" y="209" font-size="13" fill="#5b676b">gingiva</text><text x="46" y="234" font-size="13" fill="#5b676b">bone</text>'
b+=f'<text x="456" y="30" font-size="15" font-weight="700" fill="{OK}">Is the tooth restorable? Ask before access</text>'
chk=[('Sound dentine above the margin?','1.5–2 mm ferrule (Juloski 2012)',OKS,OK),('No ferrule?','crown lengthening or extrusion, or extract',GPS,GP),('Crack or vertical root fracture?','VRF: extraction or root resection (Tamse 2006)',GPS,GP),('Definitive restoration planned?','cuspal coverage, placed promptly',OKS,OK)]
for i,(a,s,f,st) in enumerate(chk):
    y=46+i*80
    b+=box(456,y,326,62,f,st,a,s)
    b+=f'<circle cx="456" cy="{y+31}" r="13" fill="#fff" stroke="{st}" stroke-width="1.5"/><text x="456" y="{y+36}" text-anchor="middle" font-size="14" font-weight="700" fill="{st}">{i+1}</text>'
L23=svg(800,380,b,'Section of a restored root-filled tooth showing crown, core, post, root filling and a 1.5 to 2 mm ferrule of sound dentine, with four restorability questions')

lessons+=[
{"id":"retreat","title":"Retreatment or surgery: how to decide","section":9,"minutes":7,
 "lead":"When a root-filled tooth still has disease, the choice between monitoring, retreatment, microsurgery and extraction follows from three questions: is it really disease, is the tooth restorable, and can the cause be reached through the crown.",
 "svg":L22,"caption":"Work down the left side. Each answer on the right has a number and a citation you can quote.",
 "points":["Confirm the diagnosis first. Persistent lesions come mainly from infection left inside the canal; extraradicular infection, true cysts and foreign body reactions are less common causes (Nair 2006). About 5% of teeth have persistent pain 6 months or more after treatment, and roughly half of that is non-odontogenic (Nixdorf 2010).",
  "Not every lesion needs treatment yet. Most healing shows by 1 year, but some lesions took up to 4 years (Ørstavik 1996). A smaller lesion without symptoms is healing, not disease (Friedman & Mor 2004), so monitor it.",
  "Look for a vertical root fracture before planning anything: a narrow isolated pocket, a sinus tract near the gingival margin and a J-shaped or halo radiolucency, mostly in post-retained teeth (Tamse 1999). The root is then hopeless, and treatment is extraction or root resection (Tamse 2006).",
  "Choose nonsurgical retreatment when the cause is inside the canal and you can reach it. It healed 82% and left 94% functional, and teeth with poor initial root fillings did better than well-filled ones because the cause was correctable (de Chevigny 2008). Ng 2011 found about 80% (strict) to 86% (loose) success.",
  "Choose surgery when the root filling is already good, when coronal access is not practical, or when retreatment has already failed: a second retreatment succeeded in only about 47% (Allen 1989). Microsurgery succeeds in about 94% compared with 59% for traditional root-end surgery (Setzer 2010). The Toronto surgery cohort healed 74% with 94% functional (Barone 2010). A periodontal component lowers the odds: a combined endodontic-periodontal lesion carried 8.6 times the risk of failure after microsurgery (Zhang 2023).",
  "Extraction is the answer for an unrestorable or fractured tooth, not for a treatable one. Restored root-filled teeth and single implants had similar survival, about 97% at 6 or more years (Torabinejad 2007), and an earlier review found them equivalent (Iqbal & Kim 2007). When surgery is not feasible, intentional replantation had about 88% survival (Torabinejad 2015)."],
 "table":{"head":["Option","Choose it when","Outcome to quote","Cite"],"rows":[
  ["Monitor","No symptoms and the lesion is smaller","Healing can take up to 4 years","Ørstavik 1996"],
  ["Nonsurgical retreatment","Poor root filling; cause reachable through the crown","82% healed, 94% functional","de Chevigny 2008"],
  ["Second retreatment","A retreatment has already failed","About 47% success, so consider surgery","Allen 1989"],
  ["Apical microsurgery","Good root filling, or coronal access not practical","About 94% success (traditional surgery 59%)","Setzer 2010"],
  ["Intentional replantation","Surgery is not feasible and the alternative is extraction","About 88% survival","Torabinejad 2015"],
  ["Extraction, then implant","Unrestorable tooth or vertical root fracture","Implant and restored root-filled tooth both about 97% at 6+ years","Torabinejad 2007; Tamse 2006"]]},
 "tablenote":"Say which criteria a number uses: healed and functional (Toronto), strict and loose (Ng), or survival (implant comparisons).",
 "cites":["S05-007","S04-009","S10-001","S10-003","S02-016","S09-021","S09-005","S09-002","S09-023","S09-008","S09-006","S09-025","S09-012","S06-034","S09-031"]},
{"id":"restorability","title":"Restorability, ferrule and the coronal seal","section":6,"minutes":6,
 "lead":"Decide whether the tooth can be restored before you open it. A root filling in a tooth with no ferrule, a crack through the root or no plan for a crown will not keep that tooth in the mouth.",
 "svg":L23,"caption":"The ferrule is the band of sound dentine that the crown grips above its margin. The post only holds the core.",
 "points":["Assess restorability before access: remove the old restoration and caries, then see how much sound dentine is left, where the margin will sit and whether there is a crack.",
  "A 1.5–2 mm circumferential ferrule improves the fracture resistance of restored root-filled teeth (Juloski 2012). If the ferrule is missing, crown lengthening or orthodontic extrusion can expose sound tooth structure, but each has a cost in support or time. If neither is realistic, say the tooth is unrestorable.",
  "Place a post only when the core needs it for retention; it does not strengthen the root. The typical signs of vertical root fracture were found mostly in post-retained teeth (Tamse 1999), and a confirmed fracture means extraction or root resection (Tamse 2006).",
  "The coronal seal is part of the endodontic treatment. Restoration quality influenced periapical health more than root filling quality in one radiographic survey (Ray & Trope 1995), a meta-analysis found both matter and the best results come when both are good (Gillen 2011), and the coronal restoration was a key factor for success in a prospective study (Ng 2011). Place the definitive restoration promptly; a temporary filling is not a long-term seal.",
  "Restoration decides survival. Four-year survival after root canal treatment was about 95%, and loss was linked to cracks, missing proximal contacts and lack of a crown (Ng 2011). Teeth without crowns were lost about six times more often (Aquilino & Caplan 2002), and most extractions among 1.46 million root-filled teeth were uncrowned teeth (Salehrabi & Rotstein 2004). Pooled survival of root-filled posterior teeth was 91% at 4–7 years and 87% at 8–20 years, with remaining coronal structure and ferrule among the deciding tooth factors (Patel 2024).",
  "Cracks change the prognosis you quote: root-filled cracked teeth had 84% survival at 5 years, possibly worse with probing depth over 3 mm or as a terminal abutment (Leong 2020). If the tooth is not restorable, an implant is a sound alternative, with survival similar to a restored root-filled tooth (Torabinejad 2007)."],
 "table":{"head":["Finding","Decision","Cite"],"rows":[
  ["1.5–2 mm of sound dentine all round","Restorable: the crown will have a ferrule","Juloski 2012"],
  ["Ferrule short or absent","Gain it by crown lengthening or extrusion, or do not keep the tooth","Juloski 2012"],
  ["Core has too little retention","Post to retain the core only; do not expect it to strengthen the root","Tamse 1999"],
  ["Posterior tooth after root filling","Cuspal coverage: uncrowned teeth were lost about six times more often","Aquilino & Caplan 2002"],
  ["Temporary or leaking restoration","Restore definitively and promptly; the coronal seal affects periapical health","Ray & Trope 1995; Gillen 2011"],
  ["Crack with probing over 3 mm, or terminal abutment","Guarded: survival possibly lower than the 84% at 5 years","Leong 2020"],
  ["Cracked root-filled tooth","Full crown: without one the risk of extraction was 11.3-fold higher","Zhang 2024"],
  ["Confirmed vertical root fracture","Extraction or root resection","Tamse 2006"],
  ["Unrestorable tooth","Extract; implant survival is similar to a restored root-filled tooth","Torabinejad 2007"]]},
 "tablenote":"For the root filling itself, see Obturation and restoration. This lesson is about whether the tooth is worth filling and what goes on top.",
 "cites":["S06-018","S02-016","S09-021","S06-016","S09-022","S09-001","S09-003","S06-017","S09-010","S09-024","S09-025","S09-029","S09-030"]}]


# 24 Intentional replantation: five steps on a timeline + autotransplantation box
b=''
b+=f'<text x="20" y="28" font-size="15" font-weight="700" fill="{OK}">Intentional replantation: keep the root alive outside the mouth</text>'
steps=[('Extract','forceps on the crown|no elevator on the root'),('Keep moist','saline gauze or HBSS|hold by the crown'),('Resect 3 mm','ultrasonic prep|root-end filling'),('Replant','press home|check the occlusion'),('Splint if mobile','flexible, short|review at 2 weeks')]
for i,(a,sub) in enumerate(steps):
    x=20+i*156
    b+=box(x,48,140,84,OKS if i!=2 else GPS,OK if i!=2 else GP,a,sub,tc='#14181a',fs=15)
    if i<4: b+=arrow(x+140,90,x+154,90)
b+=f'<rect x="20" y="150" width="764" height="12" rx="6" fill="{GR}" stroke="{LN}"/><rect x="176" y="150" width="312" height="12" rx="6" fill="{GP}" opacity=".85"/>'
b+=f'<text x="332" y="184" text-anchor="middle" font-size="14" font-weight="700" fill="{GP}">Extraoral time: as short as you can make it</text>'
b+=f'<text x="332" y="202" text-anchor="middle" font-size="13" fill="#3d4a4e">dry time over 60 minutes predicts replacement resorption (Andreasen 1995)</text>'
b+=box(20,226,370,108,GR,LN,'Intentional replantation','same tooth, back in its own socket|when surgery is not feasible|about 88% survival (Torabinejad 2015)')
b+=box(414,226,370,108,BONE,'#8a9a9e','Autotransplantation','a donor tooth (often a premolar) moved|to a new site, best before the root is complete|about 96% survival at 10 years (Rohof 2018)')
L24=svg(800,350,b,'Five steps of intentional replantation on a timeline, with the extraoral period marked, and two boxes comparing intentional replantation with autotransplantation')

# 25 Emergencies: diagnosis-led triage
b=''
b+=box(250,10,300,50,GR,LN,'Emergency visit','diagnose before you treat',fs=16)
cols=[('Irreversible pulpitis','lingering cold pain',OKS,OK,'Pulpotomy or pulpectomy','no antibiotic (Nagle 2000)'),
      ('Symptomatic apical|periodontitis','pain on biting',OKS,OK,'Clean and shape|the canals','analgesics, no antibiotic'),
      ('Localized abscess','fluctuant, no fever',GPS,GP,'Drain: through the tooth|or incise','no antibiotic (Fouad 1996)'),
      ('Spreading infection','fever, trismus, cellulitis',GPS,GP,'Drain plus antibiotics','amoxicillin first line;|refer if airway at risk')]
for i,(a,s1,f,st,t,s2) in enumerate(cols):
    x=12+i*196
    b+=arrow(400,60,x+90,98)
    b+=box(x,100,180,70,f,st,a,s1,fs=14)
    b+=arrow(x+90,170,x+90,194)
    b+=box(x,196,180,78,'#fff',st,t,s2,fs=14)
b+=box(12,296,768,52,BONE,'#8a9a9e','Afterwards for everyone: ibuprofen 600 mg + acetaminophen 1000 mg; most pain is minimal by day 7','flare-ups about 3–8%: more with pre-operative pain or swelling, necrosis with a lesion, retreatment',fs=14)
L25=svg(792,360,b,'Emergency triage: four diagnoses across the top, each with its treatment below; a bar at the bottom gives analgesia and flare-up rates for all')

lessons+=[
{"id":"replant","title":"Intentional replantation and autotransplantation","section":6,"minutes":6,
 "lead":"When surgery cannot reach the problem, the tooth can come to you. Both procedures depend on one thing: keeping the periodontal ligament on the root alive while the tooth is out of the mouth.",
 "svg":L24,"caption":"The red stretch is the time the PDL spends outside the socket. Everything you do there should be quick and wet.",
 "points":["Intentional replantation is extracting a root-filled tooth, treating the root end outside the mouth and putting it back. Offer it when the apex cannot be reached surgically (lower second molars, roots near the inferior alveolar canal or the sinus), when retreatment has already failed, or when the patient cannot tolerate surgery. A systematic review found about 88% survival (Torabinejad 2015).",
  "Protect the PDL. Use forceps on the crown only, never an elevator on the root surface, and keep the root wet. PDL healing after replantation depends on extra-alveolar dry time and the storage medium, and dry time over 60 minutes predicts replacement resorption (Andreasen 1995).",
  "Outside the mouth, treat the root end as you would in microsurgery: remove 3 mm, which takes away about 98% of apical ramifications and 93% of lateral canals (Kim & Kratchman 2006), prepare the root end and fill it with a calcium silicate cement, then replant. Splint only if the tooth is mobile.",
  "Autotransplantation moves a donor tooth to a new site, often a premolar to replace a lost tooth in a growing patient. For teeth transplanted before root formation is complete, a meta-analysis of 32 studies found 97.8% survival at 5 years and 96.3% at 10 years (Rohof 2018).",
  "Resorption is the main risk. In 370 autotransplanted premolars, 52 developed root resorption, mostly found within 6 months; it was related to the stage of root development and eruption at transplantation, and the authors traced it to PDL injury (Andreasen 1990). Yearly complication rates in the meta-analysis were about 2% ankylosis, 3% resorption and 3% pulp necrosis (Rohof 2018).",
  "Know how each kind of resorption shows itself. Inflammatory resorption appears within weeks to months; replacement resorption is often found clinically, by a high metallic percussion tone, before it shows on a film (Andreasen 1995). In replanted teeth with a closed apex, removing the pulp and placing calcium hydroxide within 1–2 weeks prevented inflammatory resorption in dogs (Trope 1992); the IADT avulsion guideline also says to start root canal treatment in mature replanted teeth within 2 weeks (IADT 2020)."],
 "table":{"head":["Question","Answer to give","Cite"],"rows":[
  ["When intentional replantation?","Surgery not feasible or too risky, and the alternative is extraction","Torabinejad 2015"],
  ["What decides PDL healing?","Extra-alveolar dry time and storage medium; over 60 minutes dry predicts replacement resorption","Andreasen 1995"],
  ["How much root to resect?","3 mm removes about 98% of apical ramifications","Kim & Kratchman 2006"],
  ["Prognosis of intentional replantation?","About 88% survival","Torabinejad 2015"],
  ["Prognosis of autotransplantation (incomplete root)?","97.8% at 5 years, 96.3% at 10 years","Rohof 2018"],
  ["Why do transplants resorb?","PDL injury; related to root development and eruption stage","Andreasen 1990"],
  ["How do you spot ankylosis early?","High metallic percussion tone, no mobility","Andreasen 1995"]]},
 "tablenote":"Survival is not the same as success. Say which one your number measures.",
 "cites":["S06-034","S09-018","S06-028","S09-034","S07-033","S10-012","S06-033","S06-032"]},
{"id":"emergencies","title":"Emergencies: swelling, flare-ups and antibiotics","section":8,"minutes":6,
 "lead":"An emergency visit is still a diagnosis. Name the pulp and apical diagnosis, remove or drain the source, and keep antibiotics for spreading or systemic infection.",
 "svg":L25,"caption":"Antibiotics appear only in the last column. In the others, the treatment is the procedure.",
 "points":["Make the AAE pulp and apical diagnosis first (AAE 2009). The emergency treatment follows from it, and the examiner will ask you to justify it with the diagnosis, not with the patient's pain level.",
  "Irreversible pulpitis is treated by removing inflamed pulp. Penicillin did not reduce pain in untreated irreversible pulpitis (Nagle 2000). A full pulpotomy matched root canal treatment at 1 year and gave less pain on day 1 (Taha 2023).",
  "A localized abscess needs drainage, through the tooth or by incision. Penicillin added nothing to drainage and debridement (Fouad 1996), and the ADA 2019 guideline advises against antibiotics for pulpitis, apical periodontitis or a localized abscess (Lockhart 2019; ESE: Segura-Egea 2018).",
  "Spreading infection with fever, malaise, trismus or rapidly increasing swelling needs drainage plus antibiotics. The AAE 2017 guidance puts amoxicillin first, adding clavulanate if there is no improvement. For penicillin allergy, the ADA 2019 guideline's chairside guide lists cephalexin when there is no history of anaphylaxis, angioedema or hives, otherwise azithromycin or clindamycin (Lockhart 2019). Amoxicillin-clavulanate and clindamycin covered nearly all abscess isolates (Baumgartner & Xia 2003). Difficulty breathing or swallowing, or swelling near the eye or floor of the mouth, means same-day hospital referral.",
  "Flare-ups are uncommon: about 3% in one study (Walton & Fouad 1992) and about 8% pooled across studies (Tsesis 2008). Risk is higher with pre-operative pain or swelling, necrotic teeth with lesions, female patients, allergies and retreatment (Walton & Fouad 1992; Torabinejad 1988). Single and multiple visits gave no meaningful difference in flare-ups or pain (Sathorn 2008).",
  "Prepare the patient for pain after treatment: about 40% report some, rarely severe (Ng 2004), and it falls to minimal levels by 7 days (Pak & White 2011). Use ibuprofen 600 mg with acetaminophen 1000 mg (Menhinick 2004), with opioids only when non-opioids fail or are contraindicated (ADA 2024).",
  "If sudden severe pain and swelling start during irrigation, think of a sodium hypochlorite accident: supportive care, analgesics, cold then warm compresses, and antibiotics only if infection is likely (Hülsmann & Hahn 2000)."],
 "table":{"head":["Presentation","Emergency treatment","Antibiotic?","Cite"],"rows":[
  ["Symptomatic irreversible pulpitis","Pulpotomy or pulpectomy","No","Nagle 2000; Taha 2023"],
  ["Symptomatic apical periodontitis","Clean the canals, analgesics","No","Lockhart 2019"],
  ["Localized acute apical abscess","Drain through the tooth or incise","No","Fouad 1996"],
  ["Spreading infection or systemic signs","Drain plus antibiotics; refer if airway at risk","Yes: amoxicillin first","AAE 2017"],
  ["Flare-up between visits","Reassess, drain if swollen, analgesics","Only if spreading","Walton & Fouad 1992"],
  ["Swelling during irrigation","Supportive care, compresses, analgesics","Only if infection risk","Hülsmann & Hahn 2000"]]},
 "tablenote":"Antibiotic prophylaxis for heart conditions is a different question: see Medical history.",
 "cites":["S04-001","S07-018","S06-045","S07-017","S07-016","S07-028","S07-029","S07-019","S08-001","S08-002","S08-003","S08-005","S08-004","S08-019","S07-014","S07-027","S08-012"]}]

# 26 Pulp biology: depth ruler from enamel to pulp, with the 0.5 mm zone
DEN2='#f4e6c8';PULP='#f6c9c4'
b=f'<text x="20" y="26" font-size="14" font-weight="700" fill="#14181a">How deep is the insult? The last half millimetre matters most</text>'
b+=f'<rect x="20" y="44" width="120" height="70" fill="#fbfbf7" stroke="#8a9a9e"/><text x="80" y="84" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">Enamel</text>'
b+=f'<rect x="140" y="44" width="460" height="70" fill="{DEN2}" stroke="#8a9a9e"/><text x="340" y="84" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">Dentin (tubules carry fluid)</text>'
b+=f'<rect x="520" y="44" width="80" height="70" fill="{GPS}" stroke="{GP}" stroke-dasharray="4 3"/><text x="560" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{GP}">last</text><text x="560" y="93" text-anchor="middle" font-size="13" font-weight="700" fill="{GP}">0.5 mm</text>'
b+=f'<rect x="600" y="44" width="180" height="70" fill="{PULP}" stroke="#8a9a9e"/><text x="690" y="84" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">Pulp</text>'
b+=arrow(560,118,560,146,GP)
b+=box(20,150,240,108,OKS,OK,'Fluid moves','cold or air moves tubule fluid|and fires A-delta fibres|(Brännström 1986)',fs=14)
b+=box(280,150,240,108,GPS,GP,'Bacteria near the pulp','within about 0.5 mm: severe,|irreversible inflammation|(Reeves &amp; Stanley 1966)',fs=14)
b+=box(540,150,240,108,GPS,GP,'Thin remaining dentin','under 0.5 mm after a cavity|prep: odontoblast injury rises|(Murray 2003)',fs=14)
b+=box(20,276,760,70,BONE,'#8a9a9e','Inflammation stays local','raised pressure is confined to the inflamed area by shunts and collateral flow (Van Hassel 1971; Kim 1985),|which is why removing only the inflamed part can work',fs=14)
L26=svg(800,360,b,'A bar from enamel through dentin to pulp with the last half millimetre of dentin marked; three boxes give the hydrodynamic theory, bacteria within 0.5 mm and remaining dentin thickness; a bottom box says inflammation stays local')

# 27 Look-alikes: two decision flows
b=''
b+=box(20,10,360,56,GR,LN,'Apical radiolucency','on a mandibular anterior tooth',fs=15)
# job 135: one arrow to each answer box, label between them (it used to point at the gap)
b+='<line x1="200" y1="66" x2="200" y2="82" stroke="#5b676b" stroke-width="2"/>'+arrow(200,82,112,106)+arrow(200,82,288,106)
b+='<text x="208" y="79" font-size="13" fill="#5b676b" font-weight="600">test the pulp</text>'
b+=box(20,108,170,110,OKS,OK,'Responds','think cemento-osseous|dysplasia: monitor,|no RCT',fs=14)
b+=box(210,108,170,110,GPS,GP,'No response','apical periodontitis|of endodontic origin:|treat the canal',fs=14)
b+=box(420,10,360,56,GR,LN,'Calcified canal','years after a luxation injury',fs=15)
b+='<line x1="600" y1="66" x2="600" y2="82" stroke="#5b676b" stroke-width="2"/>'+arrow(600,82,512,106)+arrow(600,82,688,106)
b+='<text x="608" y="79" font-size="13" fill="#5b676b" font-weight="600">signs of disease?</text>'
b+=box(420,108,170,110,OKS,OK,'None','monitor: only about 1 in|10–20 become necrotic|(Robertson 1996)',fs=14)
b+=box(610,108,170,110,GPS,GP,'Lesion or symptoms','treat the canal',fs=14)
b+=box(20,238,760,64,BONE,'#8a9a9e','The radiograph shows a shadow, not a diagnosis','pulp tests, probing and the history decide what the shadow is',fs=14)
L27=svg(800,316,b,'Two decision flows: an apical radiolucency on a lower anterior tooth leads to a pulp test, with responding teeth pointing to cemento-osseous dysplasia; a calcified canal after trauma is monitored unless there are signs of disease')

lessons+=[
{"id":"pulpbio","title":"How the pulp responds to injury","section":5,"minutes":6,
 "lead":"Examiners ask why, not just what. Explain pain, irreversibility and why a partial pulp treatment can work from a few classic studies on how the pulp reacts.",
 "svg":L26,"caption":"Depth is drawn to suggest scale only. The half-millimetre figures come from Reeves & Stanley 1966 and Murray 2003.",
 "points":["Bacteria are the cause. Exposed pulps in germ-free rats healed with dentin bridges, while the same exposures in conventional rats became necrotic with periapical lesions (Kakehashi 1965).",
  "Dentin pain is hydrodynamic: cold, air or probing moves fluid in the tubules, which fires A-delta fibres (Brännström 1986). That is why a sharp, short response to cold reflects dentin and A-delta fibres rather than the state of the whole pulp.",
  "Distance to the pulp drives irreversibility. Inflammation became severe and irreversible once bacteria were within about 0.5 mm of the pulp or had penetrated reparative dentin (Reeves & Stanley 1966).",
  "The operator can injure the pulp too. Remaining dentin thickness is the key factor for pulp survival after cavity preparation, and odontoblast injury rises below 0.5 mm (Murray 2003).",
  "The pulp does not strangle itself. Raised tissue pressure stays localized (Van Hassel 1971), because arteriovenous shunts and collateral circulation limit pressure to the inflamed area (Kim 1985). This is the biological basis for removing only the inflamed tissue in a partial or full pulpotomy.",
  "An intact tooth can still become infected. Bacteria can enter cracked enamel and dentin of traumatized teeth without caries (Love 1996), which explains a necrotic, lesion-bearing incisor with no restoration.",
  "Know how your materials work. Calcium hydroxide kills bacteria through hydroxyl ions that damage membranes, proteins and DNA (Siqueira & Lopes 1999). MTA is a calcium silicate cement that forms calcium hydroxide as it sets, is biocompatible and induces hard tissue (Parirokh & Torabinejad 2010).",
  "Calcium hydroxide also stops inflammatory root resorption. Its hydroxyl ions diffuse through the dentinal tubules and raise the pH at the root surface, and the alkaline pH is thought to stop osteoclast activity (Tronstad 1981). It removes the bacteria that drive the resorption too (Trope 1992)."],
 "table":{"head":["Examiner asks","Answer to give","Cite"],"rows":[
  ["Why does cold hurt?","Fluid movement in tubules fires A-delta fibres","Brännström 1986"],
  ["When does pulpitis become irreversible?","Bacteria within about 0.5 mm of the pulp","Reeves & Stanley 1966"],
  ["How much dentin should you leave?","As much as possible; injury rises under 0.5 mm","Murray 2003"],
  ["Does inflammation spread through the whole pulp?","No, pressure stays local","Van Hassel 1971; Kim 1985"],
  ["Why is an intact traumatized tooth necrotic and infected?","Bacteria enter through cracks","Love 1996"],
  ["How does calcium hydroxide work?","Hydroxyl ions damage bacterial membranes, proteins and DNA","Siqueira & Lopes 1999"],
  ["Why does MTA induce hard tissue?","Calcium silicate that releases calcium hydroxide","Parirokh & Torabinejad 2010"],
  ["How does calcium hydroxide stop resorption?","Raises pH at the root surface, which stops osteoclasts","Tronstad 1981"]]},
 "tablenote":"Pair Kakehashi with Sundqvist 1976 and Möller 1981 when asked what causes apical periodontitis: see the Microbiology lesson.",
 "cites":["S05-001","S05-014","S05-011","S05-018","S05-012","S05-013","S05-020","S07-020","S07-023","S07-036","S06-033"]},
{"id":"lookalikes","title":"Look-alikes and the limits of imaging","section":4,"minutes":5,
 "lead":"Not every shadow at the apex is endodontic, and not every crack shows on a scan. Test the pulp before you name a lesion, and say what the image cannot tell you.",
 "svg":L27,"caption":"Both flows turn on a clinical test, not on the image.",
 "points":["Periapical cemento-osseous dysplasia mimics apical periodontitis on lower anterior teeth, but the teeth test vital and need only monitoring (Blicher 2022). Root canal treatment of a vital tooth here is a classic examiner trap.",
  "A calcified canal after a luxation injury is not a reason to treat. Pulp canal obliteration is common after luxation, and only about 1 in 10–20 of these teeth later become necrotic, so treat only with signs of disease (Robertson 1996).",
  "Sinus symptoms over a maxillary posterior tooth may be odontogenic. CBCT often shows mucosal thickening and sinusitis with apical periodontitis of these teeth (Maillet 2011), so test the teeth before referring for sinus treatment.",
  "A sinus tract is usually lined by granulation tissue, not epithelium, and closes once the source is treated (Harrison & Larson 1976). It does not need surgical excision.",
  "CBCT has limits for cracks: detection improved only when the fracture separation exceeded about 50 micrometres (Brady 2014). A negative scan does not rule out a crack; the narrow pocket and the history still count.",
  "If the sinus is opened during apical surgery, the openings healed without lasting complications in dogs (Tataryn 1997). Tell the patient and keep debris and materials out of the sinus."],
 "table":{"head":["Finding","Think of","Decisive test","Cite"],"rows":[
  ["Apical radiolucency, lower incisors, teeth respond","Cemento-osseous dysplasia","Pulp tests; monitor","Blicher 2022"],
  ["Calcified canal after trauma, no symptoms","Pulp canal obliteration","Signs of disease; monitor","Robertson 1996"],
  ["Sinus congestion, upper molar","Odontogenic sinusitis","Pulp tests, limited CBCT","Maillet 2011"],
  ["Sinus tract","Drainage from a necrotic tooth","Trace it to its source","Harrison & Larson 1976"],
  ["Suspected crack, CBCT clear","Crack below CBCT resolution","Probing, bite test, history","Brady 2014"]]},
 "tablenote":"For pain that does not come from a tooth, such as cardiac pain, see Medical history that changes treatment.",
 "cites":["S04-006","S04-011","S04-008","S02-018","S04-016","S08-014"]}]

# 28 Systemic disease tiles (thin-section lessons): prognosis versus what you change
tiles=[('Diabetes','Lower odds of healing a','lesion; more teeth lost',OK),
('Other systemic disease','Possible link to poorer','outcome; weak evidence',OK),
('Sickle cell anemia','More necrosis in intact','teeth: test them',GP),
('Bacteremia','Rare inside the canal; seen','when over-instrumented',GP),
('NSAIDs','Caution with GI, renal','or heart disease',GP),
('Local anesthetic','Lower doses in liver','disease (Haas 2002)',GP)]
b=''
for i,(t,l1,l2,c) in enumerate(tiles):
    x=20+(i%3)*232; y=20+(i//3)*150
    b+=f'<rect x="{x}" y="{y}" width="216" height="134" rx="12" fill="{GR}" stroke="{LN}"/><rect x="{x}" y="{y}" width="216" height="8" rx="4" fill="{c}"/>'
    b+=f'<text x="{x+14}" y="{y+40}" font-size="15" font-weight="700" fill="#14181a">{t}</text><text x="{x+14}" y="{y+72}" font-size="13.5" fill="#3d4a4e">{l1}</text><text x="{x+14}" y="{y+92}" font-size="13.5" fill="#3d4a4e">{l2}</text>'
b+=f'<text x="20" y="324" font-size="13" fill="#3d4a4e"><tspan fill="{OK}" font-weight="700">Blue</tspan> = changes the prognosis you give. <tspan fill="{GP}" font-weight="700">Orange</tspan> = changes what you do.</text>'
L28=svg(720,336,b,'Six medical findings: diabetes and other systemic disease change the prognosis; sickle cell anemia, bacteremia risk, NSAIDs and local anesthetic doses change what you do')

# 29 Trauma recall: schedule and the three questions at each visit
b=''
b+=f'<line x1="40" y1="80" x2="690" y2="80" stroke="#5b676b" stroke-width="3"/>'
for x,t in [(60,'2 wk'),(150,'4 wk'),(240,'6–8 wk'),(330,'4 mo'),(420,'6 mo'),(520,'1 yr'),(640,'yearly to 5 yr')]:
    b+=f'<circle cx="{x}" cy="80" r="8" fill="{GP}"/><text x="{x}" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="#14181a">{t}</text>'
b+=f'<line x1="60" y1="108" x2="420" y2="108" stroke="{GP}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>'
b+=f'<text x="240" y="130" text-anchor="middle" font-size="13" fill="#3d4a4e">inflammatory resorption shows within weeks to months</text>'
b+=f'<text x="20" y="168" font-size="15" font-weight="700" fill="{OK}">Ask at every visit</text>'
qs=[('Is the pulp alive?','no response early is not|necrosis on its own',OKS,OK),('Is the root resorbing?','film, plus percussion tone|for replacement resorption',GPS,GP),('Is the canal calcifying?','obliteration: monitor,|treat only with disease',GR,LN)]
for i,(a,sub,f,st) in enumerate(qs):
    b+=box(20+i*232,182,216,76,f,st,a,sub,fs=15)
L29=svg(720,272,b,'Trauma recall schedule from 2 weeks to yearly up to 5 years, with inflammatory resorption showing in the first months, and three questions to ask at each visit: is the pulp alive, is the root resorbing, is the canal calcifying')

lessons+=[
{"id":"systemic","title":"Systemic disease, prognosis and risk","section":3,"minutes":5,
 "lead":"Some conditions change the prognosis you give, others change what you do. Say which, and how strong the evidence is.",
 "svg":L28,"caption":"Say that systemic disease is linked to poorer outcomes, not that it causes them: the reviews find associations.",
 "points":["Diabetes is the condition to know for prognosis. Diabetic patients with a periapical lesion before treatment had lower odds of a successful outcome (Fouad & Burleson 2003), and a meta-analysis linked diabetes to a greater risk of losing root-filled teeth (Segura-Egea 2019).",
  "For other systemic conditions, a systematic review found that some may be associated with poorer outcomes, but the evidence is limited (Aminoshariae 2017). Say that, rather than quoting a lower success figure.",
  "Sickle cell anemia: patients had a higher rate of pulp necrosis in intact teeth (Costa 2013). Test the pulps of intact teeth in these patients rather than assuming they are healthy.",
  "Bacteremia was rare when instrumentation stayed within the canal, but occurred when necrotic canals were over-instrumented (Baumgartner 1976). Length control matters most in the patients the AHA 2021 statement covers.",
  "With antiresorptives, case reports of osteonecrosis of the jaw in bisphosphonate patients support root canal treatment over extraction (Katz 2005), in line with AAOMS 2022.",
  "Drugs need adjusting too. Short-term NSAIDs carry limited risk, but use caution with GI, renal and cardiovascular disease (Aminoshariae 2016). Prilocaine and benzocaine can cause methemoglobinemia, and local anesthetic doses should be reduced in hepatic disease (Haas 2002).",
  "Little & Falace (2016) is the standard reference behind any medical-modification answer, from ASA status to drug interactions and emergencies."],
 "table":{"head":["Finding","What it means for you","Cite"],"rows":[
  ["Diabetes with a periapical lesion","Lower odds of healing; more root-filled teeth lost","Fouad & Burleson 2003; Segura-Egea 2019"],
  ["Other systemic disease","Possible link to poorer outcome; evidence limited","Aminoshariae 2017"],
  ["Sickle cell anemia","More necrosis in intact teeth: test them","Costa 2013"],
  ["Highest-risk cardiac patient","Keep instruments inside the canal; premedicate","Baumgartner 1976; AHA 2021"],
  ["Bisphosphonate or denosumab","Root canal treatment rather than extraction","Katz 2005; AAOMS 2022"],
  ["GI, renal or heart disease; liver disease","NSAID caution; lower anesthetic doses","Aminoshariae 2016; Haas 2002"]]},
 "tablenote":"For the endocarditis, joint, blood-thinner and cardiac-device rules, see Medical history that changes treatment.",
 "cites":["S03-003","S03-004","S03-005","S03-009","S03-016","S03-018","S03-008","S03-007","S03-014","S03-015","S03-017"]},
{"id":"traumarecall","title":"What to check at a trauma recall","section":10,"minutes":5,
 "lead":"Each trauma recall asks three things: is the pulp alive, is the root resorbing, and is the canal calcifying? Follow the schedule for the injury, not the 1-year rule for routine root canal treatment.",
 "svg":L29,"caption":"The AAE 2026 guidelines build on the IADT 2020 recall intervals; quote both.",
 "points":["Follow an injury-specific schedule, for example 2 weeks, 4 weeks, 6–8 weeks, 4 months, 6 months, 1 year, then yearly up to 5 years (IADT 2020). The AAE 2026 guidelines expand these follow-up protocols.",
  "A traumatized tooth that does not respond to pulp tests may still be vital, because the nerves stop conducting before the blood supply is lost. Treat it as vital until a periapical radiolucency, a sinus tract or an abscess appears (Bhaskar & Rappaport 1973).",
  "Expect necrosis more often after severe injuries: risk is lowest after concussion, highest after intrusion, and higher in mature teeth (Andreasen & Pedersen 1985). After luxation, a wide apical foramen predicted pulp survival (Andreasen 1986).",
  "Pulp canal obliteration is common after luxation, and only about 1 in 10–20 of these teeth later become necrotic, so monitor and treat only with signs of disease (Robertson 1996).",
  "Inflammatory resorption shows within weeks to months, and replacement resorption is often found clinically, by a high percussion tone, before it shows on a film (Andreasen 1995). Tap the tooth at every visit.",
  "Inflammatory resorption needs an infected pulp and exposed tubules, and can start within about 2 weeks (Andreasen 1981). In replanted dog teeth, extirpation and calcium hydroxide started within 1–2 weeks prevented it (Trope 1992).",
  "Root fractures heal with hard tissue, PDL, bone and PDL, or not at all, depending on root development, displacement and splinting (Andreasen 2004). After autotransplantation, periodontal healing was usually complete on films by 8 weeks, and most resorption was found within 6 months (Andreasen 1990)."],
 "table":{"head":["Finding at recall","What you do","Cite"],"rows":[
  ["No response to cold or EPT, no other signs","Treat as vital and keep reviewing","Bhaskar & Rappaport 1973"],
  ["Periapical radiolucency, sinus tract or abscess","Start root canal treatment","Bhaskar & Rappaport 1973"],
  ["Calcified canal, no symptoms","Monitor","Robertson 1996"],
  ["Inflammatory resorption","Root canal treatment with calcium hydroxide","Andreasen 1981; Trope 1992"],
  ["High percussion tone","Suspect replacement resorption before the film shows it","Andreasen 1995"]]},
 "tablenote":"For splinting and the first visit, see Dental trauma essentials.",
 "cites":["S10-011","S10-013","S02-008","S09-017","S09-037","S04-011","S10-012","S05-026","S06-033","S09-019","S07-033"]}]

# Literature top-up round 4 (job 46): extra points and cites added to existing lessons
EXTRA={
 'cbct':("Dose depends on the field of view and the settings, not on the word CBCT: adult effective doses ranged about 5-652 µSv for small fields, 9-560 µSv for medium and 46-1073 µSv for large (Ludlow 2015). Choose the smallest field that answers the question.",["S01-018"]),
 'vpt':("A 2024 meta-analysis of pulpotomy in mature teeth with irreversible pulpitis found 92.9% clinical and 78.5% radiographic success beyond 2 years, with no significant difference from root canal treatment or between full and partial pulpotomy (Li 2024).",["S06-051"]),
 'irrigation':("Activation helps cleaning, but healing trials are small. In an RCT of large lesions, 12-month volume reduction was 86.9% with laser activation, 85.4% with PUI and 74.5% with syringe irrigation, a difference that was not significant (Doğan 2024). The GentleWave single-arm study reported 97.4% healed or healing at 6 months, with no control group (Sigurdsson 2016).",["S06-053","S06-052"]),
 'restoration':("Bioceramic sealers with a single cone heal about as well as traditional obturation: a meta-analysis of 3 RCTs found no significant difference at 6-18 months (Elmsmari 2025), and in retreatment an RCT found comparable 1-year outcomes with BioRoot RCS and AH Plus (Pažin 2025).",["S09-035","S09-036"]),
 'emergencies':("A final rinse with cold saline (intracanal cryotherapy) lowered pain at 6 and 24 hours after instrumentation, though the evidence is low certainty (Almohaimede & Al-Madi 2021).",["S08-020"]),
}
for l in lessons:
    if l['id'] in EXTRA:
        pt,ids=EXTRA[l['id']]
        if pt not in l['points']: l['points'].append(pt)
        l['cites']+= [i for i in ids if i not in l['cites']]
json.dump(lessons,open(os.path.join(ROOT,'citation-trainer','lessons.json'),'w'),ensure_ascii=False)
print(len(json.dumps(lessons)))

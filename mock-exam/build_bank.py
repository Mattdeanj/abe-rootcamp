# Builds the mock oral exam case bank (cases.json) and rubric (rubric.json). Original cases written for practice; not ABE exam content.
import json,os
D=os.path.dirname(os.path.abspath(__file__))
def Q(q,key,cites=()): return {"q":q,"key":key,"cites":list(cites)}
def S(n,qs,fu): return {"n":n,"questions":qs,"followup":fu}

rubric={
 "scale":[
  {"score":3,"label":"Excellent","desc":"Correct and complete. Reasoning is explicit, alternatives are weighed, and the answer is backed by the right literature with a sense of its level of evidence. Uses current terminology."},
  {"score":2,"label":"Competent","desc":"Correct and safe. Covers the key points and gives a reason. Citations may be thin or general. This is the level to aim for on every section."},
  {"score":1,"label":"Borderline","desc":"Partly correct. Misses key points, needs prompting, or gives an answer without a reason."},
  {"score":0,"label":"Unsafe or not answered","desc":"Incorrect in a way that could harm the patient, or no answer."}],
 "criteria":[
  {"name":"Accuracy","desc":"Facts, numbers and terminology are right (AAE diagnostic terms for every diagnosis)."},
  {"name":"Reasoning","desc":"Says why, not just what. Links findings to the decision."},
  {"name":"Evidence","desc":"Cites relevant studies or guidelines when appropriate and especially when asked, and knows where they sit in the hierarchy of evidence."},
  {"name":"Alternatives","desc":"Gives a preferred plan and reasonable alternatives with their pros and cons, including no treatment and extraction."},
  {"name":"Patient factors","desc":"Adjusts for medical, psychological and ethical considerations. No ABE patient is completely healthy."},
  {"name":"Communication","desc":"Organized, concise and confident. Answers the question asked, then stops."}],
 "hierarchy":["Systematic reviews and meta-analyses","Randomized controlled trials","Cohort studies (prospective, then retrospective)","Case-control studies","Case series and case reports","Expert opinion, animal and in vitro studies"],
 "format":"Real exam: 3 sessions of 30 minutes, 2 examiners each (6 in all). Each case has 10 sections with 2 or 3 questions each, about 3 minutes per section. Each examiner scores each section independently (60 raw scores), adjusted for examiner severity and case difficulty. You may pass on a question and come back to it. Examiners avoid showing approval or disapproval, so 'let's move on' means nothing.",
 "selfcheck":"For practice: score each section 0 to 3. A 2 or better on every section is the goal; any 0 in Diagnosis, Treatment or Complications needs review before anything else. The ABE does not publish a cut score, so these thresholds are only for practice."
}

cases=[]
# ---------------- Case 1
cases.append({"id":"m01","title":"Lower molar with lingering cold pain","teeth":"#30",
"patient":"52-year-old man",
"cc":"\"My lower right tooth has been aching for three days and cold makes it throb.\"",
"history":"Type 2 diabetes (HbA1c 7.1%) on metformin. Hypertension on lisinopril. No allergies. Last meal 2 hours ago.",
"exam":"#30 has a large distal-occlusal composite with recurrent caries. Probing depths 2–3 mm. No swelling or sinus tract. Mobility normal.",
"tests":"Cold #30: severe pain lingering 40 seconds. #29 and #31: brief response. Percussion #30: tender. Palpation: normal. Bite test: no cusp-specific pain.",
"images":"Periapical radiograph: deep distal caries approaching the distal pulp horn, widened PDL at the mesial apex, no clear periapical radiolucency. Bitewing confirms recurrent caries under the restoration.",
"sections":[
 S(1,[Q("Describe what you see on the radiographs.",["Deep distal caries close to the pulp horn under the existing restoration","Widened PDL space at the mesial root apex","No clear periapical radiolucency"],["S01-001"]),
      Q("Would you take a CBCT before treating this tooth?",["Not routinely: the diagnosis and anatomy are clear from 2D films","CBCT only if the answer would change treatment, with the smallest field of view","Cite the AAE/AAOMR 2025 update and ALADAIP"],["S01-007","S01-016"])],
   "If the periapical film shows no lesion, does that mean the bone is healthy?"),
 S(2,[Q("How do you interpret the cold test result?",["Lingering pain after the stimulus is removed points to irreversible pulpitis","Cold is the most accurate sensibility test, with high specificity","Compare with adjacent and contralateral teeth as controls"],["S02-001","S02-010"]),
      Q("What does tenderness to percussion tell you?",["Inflammation has reached the periapical tissues","It supports a diagnosis of symptomatic apical periodontitis","It does not by itself tell you the state of the pulp"],[]),
      Q("He took ibuprofen this morning. Does it matter for testing?",["Ibuprofen masked palpation in 40% and percussion and cold in 25% of vital teeth with pulpitis","Acetaminophen with hydrocodone did not change cold responses in irreversible pulpitis","Ask about analgesic timing and interpret results with caution"],["S02-006","S02-020"])],
   "How accurate are pulp sensibility tests compared with histology?"),
 S(3,[Q("How does his diabetes affect your treatment?",["Well controlled (HbA1c 7.1%), so routine care is appropriate","Diabetes is associated with lower healing of periapical lesions and more loss of root-filled teeth","Schedule after a meal and have a source of glucose ready for hypoglycemia"],["S03-003","S03-004","S03-005"]),
      Q("Any concerns with his medications?",["NSAIDs can blunt the effect of ACE inhibitors and affect kidney function; a short course is usually acceptable","Monitor blood pressure, and limit epinephrine sensibly"],["S03-014"])],
   "Is there evidence that apical periodontitis affects systemic disease?"),
 S(4,[Q("What is your pulpal and periapical diagnosis?",["Symptomatic irreversible pulpitis","Symptomatic apical periodontitis","Use AAE consensus terms"],["S04-001"]),
      Q("What else could cause these symptoms?",["Cracked tooth","Pain referred from another tooth","Myofascial or non-odontogenic pain","Periodontal abscess"],["S02-011","S04-010"])],
   "How well does a clinical diagnosis of irreversible pulpitis match histology?"),
 S(5,[Q("How did the pulp reach this state?",["Bacteria from recurrent caries advanced toward the pulp","Severe inflammation once bacteria are within about 0.5 mm of the pulp","Earlier restorative procedures add cumulative injury"],["S05-011","S05-018"]),
      Q("Why does the pulp not 'strangle' itself when inflamed?",["Pressure increases stay localized","Arteriovenous shunts and collateral circulation limit the rise"],["S05-012","S05-013"])],
   "What causes the pain fibres to become more sensitive in pulpitis?"),
 S(6,[Q("What treatment do you recommend, and what are the alternatives?",["Full pulpotomy with a calcium silicate cement is a valid option for a mature tooth with irreversible pulpitis","Root canal treatment is the standard alternative","Alternatives also include extraction, with or without replacement, and no treatment","Restore with cuspal coverage"],["S06-022","S06-023","S06-045","S06-041","S04-017"]),
      Q("When would you abandon pulpotomy and do a pulpectomy?",["Bleeding not controlled after a few minutes with NaOCl","Necrotic or purulent tissue in the chamber"],["S06-037"])],
   "What is the evidence that pulpotomy works as well as root canal treatment?"),
 S(7,[Q("The block fails. What do you do?",["IANB success in irreversible pulpitis is low","Supplement with articaine buccal infiltration, then intraosseous or PDL injection","Pre-op ibuprofen or nitrous oxide raise success"],["S07-008","S07-009","S07-010","S07-011","S07-030"]),
      Q("How does MTA promote healing in a pulpotomy?",["Calcium silicate that releases calcium hydroxide","High pH and biocompatibility allow hard tissue formation","Forms a thicker bridge with less inflammation than calcium hydroxide"],["S07-023","S06-021"])],
   "How would you manage his pain after treatment?"),
 S(8,[Q("What complications could occur during pulpotomy or RCT on this tooth?",["Uncontrolled bleeding requiring a change of plan","Missed canals, such as a middle mesial canal","Instrument separation in curved mesial canals"],["S08-007"]),
      Q("He calls two days later with more pain. How do you manage it?",["Assess for swelling; flare-ups occur in a few percent of cases","Analgesics: ibuprofen with acetaminophen","Check occlusion; if pulpotomy, consider converting to RCT if symptoms persist"],["S08-001","S07-014","S07-027","S08-019"])],
   "Does single or multiple-visit treatment change flare-up rates?"),
 S(9,[Q("What is the prognosis for pulpotomy versus root canal treatment in this tooth?",["Similar success for pulpotomy and RCT at 5 years in comparable teeth","Diabetes may lower healing","A crown improves survival"],["S06-023","S03-003","S09-010","S06-041","S06-045"]),
      Q("What factors most affect outcome for root canal treatment?",["Presence of a pre-op lesion","Patency, extent of fill and coronal restoration"],["S09-001","S09-004","S09-022"])],
   "How does survival of a root-filled tooth compare with a single implant?"),
 S(10,[Q("How and when would you follow this tooth?",["Clinical and radiographic review at 6 and 12 months","Continue until healed, up to 4 years"],["S10-004","S10-001"]),
       Q("How do you define success after pulpotomy?",["No symptoms, normal tests where applicable, no new radiolucency or resorption","Use healed, healing, diseased and functional"],["S10-003"])],
   "If a lesion appears at 1 year, what would you do?")]})

# ---------------- Case 2
cases.append({"id":"m02","title":"Root-filled incisor with a sinus tract","teeth":"#8",
"patient":"67-year-old woman",
"cc":"\"A pimple keeps coming back above my front tooth.\"",
"history":"Mechanical aortic valve replacement in 2019. Takes warfarin (INR this morning 2.6). Atrial fibrillation. No allergies.",
"exam":"#8 has a porcelain-fused-to-metal crown with good margins. Sinus tract on the labial mucosa near the apex. Probing 2–3 mm all around. Not mobile.",
"tests":"#8: no response to cold or EPT (root filled). Percussion and palpation: mildly tender. #7 and #9: normal responses.",
"images":"Periapical radiograph: root filling ending 3 mm short of the apex with voids, a cast post filling the coronal half, and an 8 mm periapical radiolucency. A gutta-percha cone traced through the sinus tract points to the apex of #8.",
"sections":[
 S(1,[Q("What do you see, and why trace the sinus tract?",["Short, poorly condensed root filling with a long post","Periapical radiolucency at #8","Tracing confirms which tooth is the source"],[]),
      Q("Would CBCT help here?",["Yes, it can show the lesion size, a missed canal or perforation, and the anatomy for surgery","Use a limited field of view","Base it on the AAE/AAOMR 2025 indications"],["S01-007","S01-008","S01-014"])],
   "What is the radiation dose of a limited-field CBCT compared with periapical films?"),
 S(2,[Q("Why test the neighbouring teeth?",["The lesion could arise from #7 or #9","Normal responses rule them out as the source"],[]),
      Q("What is a sinus tract lined with?",["Usually granulation tissue, rarely epithelium","It usually closes once the source is treated"],["S02-018"])],
   "What other findings would make you suspect a vertical root fracture?"),
 S(3,[Q("Does she need antibiotic prophylaxis?",["Yes: a prosthetic valve is a highest-risk condition","Procedures that manipulate gingival tissue or the periapical region qualify","Amoxicillin 2 g 30–60 minutes before"],["S03-018","S03-001"]),
      Q("How do you manage her warfarin?",["Do not stop it routinely","Check INR within 24 hours; nonsurgical treatment is fine in the therapeutic range","For surgery, plan local hemostasis and consult her physician if INR is high"],["S03-011","S03-010"])],
   "Which antibiotic would you give if she were allergic to penicillin?"),
 S(4,[Q("What is your diagnosis?",["Previously treated","Chronic apical abscess"],["S04-001"]),
      Q("What else could the radiolucency be?",["Periapical cyst or granuloma (cannot tell on a radiograph)","Scar tissue or a non-odontogenic lesion, such as a nasopalatine duct cyst","Vertical root fracture"],["S04-002","S04-007"])],
   "What share of periapical lesions are true cysts?"),
 S(5,[Q("Why has the original treatment failed?",["Persistent intraradicular infection in the unfilled apical canal","Voids and a short fill","Less often extraradicular infection, a true cyst or a foreign body reaction"],["S05-007","S05-005"]),
      Q("Which bacteria are typical in persistent infections?",["Few species, mostly Gram-positive facultatives","E. faecalis survives high pH and starvation, and invades tubules"],["S05-005","S05-008"])],
   "How do biofilms contribute to persistent disease?"),
 S(6,[Q("What are her treatment options?",["Nonsurgical retreatment with post removal","Apical microsurgery without removing the post","Extraction and replacement","No treatment, which risks spreading infection"],["S09-005","S06-035"]),
      Q("Which would you choose, and why?",["Retreatment addresses the cause; poor original fillings retreat well","Risk of root fracture with post removal","Surgery if the post cannot safely be removed or she declines"],["S09-005","S09-006"])],
   "Describe how you would remove the post safely."),
 S(7,[Q("How would you use calcium hydroxide between visits?",["7-day dressing to kill residual bacteria","Mechanism: hydroxyl ions damage membranes, proteins and DNA"],["S06-014","S07-020","S06-046","S09-026"]),
      Q("What is your irrigation protocol, and why?",["NaOCl for tissue dissolution and antimicrobial action","EDTA to remove the smear layer","Never mix NaOCl with chlorhexidine"],["S06-010","S06-011","S06-012"])],
   "How does sodium hypochlorite dissolve tissue?"),
 S(8,[Q("The root fractures while you remove the post. What now?",["Assess fracture type with magnification and imaging","Vertical fracture usually means extraction","Inform the patient and document"],["S09-021"]),
      Q("What surgical complications should you warn her about?",["Bleeding with warfarin","Swelling, bruising, pain","Gingival recession or scarring with a sulcular flap"],["S03-011"])],
   "How would you handle bleeding during the surgery?"),
 S(9,[Q("What is the prognosis for retreatment versus surgery?",["Retreatment healed about 82%, functional about 94% (Toronto)","Microsurgery healed about 94% in meta-analysis","Toronto surgery healed about 74%"],["S09-005","S09-008","S09-006"]),
      Q("What lowers the prognosis?",["Risk of fracture during post removal","If this fails, a second retreatment has much lower success, about 47% (Allen 1989)"],["S09-023"])],
   "How does an implant compare for this patient?"),
 S(10,[Q("When and how would you evaluate healing?",["Review at 6 and 12 months, then up to 4 years if healing is incomplete","Sinus tract should close within weeks"],["S10-004","S10-001","S10-007"]),
       Q("After surgery, how do you judge healing on a radiograph?",["Rud's categories: complete, incomplete (scar), uncertain, unsatisfactory","Most healed cases show healing within a year"],["S10-009","S10-010","S10-014"])],
   "Would you use CBCT to judge healing?")]})

# ---------------- Case 3
cases.append({"id":"m03","title":"Child with a knocked-out front tooth","teeth":"#8",
"patient":"10-year-old boy",
"cc":"\"His tooth got knocked out playing soccer.\" (Mother)",
"history":"ADHD treated with methylphenidate. Mild asthma, albuterol as needed. Tetanus vaccination up to date. No allergies.",
"exam":"#8 was avulsed 40 minutes ago. His mother rinsed it and kept it in milk for 30 minutes; it was dry for about 10 minutes before that. The socket has a clot; no alveolar fracture is felt. Upper lip laceration.",
"tests":"#7 and #9: positive to cold, not mobile, mildly tender to percussion.",
"images":"Periapical and occlusal radiographs: empty socket at #8, no alveolar fracture. The avulsed tooth has an open apex (root about three-quarters formed).",
"sections":[
 S(1,[Q("What radiographs do you take, and why?",["Periapical and occlusal views of the area","Look for alveolar or root fractures and injuries to neighbouring teeth","Check the lip for tooth fragments if the laceration is deep"],["S01-012"]),
      Q("Is CBCT indicated?",["Not routinely for a simple avulsion","Consider if a fracture is suspected but unclear on 2D films"],["S01-007"])],
   "How would you image the soft tissue of the lip?"),
 S(2,[Q("Why test #7 and #9 today?",["Record a baseline","Neighbouring teeth may have a concussion or subluxation"],[]),
      Q("A tooth tests negative right after trauma. Is the pulp necrotic?",["No: a temporary loss of response is common after trauma","Treat it as vital until a periapical radiolucency, sinus tract or abscess appears","Immature teeth respond less reliably to EPT"],["S02-008","S02-007"])],
   "What tests can measure pulp blood flow rather than nerve response?"),
 S(3,[Q("How does his ADHD medication affect treatment?",["Methylphenidate is a sympathomimetic","Use epinephrine carefully and monitor heart rate and blood pressure","Behaviour management: short, structured visits"],["S03-015"]),
      Q("Does he need systemic antibiotics, and which one?",["Systemic antibiotics are commonly given after avulsion","Amoxicillin or penicillin in a child under 12","Tetracycline is avoided under 12 because of tooth discolouration"],["S06-032","S07-025","S07-028"])],
   "Is his tetanus status relevant?"),
 S(4,[Q("What is your diagnosis?",["Avulsion of #8 with an open apex","Extra-oral dry time under 60 minutes; stored in milk","Possible concussion of #7 and #9"],["S06-038","S06-032"]),
      Q("What will you watch for to distinguish types of resorption later?",["Inflammatory resorption: bowl-shaped radiolucency in root and bone, appears within weeks","Replacement resorption: loss of PDL space, metallic percussion sound"],["S10-012","S04-014"])],
   "How do you tell internal from external resorption on radiographs?"),
 S(5,[Q("What determines whether the PDL survives?",["Extra-oral dry time and storage medium","Dry time over 60 minutes predicts replacement resorption"],["S09-018"]),
      Q("Why does inflammatory resorption happen?",["Damaged cementum plus an infected pulp space","Bacterial products reach the root surface through the tubules"],["S05-021"])],
   "What makes milk a good storage medium?"),
 S(6,[Q("How do you manage the avulsed tooth now?",["Replant as soon as possible after gentle rinsing with saline","Verify position on a radiograph","Flexible splint for 2 weeks","Suture the lip"],["S06-032","S06-038","S06-042"]),
      Q("What about the pulp?",["Open apex: revascularization is possible, so monitor","Start endodontic treatment only at signs of necrosis or infection","If necrosis occurs, consider regenerative endodontics or apexification"],["S06-032","S06-025","S06-024"])],
   "When would you start root canal treatment if the apex were closed?"),
 S(7,[Q("Would you use topical antibiotics on the root?",["Topical doxycycline or minocycline may improve revascularization chances in immature teeth","Evidence is mostly from animal studies"],["S07-025"]),
      Q("What other root treatments have been studied for delayed replantation?",["Enamel matrix derivative improved PDL healing in dogs","Fluoride soak slowed replacement resorption"],["S07-024","S07-026"])],
   "How does long-term calcium hydroxide affect an immature root?"),
 S(8,[Q("At 3 months you see a bowl-shaped radiolucency on the root. What do you do?",["This is inflammatory resorption from an infected pulp","Start pulpal debridement and calcium hydroxide right away"],["S06-033","S05-026","S10-012"]),
      Q("At 1 year the tooth is ankylosed and in infraocclusion. How do you manage it?",["Replacement resorption cannot be stopped","In a growing child, decoronation preserves the ridge for a future implant","Plan with orthodontic and prosthodontic colleagues"],["S04-014"])],
   "Why does ankylosis cause infraocclusion in a child?"),
 S(9,[Q("What is the prognosis for this tooth?",["Guarded: open apex and short dry time help","Risk of pulp necrosis and resorption","Revascularization is possible in immature teeth"],["S09-018","S09-017","S09-037"]),
      Q("How would a 90-minute dry time have changed your prognosis?",["The PDL would likely be non-viable","Expect replacement resorption and eventual tooth loss"],["S09-018"])],
   "How does the stage of root development affect pulp healing?"),
 S(10,[Q("What is your follow-up schedule?",["Splint removal and review at 2 weeks","4 weeks, 3 months, 6 months, 1 year, then yearly for at least 5 years","Check against the AAE 2026 guidelines"],["S10-011","S10-013"]),
       Q("What do you look for at each visit?",["Pulp tests, mobility, percussion tone","Radiographic signs of resorption, continued root development and canal narrowing"],["S10-012"])],
   "What signs would show the pulp has revascularized?")]})

# ---------------- Case 4
cases.append({"id":"m04","title":"Deep isolated pocket on a root-filled molar","teeth":"#19",
"patient":"71-year-old woman",
"cc":"\"My lower left back tooth is sore when I chew, and the gum swells now and then.\"",
"history":"Osteoporosis treated with oral alendronate for 6 years. Hypothyroidism on levothyroxine. Allergic to sulfa drugs.",
"exam":"#19 has a crown, root canal treatment and a post in the distal root, done 8 years ago. Isolated 9 mm narrow pocket on the buccal of the mesial root; elsewhere 2–3 mm. Sinus tract near the gingival margin.",
"tests":"#19: no response to cold (root filled). Percussion: tender. Bite test: pain on the mesial root. #18 and #20: normal.",
"images":"Periapical radiograph: well-condensed root filling. A 'J-shaped' radiolucency runs along the mesial surface of the mesial root from the apex up toward the crest. Limited-field CBCT: bone loss along the buccal of the mesial root; no fracture line clearly seen.",
"sections":[
 S(1,[Q("What does the radiolucency pattern suggest?",["A J-shaped or halo pattern along one root suggests a vertical root fracture","Bone loss on the buccal plate along the root"],["S02-016"]),
      Q("The CBCT does not show a fracture line. Does that rule it out?",["No: artifacts from root filling and posts lower CBCT's accuracy for fractures (specificity about 75% in patients)","Bone loss patterns are more useful than seeing the line itself"],["S01-011","S01-020"])],
   "When is a fracture line most visible on a radiograph?"),
 S(2,[Q("What clinical signs point to a vertical root fracture?",["Narrow, isolated deep pocket","Sinus tract near the gingival margin","Post-retained tooth with a previous root canal treatment"],["S02-016","S02-017"]),
      Q("How can you confirm it?",["Exploratory flap to see the fracture directly","Magnification and staining"],["S04-016"])],
   "How do you classify cracks and fractures?"),
 S(3,[Q("How does alendronate affect your treatment plan?",["MRONJ risk at osteoporosis doses is low, and higher with oncologic doses (AAOMS 2022)","Prefer non-surgical options where possible","If extraction is needed: atraumatic technique, informed consent, consult the prescriber"],["S03-007","S03-008"]),
      Q("Anything to note about hypothyroidism?",["Well-controlled hypothyroidism needs no change","Untreated hypothyroidism may increase sensitivity to sedatives"],["S03-017"])],
   "Would you recommend a drug holiday?"),
 S(4,[Q("What is your diagnosis?",["Previously treated","Chronic apical abscess","Suspected vertical root fracture of the mesial root"],["S04-001"]),
      Q("What else could explain these findings?",["Primary periodontal disease","Combined endodontic-periodontal lesion","Persistent apical periodontitis draining through the sulcus"],["S04-003","S04-004"])],
   "How would a draining apical lesion differ from a fracture on probing?"),
 S(5,[Q("What caused this fracture?",["Dentin removal during access, shaping and post space","Excessive spreader force during lateral compaction","Occlusal forces on a weakened root"],["S08-015"]),
      Q("Why does a fracture cause bone loss along the root?",["Bacteria colonize the fracture line","Inflammation spreads along the length of the fracture"],[])],
   "Does a post strengthen a root-filled tooth?"),
 S(6,[Q("What are her options?",["Extraction, then implant, bridge or no replacement","Root resection or hemisection of the mesial root if the distal root and periodontium are sound","Leave and monitor is not appropriate with active infection"],["S09-021"]),
      Q("Given the alendronate, what would you choose?",["Discuss MRONJ risk for extraction or root resection","Atraumatic extraction with primary closure where possible","Avoid elective surgery that is not needed"],["S03-007"])],
   "Could you bond the fracture instead?"),
 S(7,[Q("Explain how bisphosphonates cause osteonecrosis.",["They inhibit osteoclasts and bone turnover","Possible anti-angiogenic effects and soft tissue toxicity"],["S03-007"]),
      Q("What local anesthetic would you choose, and is there a dose limit?",["Any amide is acceptable; dose based on weight","4% articaine and prilocaine have been linked to paresthesia after blocks"],["S07-012","S03-015"])],
   "How do NSAIDs reduce pain?"),
 S(8,[Q("After extraction, the socket is still exposed at 8 weeks. What now?",["Bone exposed over 8 weeks in a patient on antiresorptives meets the MRONJ definition","Refer to oral surgery; chlorhexidine rinses, pain control, antibiotics if infected"],["S03-007"]),
      Q("How could this fracture have been prevented?",["Conservative access and shaping","Controlled compaction force","Cuspal coverage and avoiding unnecessary posts"],["S08-015","S06-017"])],
   "What role does the ferrule play in preventing fracture?"),
 S(9,[Q("What is the prognosis for the mesial root?",["Hopeless for the fractured root","Hemisection prognosis depends on the remaining root and periodontium"],["S09-021"]),
      Q("How do cracked teeth do in general?",["About 85% of cracked teeth survived 2 years after root canal treatment (Tan 2006); 84% at 5 years in a meta-analysis (Leong 2020)","Lower with terminal teeth, multiple cracks and deep pockets"],["S09-014","S09-024"])],
   "Which cracked teeth do worse after root canal treatment?"),
 S(10,[Q("How would you follow her after extraction?",["Check soft tissue closure and signs of MRONJ","Review until the socket heals"],["S03-007"]),
       Q("If you chose hemisection, what would you monitor?",["Periodontal health of the remaining root","Radiographic bone levels and the restoration"],[])],
   "What would make you reconsider the diagnosis at follow-up?")]})

# ---------------- Case 5
cases.append({"id":"m05","title":"Pink spot on a front tooth during pregnancy","teeth":"#9",
"patient":"31-year-old woman, 22 weeks pregnant",
"cc":"\"My dentist noticed a pink spot near the gum on my front tooth.\"",
"history":"Gestational diabetes managed with diet. Orthodontic treatment as a teenager. #9 was internally bleached 10 years ago after a sports injury. No medications except prenatal vitamins.",
"exam":"Pink discolouration at the cervical third of #9 labially. Probing 3 mm; bleeding on probing at the defect. Not mobile.",
"tests":"#9: positive cold response within normal limits. Percussion and palpation: normal.",
"images":"Periapical radiographs at two angles: an irregular, mottled radiolucency at the cervical third of #9. The canal outline can be traced through the lesion and the lesion shifts with the angle. Limited-field CBCT: lesion reaches into the coronal third of the root, involving 90–180° of the circumference, and has not entered the canal.",
"sections":[
 S(1,[Q("How do you tell this apart from internal resorption on radiographs?",["Canal outline visible through the lesion","Lesion moves with the tube angle (shift technique)","Internal resorption is smooth, centred on the canal and stays put"],["S04-014"]),
      Q("Is CBCT justified in pregnancy?",["Imaging with a clear indication is acceptable; use ALADAIP and the smallest field","CBCT is how you classify external cervical resorption in 3D","The AAOMR no longer recommends routine lead aprons or thyroid collars for dental imaging; follow state rules"],["S01-007","S04-013"])],
   "Should she wear a lead apron for the scan?"),
 S(2,[Q("The pulp tests normal. Is that expected?",["Yes: the pericanalar resorption-resistant sheet often protects the pulp until late","Normal pulp responses are common in external cervical resorption"],["S04-018"]),
      Q("Why does it bleed on probing?",["Granulation tissue fills the resorptive defect"],[])],
   "What other cause of a pink tooth would you consider?"),
 S(3,[Q("How does pregnancy affect your treatment?",["The second trimester is the best time for necessary treatment","Local anesthetic with epinephrine is safe","Position her tilted to the left to avoid supine hypotension"],["S03-017"]),
      Q("What analgesics are safe?",["Acetaminophen is preferred","Avoid NSAIDs from 20 weeks onward","Avoid tetracyclines"],["S03-017","S07-027"])],
   "How does gestational diabetes change your scheduling?"),
 S(4,[Q("What is your diagnosis?",["Normal pulp","Normal apical tissues","External cervical resorption, Heithersay class 3 (into the coronal third of the root)"],["S04-001","S04-012"]),
      Q("Classify it using the 3D system.",["Height 2: into the coronal third of the root, below the bone crest","Circumferential spread: B means more than 90° and up to 180°","Proximity to the canal: d means confined to dentin","Example: 2Bd in the Patel 3D system"],["S04-013"])],
   "What are the Heithersay classes?"),
 S(5,[Q("What caused this resorption?",["Predisposing factors: trauma, orthodontics and internal bleaching","Hydrogen peroxide can pass through cervical dentin to the PDL","Often more than one factor"],["S08-016","S05-021","S04-018"]),
      Q("What are the two requirements for root resorption to start?",["Damage to the protective cementum or precementum","A stimulus that sustains the clastic cells"],["S05-021"])],
   "Why does bleaching with heat increase the risk?"),
 S(6,[Q("What treatment do you recommend, and when?",["External repair: flap, curettage, 90% trichloroacetic acid, restoration with glass ionomer or composite","Do it during the second trimester or soon after delivery, since the lesion can progress","Root canal treatment only if the pulp becomes involved or the repair requires it"],["S06-031","S04-018"]),
      Q("What are the alternatives?",["Internal approach through the canal","Intentional replantation","Extraction, or monitoring if treatment is not feasible"],["S06-034"])],
   "When would you choose not to treat at all?"),
 S(7,[Q("How does trichloroacetic acid help?",["Causes coagulation necrosis of the resorptive tissue","Reaches into channels that curettage misses"],["S06-031"]),
      Q("Is lidocaine safe in pregnancy?",["Yes, at normal doses","Avoid excessive doses; aspirate"],["S03-015"])],
   "Which local anesthetics would you avoid in pregnancy?"),
 S(8,[Q("During curettage, you expose the pulp. What do you do?",["Pulp cap or pulpotomy with a calcium silicate if the pulp is healthy","Or proceed to root canal treatment"],["S06-019","S06-022"]),
      Q("What complications could follow the surgery?",["Gingival recession","Recurrence of the resorption","Pulp necrosis"],[])],
   "How would you restore the defect?"),
 S(9,[Q("What is the prognosis?",["Class 3 success about 78%, class 4 about 12.5% (Heithersay 1999)","About 86% survived 5 years; spread over 180 degrees did worse, and Heithersay class did not predict survival (Patel 2026)","Better when caught early"],["S09-016","S09-027"]),
      Q("What makes resorption more likely to recur?",["Incomplete removal of resorptive tissue","Continued exposure to predisposing factors"],["S09-027"])],
   "How does the 3D classification help with prognosis?"),
 S(10,[Q("How would you follow her?",["Clinical and radiographic review at 6 months and 1 year, then yearly","CBCT if recurrence is suspected"],["S04-018"]),
       Q("What signs suggest recurrence?",["New pink spot","Bleeding on probing","New radiolucency"],[])],
   "When is it safe to take a follow-up CBCT for this patient?")]})

# ---------------- Case 6
cases.append({"id":"m06","title":"Upper molar with facial swelling and fever","teeth":"#14",
"patient":"46-year-old man",
"cc":"\"My face has been swelling since yesterday and I feel hot.\"",
"history":"Atrial fibrillation on apixaban. Penicillin allergy: hives and throat swelling as a child. Smokes 10 cigarettes a day.",
"exam":"Temperature 38.6 °C. Diffuse, firm swelling of the left cheek extending toward the lower eyelid. Mouth opening 35 mm. Swallowing and breathing normal. #14 has a deep mesial restoration. Probing 3 mm.",
"tests":"#14: no response to cold or EPT. Percussion: very tender. Palpation: tender buccal vestibule. #13 and #15: normal.",
"images":"Periapical radiograph: deep mesial restoration near the pulp; periapical radiolucency at the mesiobuccal root. Limited-field CBCT: periapical lesion at the mesiobuccal and palatal roots, thickened sinus floor mucosa above #14, an untreated MB2 canal anatomy.",
"sections":[
 S(1,[Q("What does the CBCT add here?",["Lesions at posterior maxillary roots are often hidden on periapicals","Shows sinus mucosal thickening from the tooth","Shows MB2 anatomy"],["S01-008","S01-013"]),
      Q("Does the sinus finding change your plan?",["Odontogenic sinusitis: treat the tooth first","The sinus usually resolves after endodontic treatment"],["S04-008"])],
   "How often do maxillary first molars have an MB2 canal?"),
 S(2,[Q("Which findings show this infection is spreading?",["Fever","Diffuse swelling toward the eye","Trismus would also count; check swallowing and breathing"],["S07-016"]),
      Q("What would make you send him to the emergency department?",["Difficulty breathing or swallowing","Swelling closing the eye or spreading below the jaw","High fever or systemic toxicity"],[])],
   "How does a cellulitis differ from an abscess on examination?"),
 S(3,[Q("How do you manage his apixaban?",["Do not stop it for incision and drainage or root canal treatment","Use local hemostasis","Consult his physician only for extensive surgery"],["S03-011"]),
      Q("Which antibiotic would you prescribe, given his allergy?",["He had anaphylaxis-type symptoms, so avoid penicillins and cephalosporins","Azithromycin or clindamycin per the ADA 2019 guideline","3–7 days, reassessed at 3 days"],["S07-016","S07-029"])],
   "What is the evidence on smoking and endodontic outcomes?"),
 S(4,[Q("What is your diagnosis?",["Pulp necrosis","Acute apical abscess with spreading infection"],["S04-001"]),
      Q("What is in your differential?",["Periodontal abscess","Sinusitis of non-dental origin","Infection from a neighbouring tooth"],["S04-008"])],
   "How would a periodontal abscess test?"),
 S(5,[Q("What bacteria cause an acute apical abscess?",["Polymicrobial and anaerobe-dominated","Black-pigmented species are linked to swelling and pain"],["S05-010","S05-009"]),
      Q("How does the infection spread to the cheek?",["Through the buccal cortical plate above the buccinator attachment","Into the buccal and canine spaces"],[])],
   "Which antibiotics cover endodontic abscess bacteria best?"),
 S(6,[Q("How do you treat him today?",["Drainage: through the tooth, incision of fluctuant swelling, or both","Pulpectomy and calcium hydroxide","Antibiotics because of fever and spreading swelling","Analgesics"],["S07-016","S06-014"]),
      Q("What is your definitive plan?",["Complete root canal treatment, including MB2","Cuspal coverage restoration","Alternative: extraction"],["S06-017"])],
   "Would you finish the root canal treatment in one visit?"),
 S(7,[Q("Why are antibiotics indicated here but not for a localized abscess?",["Systemic signs mean host defences are not containing the infection","Penicillin added nothing to drainage of a localized abscess"],["S07-017","S07-016","S07-028","S07-029"]),
      Q("How does clindamycin work, and what is its main risk?",["Binds the 50S ribosomal subunit and inhibits protein synthesis","Risk of C. difficile colitis"],["S07-019"])],
   "Why was clindamycin dropped from the AHA 2021 endocarditis recommendations?"),
 S(8,[Q("What if he gets worse after 48 hours?",["Check drainage is adequate","Consider a different antibiotic or referral to hospital","Watch for airway compromise"],[]),
      Q("During treatment, you perforate into the sinus. Is it a problem?",["Small perforations of the sinus usually heal","Avoid pushing material into the sinus"],["S08-014"])],
   "How would you manage NaOCl extruding into the sinus?"),
 S(9,[Q("What is the prognosis?",["Good for the tooth if the infection resolves and MB2 is treated","Initial treatment with a lesion heals less often than without","Smoking has not clearly been shown to lower healing after RCT, but it raises periodontal and implant risk"],["S09-001","S09-004"]),
      Q("How does a missed MB2 affect prognosis?",["A missed canal is a common cause of persistent disease"],["S07-005"])],
   "What is the 4-year survival of root-filled teeth?"),
 S(10,[Q("When would you see him again?",["Within 24–72 hours to confirm the infection is resolving","Complete treatment, then review at 6 and 12 months"],["S10-004"]),
       Q("How would you judge whether the sinus has healed?",["Resolved symptoms","CBCT only if symptoms persist"],["S04-008","S10-008"])],
   "If the sinus symptoms persist after treatment, who do you refer to?")]})

import sys; sys.path.insert(0,D); from cases2 import more
cases+=more(Q,S)
from cases3 import more3
cases+=more3(Q,S)
from cases4 import more4
cases+=more4(Q,S)
from cases5 import more5
cases+=more5(Q,S)
from cases6 import more6
cases+=more6(Q,S)
from cases7 import more7
cases+=more7(Q,S)
from cases8 import more8
cases+=more8(Q,S)
from followups import F  # job 114: key points and citations for each examiner follow-up
for c in cases:
    for sec in c['sections']:
        if sec['n'] in F.get(c['id'],{}): sec['fkey'],sec['fcites']=[list(x) for x in F[c['id']][sec['n']]]
json.dump(cases,open(os.path.join(D,'cases.json'),'w'),ensure_ascii=False,indent=1)
json.dump(rubric,open(os.path.join(D,'rubric.json'),'w'),ensure_ascii=False,indent=1)
print(len(cases),sum(len(s['questions']) for c in cases for s in c['sections']))

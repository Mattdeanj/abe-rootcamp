# ABE Rootcamp

ABE Rootcamp is a study course for the American Board of Endodontics (ABE) oral exam. It was built for endodontic co-residents and is not for sale. Learning the literature comes first: every part of the course is tied to a curated map of 229 citations, organised by the 10 sections ABE examiners score.

## What's in the course
- **Literature map:** 229 citations. Each one has its finding, when to cite it, the full reference, and how the reference was verified.
- **Flashcards:** spaced repetition in three directions (finding → study, study → finding, situation → study), plus multiple-choice tests.
- **Lessons:** 21 visual lessons, each with a figure, a table, "Check yourself" questions and a citation deck.
- **Radiograph drill:** 20 schematic films.
- **Case drills:** 31 short scenarios where you pick the citations that support the answer.
- **Mock oral exam:** 30 full cases in the ABE format, with 10 sections and 2–3 questions each plus an examiner follow-up (601 questions in total).
  - Answers are spoken or typed. Claude grades each section 0–3; self-grading is available when Claude grading isn't.
  - **Full exam day:** three timed 30-minute sessions with an examiner voice and a combined report.
- **Rapid fire:** name the study for a finding within 20 seconds.
- **Summaries:** printable one-page summaries for each section.

## Repository layout
| Folder | Contents |
| --- | --- |
| `citation-trainer/` | The web app: `index.html` plus the data files it loads (`citations.json`, `lessons.json`, `cases.json`, `exam_cases.json`, `rubric.json`, `xray.json`). |
| `literature-map/` | The master citation dataset (`abe_literature_map.json` and `.csv`). |
| `course-build/` | Build scripts: `lessons_build.py` → `lessons.json`, `xray_build.py` → `xray.json`, `add_citations.py` (look up or add citations; regenerates the map CSV and `citations.json`), and `worklog.md` (backlog and build log). |
| `mock-exam/` | The mock case bank. Edit the cases in `build_bank.py` and `cases2.py`–`cases5.py`, then run `build_bank.py` to write `cases.json` and `rubric.json`, and copy `cases.json` to `citation-trainer/exam_cases.json`. |

The build scripts use absolute paths under `/mnt/project-files/` (the working folder where the course is built). To run them somewhere else, change the paths at the top of each script.

## Running it
The app is written for Claude Artifacts, which provide its database (progress per person), sign-in, Claude grading, dictation and text-to-speech. The published copy is the "ABE Rootcamp" artifact. When the page is opened as a plain file, progress falls back to the browser's localStorage. Grading and voice need the artifact runtime.

## Adding an article
1. Check whether it's already there: `python3 course-build/add_citations.py check "<surname>" <year> <title word>`.
2. Add new ones: `python3 course-build/add_citations.py add new_rows.json`.
3. Work the new citation into the lessons, case drills and mock cases that it supports.
4. Rebuild and republish.

## Sources and limits
- Content is drawn from published literature and the AAE, ESE, IADT, ADA and AHA guidelines.
- References were checked against Blicher's *Endodontics Review* bibliography or a web source. Four older references remain unconfirmed and are flagged in the app.
- The mock cases, drills and films are original practice material, not real ABE exam content, and the films are drawings, not radiographs.
- The study guides and PDFs used during development are not included.

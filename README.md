# ABE Rootcamp

ABE Rootcamp is a study course for the American Board of Endodontics (ABE) oral exam. It was built for endodontic co-residents and is not for sale. Learning the literature comes first: every part of the course is tied to a curated map of 255 citations, organised by the 10 sections ABE examiners score.

## What's in the course
- **Literature map:** 255 citations. Each one has its finding, when to cite it, the full reference, and how the reference was verified.
- **Flashcards:** spaced repetition in three directions (finding → study, study → finding, situation → study), with undo, starring, and multiple-choice tests.
- **Lessons:** 27 visual lessons in exam-section order, each with a figure, a table, "Check yourself" questions, a citation deck and links to the drills and mock cases on the same topic.
- **Radiograph drill:** 28 schematic films.
- **Case drills:** 48 short scenarios where you pick the citations that support the answer.
- **Mock oral exam:** 48 full cases in the ABE format, with 10 sections and 2–3 questions each plus an examiner follow-up (961 questions in total). A **Section sprint** (#sprint) pulls about 8 questions from different cases on your two weakest exam sections, with self-scoring and a deck of the missed citations. Every case also opens as a printable **answer sheet** or in **examiner mode** (#casesheet/<id>[/examiner]) so a co-resident can ask the questions and score each section.
  - Answers are spoken or typed. Claude grades each section 0–3; self-grading is available when Claude grading isn't. Every graded answer has a model answer.
  - **Full exam day:** three timed 30-minute sessions with an examiner voice and a combined report.
- **Rapid fire:** name the study for a finding within 20 seconds.
- **Listen:** hands-free audio review. You hear a finding, get a few seconds to name the study, then hear the answer.
- **Memory pictures:** 21 classic studies carry an illustrated memory picture (Matt's own study images). It shows on the flashcard answer, in the citation details, in the lesson that cites the study, and All citations can be filtered to them.
- **Picture quiz:** the memory pictures with the name hidden; name the study, then check yourself. Missed ones can be drilled as flashcards.
- **Summaries:** one-page summaries for each section, to print or save.
- **Search and citation details:** search every citation, lesson, case and film (press `/`). Any study name opens its details and a list of where it comes up.
- **Exam date and pace:** set the exam date in Settings; Home counts down and checks the daily new-card pace against it.
- **Progress:** readiness by exam section (cards, lessons read, mock scores), cards you keep missing, and activity.

## Repository layout
| Folder | Contents |
| --- | --- |
| `citation-trainer/` | The web app: `index.html` plus the data files it loads (`citations.json`, `lessons.json`, `cases.json`, `exam_cases.json`, `rubric.json`, `xray.json`, `pics.json`) and `img/` (memory pictures, one WebP per citation id; `pics.json` maps id to alt text). |
| `literature-map/` | The master citation dataset (`abe_literature_map.json` and `.csv`). |
| `course-build/` | Build scripts: `lessons_build.py` → `lessons.json`, `xray_build.py` → `xray.json`, `add_citations.py` (look up or add citations; regenerates the map CSV and `citations.json`), `validate.py` (consistency check), and `worklog.md` (backlog and build log). |
| `mock-exam/` | The mock case bank. Edit the cases in `build_bank.py` and `cases2.py`–`cases5.py`, then run `build_bank.py` to write `cases.json` and `rubric.json`, and copy both to `citation-trainer/` (`cases.json` becomes `exam_cases.json`). |
| `tests/` | `smoke.js`: opens every view at desktop and phone width and walks the main flows. |

All scripts find the repository from their own location, so they run from any folder.

## Checking a change
```
python3 course-build/validate.py   # every citation id resolves, files in sync, figures well-formed
node tests/visuals.js              # image sizes and dimensions; real films carry no metadata
node tests/smoke.js                # needs Playwright with Chromium
```
The same checks run on GitHub for every push (`.github/workflows/check.yml`).

## Running it
The app is written for Claude Artifacts, which provide its database (progress per person), sign-in, Claude grading, dictation, text-to-speech and file saving. The published copy is the "ABE Rootcamp" artifact. To try it locally, serve the folder (`python3 -m http.server -d citation-trainer`) and open the page: progress then stays in the browser's localStorage, grading falls back to self-marking, and Listen runs on a timer without the voice.

## Adding an article
1. Check whether it's already there: `python3 course-build/add_citations.py check "<surname>" <year> <title word>`.
2. Add new ones: `python3 course-build/add_citations.py add new_rows.json`.
3. Work the new citation into the lessons, case drills and mock cases that it supports.
4. Run `python3 course-build/validate.py`, then republish.

## Adding a real radiograph
A film in the radiograph drill can carry a de-identified patient radiograph next to its drawing. The drill then shows a **Real film** layer first, labelled "De-identified patient radiograph, used for teaching", and the drawing with its findings overlay stays as the answer key.
1. Use only radiographs you have permission to use for teaching. Export DICOM to JPEG or PNG first.
2. Crop out names, dates of birth, chart numbers, clinic names and dates burned into the image. The script can't see these.
3. Pick the film it matches (`x01`-`x28`, listed in `citation-trainer/xray.json`) and write alt text that describes the film the way the drill's other films do.
4. Run `python3 course-build/add_real_film.py x03 path/to/film.jpg "Alt text." --checked-for-names`. It writes `citation-trainer/img/films/real/x03.webp` (grayscale, at most 900 x 1200 px, under 170 KB, with all metadata removed) and adds `films.x03.real` to `visuals.json`. `--remove` in place of the file takes it out again.
5. Run `node tests/visuals.js`, then republish.

## Sources and limits
- Content is drawn from published literature and the AAE, ESE, IADT, ADA and AHA guidelines.
- References were checked against Blicher's *Endodontics Review* bibliography or a web source. Four older references remain unconfirmed and are flagged in the app.
- Lesson text and figures only state numbers that appear in the literature map.
- The mock cases, drills and films are original practice material, not real ABE exam content, and the films are drawings, not radiographs, except where a film has a Real film layer (see above).
- The study guides and PDFs used during development are not included.

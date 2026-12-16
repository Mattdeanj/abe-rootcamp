#!/usr/bin/env bash
# Run the same checks as the GitHub "Check course" workflow, before pushing.
# Usage: bash course-build/check_all.sh   (NODE_PATH must point at a playwright install)
set -euo pipefail
cd "$(dirname "$0")/.."
python3 course-build/validate.py
# The builds must reproduce the data files as they are now (committed or not), as CI checks after commit.
sums(){ find citation-trainer mock-exam literature-map \( -name '*.json' -o -name 'finding_checks.md' \) -type f -print0 | sort -z | xargs -0 md5sum; }
before=$(sums)
python3 course-build/lessons_build.py >/dev/null
python3 course-build/xray_build.py >/dev/null
python3 course-build/case_films.py >/dev/null
python3 mock-exam/build_bank.py >/dev/null
python3 course-build/finding_checks.py report >/dev/null
after=$(sums)
if [ "$before" != "$after" ]; then diff <(echo "$before") <(echo "$after") || true; echo "Build scripts do not reproduce the data files (listed above). Rebuild, then copy mock-exam/cases.json to citation-trainer/exam_cases.json if the case bank changed."; exit 1; fi
node tests/rapid_names.js
node tests/search.js
node tests/leaks.js
node tests/smoke.js
node tests/figure_contrast.js
echo "All CI checks passed locally."

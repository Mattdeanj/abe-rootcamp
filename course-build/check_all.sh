#!/usr/bin/env bash
# Run the same checks as the GitHub "Check course" workflow, before pushing.
# Usage: bash course-build/check_all.sh   (NODE_PATH must point at a playwright install)
set -euo pipefail
cd "$(dirname "$0")/.."
python3 course-build/validate.py
python3 course-build/lessons_build.py >/dev/null
python3 course-build/xray_build.py >/dev/null
python3 course-build/case_films.py >/dev/null
python3 mock-exam/build_bank.py >/dev/null
git diff --exit-code -- citation-trainer mock-exam || { echo "Build scripts do not reproduce the committed data (see diff above)"; exit 1; }
node tests/rapid_names.js
node tests/smoke.js
node tests/figure_contrast.js
echo "All CI checks passed locally."

#!/bin/sh
# Runs the controls of PROOF.md; exits non-zero if one fails.  usage: [PYTHON=python3] [CXX=c++] sh run_all.sh   (about 15 seconds, no packages)
# If nauty's geng (or nauty-geng) is installed, the graphs with 8 vertices are checked too; for 9 and 10 vertices see logs/.
cd "$(dirname "$0")" || exit 1
PY=${PYTHON:-python3}; CC=${CXX:-c++}; mkdir -p logs; rc=0
"$CC" -std=c++14 -O2 -o centres centres.cpp || { echo "compilation failed"; exit 1; }
: > logs/labelled.log
for n in 4 5 6 7; do ./centres labelled $n >> logs/labelled.log 2>&1 || rc=1; done; cat logs/labelled.log
G=$(command -v geng || command -v nauty-geng || true)
if [ -n "$G" ]; then
  "$G" -q 8 > logs/n8.g6 && [ "$(wc -l < logs/n8.g6)" -eq 12346 ] && ./centres stdin < logs/n8.g6 || rc=1; rm -f logs/n8.g6
else echo "geng not found: the run for 8 vertices is skipped"; fi
"$PY" -O check_lemmas.py > logs/check_lemmas.log 2>&1 || rc=1; cat logs/check_lemmas.log
[ $rc -eq 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECK FAILED"
exit $rc

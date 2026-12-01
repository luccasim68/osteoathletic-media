#!/bin/bash
cd /home/claude/osteo/engine2
export NODE_PATH=$(npm root -g)
while true; do
  todo=0; did=0
  for n in $(seq 614 653); do
    D=/home/claude/osteo/batch1/OA-$n
    slug=$(python3 -c "import json;print(json.load(open('$D/spec.json'))['slug'])")
    OUT=/home/claude/osteo/final/OA-${n}_${slug}.mp4
    [ -f $OUT ] && continue
    todo=1
    [ -f $D/timing.js ] || continue
    echo "== OA-$n $(date +%T)"
    timeout 900 node rend.js $D video >/dev/null 2>&1 && node rend.js $D cover >/dev/null 2>&1 && python3 build.py mux $D $OUT >/dev/null && rm -f $D/_v.mp4 && rm -rf $D/clips && echo "done OA-$n"
    did=1; break
  done
  [ $todo = 0 ] && { echo ALLDONE; exit; }
  [ $did = 0 ] && sleep 20
done

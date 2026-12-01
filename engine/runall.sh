#!/bin/bash
cd /home/claude/osteo/engine2
export NODE_PATH=$(npm root -g)
for D in /home/claude/osteo/batch1/OA-5*/; do
  D=${D%/}; id=$(basename $D)
  [ -f $D/timing.js ] && [ -f $D/voice.wav ] || continue
  slug=$(python3 -c "import json;print(json.load(open('$D/spec.json'))['slug'])")
  OUT=/home/claude/osteo/final/${id}_${slug}.mp4
  [ -f $OUT ] && continue
  echo "== $id $(date +%T)"
  timeout 900 node rend.js $D video >/dev/null 2>&1 && node rend.js $D cover >/dev/null 2>&1 && python3 build.py mux $D $OUT && rm -f $D/_v.mp4 && echo "done $id"
done
echo ALLDONE

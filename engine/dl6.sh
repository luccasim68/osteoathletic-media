#!/bin/bash
# usage: dl6.sh "614 <url>" ...
cd /home/claude/osteo/engine2
for p in "$@"; do set -- $p; D=../batch1/OA-$1
 curl -sf -o $D/voice.mp3 "$2" && python3 build.py timing $D $D/voice.mp3 >/dev/null && python3 chk.py $D || echo FAIL $1; done

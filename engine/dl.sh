#!/bin/bash
# usage: dl.sh "524 223334_8198..." ...
B=https://d8j0ntlcm91z4.cloudfront.net/user_3In8JjfkaHabK9TIVZdfwodWuxZ
cd /home/claude/osteo/engine2
for p in "$@"; do set -- $p; D=../batch1/OA-$1
 curl -sf -o $D/voice.mp3 "$B/hf_20261129_$2.mp3" && python3 build.py timing $D $D/voice.mp3 >/dev/null && python3 chk.py $D || echo FAIL $1; done

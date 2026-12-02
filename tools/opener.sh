#!/bin/bash
# opener.sh IN OUT : moving opening. Frame 0 unchanged (thumbnail), push-in 1.00->1.12 over 0-3.0s (ease-out), ease back 3.0-3.6s.
IN="$1"; OUT="$2"
Z="if(lt(t,3),1+0.10*(1-pow(1-t/3,3)),if(lt(t,3.6),1+0.10*(1-(t-3)/0.6)*(1-(t-3)/0.6),1))"
ffmpeg -nostdin -v error -y -i "$IN" -filter_complex "[0:v]scale=w='2*trunc(540*($Z))':h='2*trunc(960*($Z))':eval=frame:flags=bicubic,crop=1080:1920:'(iw-1080)/2':'(ih-1920)*0.47',setsar=1,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 18 -c:a copy -movflags +faststart "$OUT"

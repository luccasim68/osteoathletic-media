#!/bin/bash
# opener.sh IN OUT [Y0 Y1] : moving opening without cropping any text.
# Frame 0 unchanged (thumbnail). The picture below the headline zone pushes in to 108 % by 3.0 s (ease-out)
# and eases back by 3.6 s. The top band (series tag, headline, honesty label; y < Y0) stays fixed and blends
# into the zoomed picture between Y0 and Y1 (the empty gap under the headline, measured per reel);
# the zoom is anchored in that gap so the blend edge barely moves. zoompan (not scale+crop: crop keeps the
# first frame size, which silently anchored the zoom at the top-left corner in v1/v2). Audio is copied untouched.
IN="$1"; OUT="$2"; Y0="${3:-620}"; Y1="${4:-740}"; YA=$(( (Y0+Y1)/2 ))
Z="if(lt(t,3),1+0.08*(1-pow(1-t/3,3)),if(lt(t,3.6),1+0.08*(1-(t-3)/0.6)*(1-(t-3)/0.6),1))"
ZI="$(echo "$Z" | sed "s/\\bt\\b/it/g")"
ffmpeg -nostdin -v error -y -i "$IN" -filter_complex "\
[0:v]split[a][b];\
[b]zoompan=z='$ZI':x='iw/2-iw/zoom/2':y='$YA-$YA/zoom':d=1:s=1080x1920:fps=30,setsar=1,format=yuva420p[z];\
color=black:s=1080x1920:d=1,format=gray,geq=lum='clip((Y-'$Y0')*255/('$Y1'-'$Y0')\,0\,255)',loop=-1:size=1:start=0[m];\
[z][m]alphamerge[za];\
[a][za]overlay=shortest=1:format=auto,format=yuv420p[v]" \
-map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 18 -c:a copy -movflags +faststart "$OUT"

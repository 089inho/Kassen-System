#!/bin/bash
# prep_img.sh input output focusX(0-100)  -> 4:5 Hochformat-Ausschnitt, 600x750, JPEG
in="$1"; out="$2"; fx="${3:-50}"
read W H < <(identify -format '%w %h' "$in")
if [ $((W*5)) -gt $((H*4)) ]; then cw=$((H*4/5)); ch=$H; else cw=$W; ch=$((W*5/4)); fi
x=$(( (W-cw)*fx/100 )); y=$(( (H-ch)/2 ))
convert "$in" -auto-orient -crop ${cw}x${ch}+${x}+${y} +repage -resize 600x750 -strip -sampling-factor 4:2:0 -quality 78 -interlace JPEG "$out"
identify -format '%f %wx%h %b\n' "$out"

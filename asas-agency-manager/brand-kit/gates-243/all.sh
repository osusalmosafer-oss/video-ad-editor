export NODE_PATH=$(npm root -g)
for d in gate ga mp; do cd $d; n=$(python3 -c "import json;print(round(json.load(open('conf.json'))['D']*60))"); q=$(((n+3)/4))
for k in 0 1 2 3; do a=$((k*q)); b=$((a+q)); [ $b -gt $n ] && b=$n; node ov.js $a $b & done; wait
for k in 0 1 2 3; do a=$((k*q)); b=$((a+q)); [ $b -gt $n ] && b=$n; python3 r.py run $a $b p$k.mp4 2>/dev/null & done; wait
printf "file 'p0.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; cd ..; python3 snd3.py $d; echo "$d done $(date +%T)"; done

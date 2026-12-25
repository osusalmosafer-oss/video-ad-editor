export NODE_PATH=$(npm root -g)
for d in gate ga mp; do cd $d; n=$(python3 -c "import json;print(round(json.load(open('conf.json'))['D']*60))"); q=$(((n+3)/4))
for k in 0 1 2 3; do a=$((k*q)); b=$((a+q)); [ $b -gt $n ] && b=$n; node ov.js $a $b & done; wait
for k in 0 1 2 3; do a=$((k*q)); b=$((a+q)); [ $b -gt $n ] && b=$n; python3 r.py run $a $b p$k.mp4 2>/dev/null & done; wait
c=$(ls ../cover-1*-$( [ $d = gate ] && echo gates || ([ $d = ga ] && echo guide || echo map) ).png); ffmpeg -v error -y -loop 1 -framerate 60 -t 0.1 -i $c -i p0.mp4 -filter_complex "[0]scale=1080:1920:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,fps=60,trim=end_frame=6,setpts=N/60/TB[c];[1]trim=start_frame=6,setpts=N/60/TB,setsar=1,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0" -r 60 -c:v libx264 -crf 16 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 p00.mp4
printf "file 'p00.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; cd ..; python3 snd3v.py $d; echo "$d done $(date +%T)"; done

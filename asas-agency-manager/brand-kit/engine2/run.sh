# run.sh film : إخراج كامل مع الفحص
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad/f$1; rm -f done.txt ov/p_*
N=$(python3 -c "import json;print(round(json.load(open('conf.json'))['D']*60))"); q=$(((N+3)/4))
for m in ov r; do for k in 0 1 2 3; do a=$((k*q)); e=$((a+q)); [ $e -gt $N ] && e=$N; if [ $m = ov ]; then node ov.js $a $e & else python3 r.py run $a $e p$k.mp4 & fi; done; wait; done
printf "file 'p0.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; if [ -f aud.mp4 ]; then ffmpeg -v error -y -i v.mp4 -i aud.mp4 -map 0:v -map 1:a -c copy -movflags +faststart raw.mp4; else python3 snd.py; fi
ffmpeg -v error -y -i raw.mp4 -vf "fps=2,scale=130:-1,tile=15x3" -frames:v 1 s.png; { ffprobe -v error -show_entries format=duration -of csv=p=0 raw.mp4; ffmpeg -hide_banner -nostats -i raw.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -aE "I:|Peak:" | tail -2; ffmpeg -hide_banner -nostats -i raw.mp4 -vf "scale=270:-1,blackdetect=d=0.05" -an -f null - 2>&1 | grep -a black_start; } > chk.txt
ffmpeg -v error -y -i raw.mp4 -vf "fps=2,scale=130:-1,tile=15x3" -frames:v 1 s.png; echo ok > done.txt

q=366; for k in 0 1 2 3; do node ov.js $((k*q)) $((k*q+q)) & done; wait
q=366; for k in 0 1 2 3; do python3 r.py run $((k*q)) $((k*q+q)) p$k.mp4 2>/dev/null & done; wait
printf "file 'p0.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; python3 snd.py
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv=p=0 voco-vs-doubletree.mp4; ffmpeg -hide_banner -nostats -i voco-vs-doubletree.mp4 -vf blackdetect=d=0.05 -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|^ +I:|Peak:"; ffmpeg -v error -y -i voco-vs-doubletree.mp4 -vf "fps=1.5,scale=190:-1,tile=11x4" -frames:v 1 s.png; echo done

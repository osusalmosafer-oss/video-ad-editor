export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome; cd ../mja; rm -rf les3/renders; R(){ node motion/render.js les3 range $1 $2 --workers 1 --no-encode </dev/null >/dev/null 2>&1; }
R 0 11.85 & R 11.85 23.7 & R 23.7 35.55 & R 35.55 47.4 & wait
cd ../real; ls ../mja/les3/renders/frames | wc -l
for r in "0 711 a" "711 1422 b" "1422 2133 c" "2133 2844 d"; do set -- $r; python3 lesq3.py $1 $2 h/n3q_$3.mp4 2>/dev/null & done; wait
ffmpeg -v error -y -loop 1 -framerate 60 -t 0.1 -i cover-12-lessons.png -i h/n3q_a.mp4 -filter_complex "[0]scale=1080:1920,format=yuv420p,setsar=1,fps=60,trim=end_frame=6,setpts=N/60/TB[c];[1]trim=start_frame=6,setpts=N/60/TB,setsar=1,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0" -r 60 -c:v libx264 -crf 15 -preset veryfast h/n3q_a0.mp4
for p in a0 b c d; do echo "file 'n3q_$p.mp4'"; done > h/n3q.txt; ffmpeg -v error -y -f concat -safe 0 -i h/n3q.txt -c copy h/lesO.mp4 && python3 lsnds3.py && ffprobe -v error -show_entries stream=nb_frames,duration -of csv lessons-owner.mp4

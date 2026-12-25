while pgrep -f "bash goS.sh" >/dev/null; do sleep 2; done
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome; cd ../mja; rm -rf les2/renders; R(){ node motion/render.js les2 range $1 $2 --workers 1 --no-encode </dev/null >/dev/null 2>&1; }
R 0 9.8 & R 9.8 19.2 & R 19.2 28.4 & R 28.4 37.4 & wait
cd ../real; ls ../mja/les2/renders/frames | wc -l
for r in "0 561 a" "561 1122 b" "1122 1683 c" "1683 2244 d"; do set -- $r; python3 lesq.py $1 $2 h/nq_$3.mp4 2>/dev/null & done; wait
ffmpeg -v error -y -loop 1 -framerate 60 -t 0.1 -i cover-12-lessons.png -i h/nq_a.mp4 -filter_complex "[0]scale=1080:1920,format=yuv420p,setsar=1,fps=60,trim=end_frame=6,setpts=N/60/TB[c];[1]trim=start_frame=6,setpts=N/60/TB,setsar=1,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0" -r 60 -c:v libx264 -crf 15 -preset veryfast h/nq_a0.mp4
for p in a0 b c d; do echo "file 'nq_$p.mp4'"; done > h/nq.txt; ffmpeg -v error -y -f concat -safe 0 -i h/nq.txt -c copy h/lesS.mp4 && python3 lsnds.py && ffprobe -v error -show_entries stream=nb_frames,duration -of csv lessons-sync.mp4

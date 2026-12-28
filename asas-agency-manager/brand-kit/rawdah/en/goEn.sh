export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome; cd ../mja; rm -rf rwe/renders; R(){ node motion/render.js rwe range $1 $2 --workers 1 --no-encode </dev/null >/dev/null 2>&1; }
R 0 12.9 & R 12.9 25.8 & R 25.8 38.7 & R 38.7 51.6 & wait
cd ../real; ls ../mja/rwe/renders/frames | wc -l; df -h . | tail -1
for r in "0 774 a" "774 1548 b" "1548 2322 c" "2322 3096 d"; do set -- $r; python3 rwep.py $1 $2 h/ee_$3.mp4 2>/dev/null & done; wait
node covere.js
ffmpeg -nostdin -v error -y -loop 1 -framerate 60 -t 0.1 -i cover-13e-rawdah.png -i h/ee_a.mp4 -filter_complex "[0]scale=1080:1920,format=yuv420p,setsar=1,fps=60,trim=end_frame=6,setpts=N/60/TB[c];[1]setpts=PTS-STARTPTS,setsar=1,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0" -r 60 -c:v libx264 -crf 18 -preset veryfast h/ee_a0.mp4
for p in a0 b c d; do echo "file 'ee_$p.mp4'"; done > h/ee.txt; ffmpeg -nostdin -v error -y -f concat -safe 0 -i h/ee.txt -c copy h/rwev.mp4 && python3 rsnde.py; rm -rf ../mja/rwe/renders; ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv rawdah-en.mp4; ls -la rawdah-en.mp4; echo ENDEN

export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome; cd ../mja; rm -rf rwd/renders; R(){ node motion/render.js rwd range $1 $2 --workers 1 --no-encode </dev/null >/dev/null 2>&1; }
R 0 11.45 & R 11.45 22.9 & R 22.9 34.35 & R 34.35 45.8 & wait
cd ../real; ls ../mja/rwd/renders/frames | wc -l
for r in "0 687 a" "687 1374 b" "1374 2061 c" "2061 2748 d"; do set -- $r; python3 rwdp.py $1 $2 h/ns_$3.mp4 2>/dev/null & done; wait
ffmpeg -v error -y -loop 1 -framerate 60 -t 0.1 -i cover-13-rawdah.png -i h/ns_a.mp4 -filter_complex "[0]scale=1080:1920,format=yuv420p,setsar=1,fps=60,trim=end_frame=6,setpts=N/60/TB[c];[1]trim=start_frame=6,setpts=N/60/TB,setsar=1,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0" -r 60 -c:v libx264 -crf 15 -preset veryfast h/ns_a0.mp4
for p in a0 b c d; do echo "file 'ns_$p.mp4'"; done > h/ns.txt; ffmpeg -v error -y -f concat -safe 0 -i h/ns.txt -c copy h/rwds.mp4 && python3 rsnds.py && ffprobe -v error -show_entries stream=nb_frames,duration -of csv rawdah-sync.mp4

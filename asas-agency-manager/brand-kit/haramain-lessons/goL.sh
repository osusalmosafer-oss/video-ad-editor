export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
cd ../mja; rm -rf les/renders; for r in "0 10.1 a" "10.1 20.2 b" "20.2 30.3 c" "30.3 39.4 d"; do set -- $r; node motion/render.js les range $1 $2 --workers 1 --no-encode > ../real/hl_$3.log 2>&1 & done; wait
cd ../real; ls ../mja/les/renders/frames | wc -l
for r in "0 591 a" "591 1182 b" "1182 1773 c" "1773 2364 d"; do set -- $r; python3 lesp.py $1 $2 h/nl_$3.mp4 2>/dev/null & done; wait
for p in a b c d; do echo "file 'nl_$p.mp4'"; done > h/nl.txt; ffmpeg -v error -y -f concat -safe 0 -i h/nl.txt -c copy h/les.mp4 && python3 lsnd.py && ffprobe -v error -show_entries stream=nb_frames,duration -of csv lessons.mp4

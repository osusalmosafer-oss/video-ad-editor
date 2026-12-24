# usage: full.sh proj t1 t2 t3 t4 t5
P=$1; shift; export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
rm -f q_*.log; for i in 1 2 3 4; do a=${!i}; j=$((i+1)); b=${!j}; node motion/render.js $P range $a $b --workers 1 --no-encode > q_$i.log 2>&1 & done; wait
ls $P/renders/frames | grep -c jpg
node motion/render.js $P all --workers 1 2>&1 | tail -1; python3 motion/audio.py $P --no-bed 2>&1 | tail -1
cd $P/renders; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 final-nobed.mp4
ffmpeg -v error -y -i final-nobed.mp4 -vf "fps=1,scale=200:-1,tile=13x3" -frames:v 1 sheet.jpg; echo DONE

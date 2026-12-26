# sheet.sh film ... : لوحة مراجعة
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; a=""; n=0
for f in $@; do ffmpeg -v error -y -i f$f/$f.mp4 -vf "fps=1.35,scale=132:-1,tile=15x3" -frames:v 1 kit/sh_$f.png; a="$a -i kit/sh_$f.png"; n=$((n+1)); echo $f $(sed -n 1p f$f/chk.txt) $(grep -aE "I:|Peak|black" f$f/chk.txt | tr '\n' ' ') $(grep -a h264 f$f/run.log | tail -1); done
[ $n = 1 ] && cp kit/sh_$1.png kit/SH.png || ffmpeg -v error -y $a -filter_complex vstack=$n kit/SH.png

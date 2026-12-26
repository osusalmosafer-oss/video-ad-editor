cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
while [ ! -f kit/q4.done ]; do sleep 2; done
xargs -P 4 -L 1 bash kit/cut.sh < kit/cuts3.txt > kit/cut3.log 2>&1
ffmpeg -v error -y -ss 2.2 -t 1.0 -i cn/raw/05.mp4 -an -vf "setpts=(PTS-STARTPTS)/.21,crop=720:500:0:0,minterpolate=fps=60:mi_mode=mci:mc_mode=obmc:me=hexbs,scale=1080:750:flags=lanczos,unsharp=5:5:0.6,setsar=1,pad=1080:1920:0:0:0x1B2450" -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p f31/cl/haram.mp4
ffmpeg -v error -y -ss 7.5 -i cn/raw/04.mp4 -frames:v 1 -vf scale=1080:1920 f31/cl/end.png; ffmpeg -v error -y -ss 1.5 -i n3/raw/02.mp4 -frames:v 1 -vf scale=1080:1920 f32/cl/end.png
for f in 31 32; do (cd f$f; rm -f ov/p_*; n=$(python3 -c "exec(open('cfg.py').read());print(len(S))"); for i in $(seq 0 $((n-1))); do python3 r.py pre $i; done); bash kit/run.sh $f > f$f/run.log 2>&1; done; echo ok > kit/q5.done

cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
while [ ! -f kit/q5.done ]; do sleep 2; done
xargs -P 4 -L 1 bash kit/cut.sh < kit/cuts4.txt > kit/cut4.log 2>&1
ffmpeg -v error -y -ss 9.5 -i n4/raw/07.mp4 -frames:v 1 -vf scale=1080:1920 f33/cl/end.png
for f in 33; do (cd f$f; rm -f ov/p_*; for i in 0 1 2 3 4 5 6; do python3 r.py pre $i; done); bash kit/run.sh $f > f$f/run.log 2>&1; done; echo ok > kit/q6.done

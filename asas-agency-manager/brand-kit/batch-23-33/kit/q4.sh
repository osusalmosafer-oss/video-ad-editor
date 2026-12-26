cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
xargs -P 2 -L 1 bash kit/cut.sh < kit/cuts2.txt > kit/cut2.log 2>&1
ffmpeg -v error -y -i f29/cl/rev0.mp4 -vf "scale=1080:1920,reverse" -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p f29/cl/rev.mp4; cp f29/cl/rev.mp4 f30/cl/; cp f30/cl/part0.mp4 f30/cl/part.mp4
ffmpeg -v error -y -i f30/cl/part0.mp4 -i f30/cl/full.mp4 -filter_complex "[0]crop=1080:956:0:560[a];[1]crop=1080:956:0:560[b];[a]pad=1080:964:0:0:white[a1];[a1][b]vstack,scale=1080:1920,trim=0:4,setpts=PTS-STARTPTS" -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p f30/cl/split.mp4
ffmpeg -v error -y -ss 39.5 -i hc/raw/09.mp4 -frames:v 1 -vf scale=1080:1920 f29/cl/end.png; cp f29/cl/end.png f30/cl/
while [ ! -f kit/q3.done ]; do sleep 2; done
for f in 29 30; do (cd f$f; rm -f ov/p_*; n=$(python3 -c "exec(open('cfg.py').read());print(len(S))"); for i in $(seq 0 $((n-1))); do python3 r.py pre $i; done); bash kit/run.sh $f > f$f/run.log 2>&1; done; echo ok > kit/q4.done

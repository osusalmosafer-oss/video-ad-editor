cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
while [ ! -f kit/q2.done ]; do sleep 2; done
(cd lib; python3 zoom.py 21.44215 39.85187 26000 420 3.4 wirgan-zoom 20; python3 zoom.py 21.407782 39.81849 26000 420 3.4 voco-zoom -16)
x(){ ffmpeg -v error -y -i lib/out/$1.mp4 -an -vf "setpts=(PTS-STARTPTS)/$2,fps=60" -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p f27/cl/$3.mp4; }
x makkah-high 1.6 high; x jabal-omar-zoom 1.55 omar; x doubletree-zoom 1.55 dt; cp lib/out/wirgan-zoom.mp4 f27/cl/wi.mp4; cp lib/out/voco-zoom.mp4 f27/cl/voco.mp4; cp lib/out/haram-from-above-sunrise.mp4 f27/cl/sun.mp4
for f in 27 28; do (cd f$f; rm -f ov/p_*; n=$(python3 -c "exec(open('cfg.py').read());print(len(S))"); for i in $(seq 0 $((n-1))); do python3 r.py pre $i; done); bash kit/run.sh $f > f$f/run.log 2>&1; done; echo ok > kit/q3.done

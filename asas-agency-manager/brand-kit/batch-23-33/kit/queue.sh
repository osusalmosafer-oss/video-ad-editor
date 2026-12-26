cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
while [ ! -f f23/done.txt ]; do sleep 2; done
for f in 25 24 26; do (cd f$f; rm -f ov/p_*; n=$(python3 -c "exec(open('cfg.py').read());print(len(S))"); for i in $(seq 0 $((n-1))); do python3 r.py pre $i; done); bash kit/run.sh $f > f$f/run.log 2>&1; done

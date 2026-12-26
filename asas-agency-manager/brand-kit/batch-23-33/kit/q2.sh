cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
while pgrep -f kit/queue.sh >/dev/null; do sleep 2; done
bash kit/run.sh 23 > f23/run.log 2>&1
(cd lib; timeout 900 python3 fly.py jo.json run ../f25/cl/fly.mp4); (cd f25; python3 r.py pre 0; cd ..; bash kit/run.sh 25 > f25/run.log 2>&1)
echo Q2 > kit/q2.done

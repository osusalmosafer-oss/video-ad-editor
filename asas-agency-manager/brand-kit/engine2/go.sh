# go.sh film : تجهيز وإخراج وغلاف
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad/f$1; rm -f ov/p_* seg/*; n=$(python3 -c "exec(open('cfg.py').read());print(len(S))"); for i in $(seq 0 $((n-1))); do python3 r.py pre $i & [ $((i%3)) = 2 ] && wait; done; wait; cd ..; bash kit/run.sh $1 > f$1/run.log 2>&1; bash cov.sh f$1/raw.mp4 f$1/cover.png f$1/$1.mp4 >> f$1/run.log; python3 - $1 <<'LEN' && echo ok > f$1/ready || echo short > f$1/bad
import json,subprocess,sys
f=sys.argv[1];D=json.load(open(f'f{f}/conf.json'))['D'];v=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',f'f{f}/{f}.mp4'],capture_output=True,text=True).stdout.strip().split(',')[0]);sys.exit(0 if abs(v-D)<.4 else 1)
LEN

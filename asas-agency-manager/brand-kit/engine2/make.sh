# make.sh film : من القص إلى الملف النهائي
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; f=$1; rm -f f$f/ready f$f/done.txt
case $f in 25|25v) bash kit/go.sh $f; exit;; esac # الصورة الجوية جاهزة، بلا قص
python3 kit/sync.py $f
python3 kit/fallback.py $f
xargs -P 4 -L 1 bash kit/cut.sh < f$f/cuts.txt > f$f/cut.log 2>&1
for c in $(cat f$f/blur.txt); do python3 kit/faceblur.py f$f/cl/$c.mp4 f$f/cl/t.mp4 .45 && mv f$f/cl/t.mp4 f$f/cl/$c.mp4; done >> f$f/cut.log 2>&1
python3 - $f <<'P'
import json,sys,subprocess
f=sys.argv[1];i,t,a,b,z1,z2,top=json.load(open(f'f{f}/cover.json'))
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'f{f}/cl/c{i}.mp4' if str(i).isdigit() else f'f{f}/cl/{i}.mp4','-frames:v','1',f'f{f}/cv.png']);subprocess.run(['cp',f'f{f}/cv.png',f'f{f}/cl/end.png']);subprocess.run(['node','kit/cover.js',f'f{f}',a,b,str(z1),str(z2),str(top)])
P
python3 kit/endbg.py $f
if grep -q '"v4": 1' f$f/conf.json; then cp kit/snd4.py f$f/snd.py; cp kit/r4.py f$f/r.py; else cp kit/snd3.py f$f/snd.py; cp kit/r2.py f$f/r.py; fi; bash kit/go.sh $f; rm -rf f$f/ov/*.png

cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
for f in $*; do [ -f f$f/cv.png ] && [ -f f$f/cover.json ] || { echo "تخطي $f"; continue; }
o=$(python3 - $f <<'P'
import json,sys,subprocess
f=sys.argv[1];i,t,a,b,z1,z2,top=json.load(open(f'f{f}/cover.json'));print(subprocess.run(['node','kit/cover.js',f'f{f}',a,b,str(z1),str(z2),str(top)],capture_output=True,text=True).stdout)
P
); [ -n "$o" ] && { echo "$o"; bash cov.sh f$f/raw.mp4 f$f/cover.png f$f/$f.mp4 >/dev/null; }; done

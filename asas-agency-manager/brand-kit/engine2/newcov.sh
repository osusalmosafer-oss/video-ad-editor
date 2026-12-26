# newcov.sh NN clip sec : يغيّر لقطة الغلاف فقط ويعيد تركيبه
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
python3 - $1 $2 $3 <<'P'
import json,sys,subprocess
f,i,t=sys.argv[1:];c=json.load(open(f'f{f}/cover.json'));c[0],c[1]=(int(i) if i.isdigit() else i),float(t);json.dump(c,open(f'f{f}/cover.json','w'),ensure_ascii=False)
_,_,a,b,z1,z2,top=c;subprocess.run(['ffmpeg','-v','error','-y','-ss',t,'-i',f'f{f}/cl/'+('c' if i.isdigit() else '')+f'{i}.mp4','-frames:v','1',f'f{f}/cv.png']);subprocess.run(['node','kit/cover.js',f'f{f}',a,b,str(z1),str(z2),str(top)])
P
bash cov.sh f$1/raw.mp4 f$1/cover.png f$1/$1.mp4; ffmpeg -v error -y -i f$1/$1.mp4 -frames:v 1 -vf scale=300:-1 kit/z1.png

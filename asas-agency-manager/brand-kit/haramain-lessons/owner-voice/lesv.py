# lesv.py 1|2 : يبني نسخة «دروس الحرمين» على تسجيل المالك (rec/ltN.wav بعد tight.py + rec/ltN.txt)
import re,json,sys,os,shutil,subprocess
v=sys.argv[1];W=[(w.rstrip('،,؟?.'),float(a)) for w,a in re.findall(r'(\S+?)@(-?[\d.]+)-',open(f'../rec/lt{v}.txt').read())];L=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'../rec/lt{v}.wav'],capture_output=True,text=True).stdout)
def w(x,n=0):return [a for q,a in W if q.startswith(x)][n]
D=round(L+.9,2);S0=round
q0,q1,e0=w('حمل')-.1,w('ارسل')-.05,w('وللحجز' if v=='2' else 'ولحجز')-.1
S=[(3.65,w('منصة')-.1),(6.25,w('جدول')-.1),(9.07,w('ودروس')-.1),(10.85,w('واللي')-.1),(13.4,w('فاتك')-.1),(17.15,w('والأقوى')-.1),(21.35,[a for q,a in W if q=='مو'][0]-.1),(24.3,w('وتسمع')-.1),(26.68,w('وبأكثر')-.1),(28.95,q0),(32.6,e0)]
I=[(14.75,max(w('فيه'),w('فاتك')+.85)),(18.3,w('اكتب')+.2),(19.45,w('ويطلع')),(22.65,w('الدقيقة')-.1),(25.65,w('بدون')),(34.5,e0+1.0),(35.2,w('الرابط'))]
P=[(0,0)]
for o,n in S:P+=[(o-.3,n-.3),(o+.4,n+.4)]
P+=I+[(37.4,D)];P.sort();P=[(round(a,3),round(b,3)) for a,b in P]
for a,b in zip(P,P[1:]):
    k=(b[0]-a[0])/(b[1]-a[1]);assert b[1]>a[1] and k<2.6,(a,b,k)
json.dump(P,open(f'lesmap{v}.json','w'));n=f'les4{v}';B='../mja/'+n+'/';shutil.rmtree(B,ignore_errors=True);shutil.copytree('../mja/les2',B,ignore=shutil.ignore_patterns('renders'))
mp=lambda t:next(a[0]+(b[0]-a[0])*(t-a[1])/(b[1]-a[1]) for a,b in zip(P,P[1:]) if t<=b[1])
open(B+'scenes/map.js','w').write("const P="+json.dumps(P)+";export const mp=t=>{for(let i=1;i<P.length;i++)if(t<=P[i][1]){const a=P[i-1],b=P[i];return a[0]+(b[0]-a[0])*(t-a[1])/(b[1]-a[1])}return P[P.length-1][0]};\n")
R=[(0,q0),(q0,e0),(e0,D)];R=[(round(a,2),round(b,2)) for a,b in R]
T=json.load(open(B+'timeline.json'));T['duration']=D;T['sections'][0]['end']=60
for s,(a,b) in zip(T['scenes'],R):s['start'],s['end']=a,b
json.dump(T,open(B+'timeline.json','w'));p=json.load(open(B+'project.json'));p['name']=n;json.dump(p,open(B+'project.json','w'),ensure_ascii=False)
for f,o,(a,b) in zip('lqe',(0,28.95,32.6),R):
    s=open(B+f'scenes/{f}.js').read();s="import {mp} from './map.js';\n"+s;s=re.sub(r"start:[\d.]+,end:[\d.]+",f"start:{a},end:{b}",s,count=1);assert s.count('draw(t,lt,ctx){')==1
    s=s.replace('draw(t,lt,ctx){',f'draw(t,lt,ctx){{lt=mp(t)-{o};',1)
    if f=='q':
        z=round(mp(q1)-28.95,2);k="title(ctx,'حمّلها مجاناً','صوّر الشاشة وارجع لها',.2,9,lt,{z:130})";assert k in s
        s=s.replace(k,f"title(ctx,'حمّله مجاناً','صوّر الشاشة وارجع لها',.15,{z},lt,{{z:130}});title(ctx,'أرسلها','للي يحب دروس الحرم',{round(z+.05,2)},9,lt,{{z:130}})")
    if f=='e':
        assert 'أرسلها للي يحب دروس الحرم' in s;s=s.replace('أرسلها للي يحب دروس الحرم','احجز فندقك في مكة').replace('ولحجز فندقك في مكة راسلنا على الواتساب','راسلنا على الواتساب')
    open(B+f'scenes/{f}.js','w').write(s)
s=open('lesq3.py').read().replace('les3/',n+'/').replace('lesmap.json',f'lesmap{v}.json').replace('h/n3_',f'h/n4{v}_').replace('t<3.95',f't<{S[0][1]-.35:.2f}').replace('(t-4.0)/.5',f'(t-{S[0][1]-.3:.2f})/.5').replace('(40.45-t)',f'({R[2][0]}-t)');open(f'lesq4{v}.py','w').write(s)
s=open('lsnds3.py').read().replace('D=47.4;',f'D={D};').replace('lesmap.json',f'lesmap{v}.json').replace('../rec/les.m4a',f'../rec/lt{v}.wav').replace('for a,b,at in((2.2,41.4,0.0),(41.4,47.0,40.7)):',f'for a,b,at in((0,{L},0.05),):').replace('h/lesO.mp4',f'h/lesO{v}.mp4').replace('lessons-owner.mp4',f'lessons-owner-{v}.mp4');open(f'lsnds4{v}.py','w').write(s)
N=round(D*60);c=[round(D*i/4,2) for i in range(5)];g=[N*i//4 for i in range(5)]
open(f'goL4{v}.sh','w').write(f'''export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome; cd ../mja; rm -rf {n}/renders; R(){{ node motion/render.js {n} range $1 $2 --workers 1 --no-encode </dev/null >/dev/null 2>&1; }}
'''+' '.join(f'R {c[i]} {c[i+1]} &' for i in range(4))+f''' wait
cd ../real; ls ../mja/{n}/renders/frames | wc -l
'''+' '.join(f'python3 lesq4{v}.py {g[i]} {g[i+1]} h/n4{v}_{"abcd"[i]}.mp4 2>/dev/null &' for i in range(4))+f''' wait
ffmpeg -v error -y -loop 1 -framerate 60 -t 0.1 -i cover-12-lessons.png -i h/n4{v}_a.mp4 -filter_complex "[0]scale=1080:1920,format=yuv420p,setsar=1,fps=60,trim=end_frame=6,setpts=N/60/TB[c];[1]trim=start_frame=6,setpts=N/60/TB,setsar=1,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0" -r 60 -c:v libx264 -crf 15 -preset veryfast h/n4{v}_a0.mp4
for p in a0 b c d; do echo "file 'n4{v}_$p.mp4'"; done > h/n4{v}.txt; ffmpeg -v error -y -f concat -safe 0 -i h/n4{v}.txt -c copy h/lesO{v}.mp4 && python3 lsnds4{v}.py && ffprobe -v error -show_entries stream=nb_frames,duration -of csv lessons-owner-{v}.mp4
''');print(v,'D',D,'مشاهد',R)

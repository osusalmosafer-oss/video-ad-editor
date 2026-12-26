# sync.py NN : لقطة المالك الأصلية متزامنة مع كلامه. السكتات تُمرَّر بسرعة، والمقاطع الطويلة تُقسم للمعالجة على التوازي
import sys,json,subprocess,os,concurrent.futures as cf
f=sys.argv[1];p=f'f{f}/sync.json'
if not os.path.exists(p):sys.exit()
X="-c:v libx264 -crf 10 -preset veryfast -pix_fmt yuv420p".split();J=[];G={}
def job(src,ss,t,vf,out):
    r=subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{ss:.3f}','-t',f'{t:.3f}','-i',src,'-an','-threads','1','-vf',vf]+X+[out],capture_output=True,text=True,stdin=subprocess.DEVNULL);return r.stderr[-200:]
for s in json.load(open(p)):
    # جودة: بلا توليد إطارات. المضغوط (h264 خفيف) يُنظَّف من المربعات أولاً، والعالي يُصغَّر مباشرة
    q=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=codec_name,width,bit_rate','-of','csv=p=0',s['file']],capture_output=True,text=True).stdout.split('\n')[0].split(',')
    low=q[0]=='h264' and int(q[1])<=1280;big=int(q[1])>=1920
    DN='deblock=filter=weak:block=8,hqdn3d=1:1:3:3,' if low else '';SH='unsharp=3:3:0.15' if big else 'unsharp=5:5:0.55,unsharp=3:3:0.35'
    P=s['P'];c=s['c'];tot=0;G[c]=[];k=0
    def add(ss,t,vf):
        global k_;o=f"f{f}/cl/s{c}_{len(G[c]):02d}.mp4";G[c].append(o);J.append((s['file'],ss,t,vf,o))
    fr=lambda x:round(x*60)/60
    for i,(a,b,o) in enumerate(P):
        pad=0
        if i==0:a2=a-s['lead'];pad=max(0,-a2);a=max(0,a2)
        else:
            g=o-(P[i-1][2]+P[i-1][1]-P[i-1][0]);pb=P[i-1][1]
            if g>.02:
                e=fr(tot+g)-fr(tot);add(pb,a-pb+.1,f"setpts=(PTS-STARTPTS)*{g/(a-pb):.5f},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,tmix=frames=3,fps=60,setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=0:{e:.4f},setpts=PTS-STARTPTS");tot+=g
        if i==len(P)-1:b=max(b,a-pad+s['L']-tot+.1)
        while a<b-.001:
            q=b if b-a<7 else a+5;d=q-a+pad;e=fr(tot+d)-fr(tot)
            add(a,q-a+.25,f"setpts=PTS-STARTPTS,{DN}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos+accurate_rnd+full_chroma_int,crop=1080:1920,{SH},fps=60,setsar=1,tpad=start_duration={pad:.3f}:start_mode=clone:stop_mode=clone:stop_duration=1,trim=0:{e:.4f},setpts=PTS-STARTPTS");tot+=d;pad=0;a=q
with cf.ThreadPoolExecutor(4) as e:
    for x in e.map(lambda j:job(*j),J):
        if x:print(x)
for c,L in G.items():
    l=f'f{f}/cl/s{c}.txt';open(l,'w').write(''.join(f"file '{os.path.basename(o)}'\n" for o in L));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-c','copy',f'f{f}/cl/s{c}.mp4']);[os.remove(o) for o in L];print('sync',f,c,len(L))

# sync.py NN : لقطة المالك الأصلية بقص متزامن مع كلامه (تقريب بسيط بعد كل سكتة محذوفة)
import sys,json,subprocess,os,concurrent.futures as cf
f=sys.argv[1];p=f'f{f}/sync.json'
if not os.path.exists(p):sys.exit()
def one(s):
    P=s['P'];F=[];tot=0;j=0
    for i,(a,b,o) in enumerate(P):
        pad=0
        if i==0:a2=a-s['lead'];pad=max(0,-a2);a=max(0,a2)
        else:
            g=o-(P[i-1][2]+P[i-1][1]-P[i-1][0])
            if g>.02:F.append(f"[v{j}]trim={P[i-1][1]:.3f}:{a:.3f},setpts=(PTS-STARTPTS)*{g/(a-P[i-1][1]):.5f},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,tmix=frames=3,fps=60,setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=0:{g:.3f},setpts=PTS-STARTPTS[o{j}]");j+=1;tot+=g
        if i==len(P)-1:b=max(b,a-pad+s['L']-tot+.1)
        d=b-a+pad;tot+=d
        F.append(f"[v{j}]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,minterpolate=fps=60:mi_mode=mci:mc_mode=obmc:me=hexbs,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1,tpad=start_duration={pad:.3f}:start_mode=clone:stop_mode=clone:stop_duration={d:.3f},trim=0:{d:.3f},setpts=PTS-STARTPTS[o{j}]");j+=1
    n=j;g=f"[0:v]split={n}"+''.join(f'[v{i}]' for i in range(n))+';'+';'.join(F)+';'+''.join(f'[o{i}]' for i in range(n))+f'concat=n={n}:v=1[o]'
    r=subprocess.run(['ffmpeg','-v','error','-y','-i',s['file'],'-filter_complex',g,'-map','[o]','-an','-t',str(s['L']+.05),'-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',f"f{f}/cl/s{s['c']}.mp4"],capture_output=True,text=True);print('sync',f,s['c'],n,r.stderr[-300:])
with cf.ThreadPoolExecutor(3) as e:list(e.map(one,json.load(open(p))))

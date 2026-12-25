import subprocess,numpy as np,cv2,sys
from concurrent.futures import ThreadPoolExecutor
W,H,FPS=1080,1920,30;U='/var/lib/claude-uploads/184f9bda6a46983c.disk/6b5829c5-297038.mp4'
# id, start,end, src, src_in, speed, crop, zoom0,zoom1, gain
S=[('a',0,3.1,'35019531',2,1,None,1.0,1.07,.9),('b',3.1,4.6,'20324052',3,1,None,1.0,1.06,.95),('c',4.6,6.1,'35189218',9,1,None,1.0,1.06,1),('d',6.1,8.2,'17469503',4.6,1.45,None,1.08,1.02,1.0),('i',8.2,9.7,'3309006',6.4,1,None,1.0,1.07,.88),
('f',9.7,11.0,'30187693',0.3,1.3,None,1.02,1.07,.95),('g',11.0,12.2,'36973156',.3,1.5,None,1.0,1.06,.95),('h',12.2,13.5,'35189268',4,1.6,None,1.0,1.06,.95),('j',13.5,14.8,'30187693',7.6,1.3,None,1.0,1.05,.95),
('k',14.8,17.8,'35073303',.2,1,None,1.0,1.10,1),('l',17.8,21.6,'198046',1,1,'crop=608:1080:600:0',1.0,1.09,.5)]
PART=sys.argv[1];NUM=int(sys.argv[2]) if len(sys.argv)>2 else 46
T={'a':(0,3.1,640),'b':(0,1.5,1500),'c':(0,1.5,1380),'d':(.05,2.1,400),'i':(.05,1.5,1440),'f':(0,1.3,1300),'g':(0,1.2,1330),'h':(0,1.3,1330),'j':(0,1.3,1330),'k':(.1,3.0,1490),'m':(.15,3.8,830)}
cap={k:cv2.imread(f'capr/{k}.png',-1).astype(np.float32) for k in T if k!='a'};num={n:cv2.imread(f'capr/n{n}.png',-1).astype(np.float32) for n in range(44,75)} if PART=='a' else {}
BD=cv2.imread('capr/badge.png',-1).astype(np.float32)
def load(s):
    n=round((s[2]-s[1])*FPS)+12;src=s[3] if '/' in s[3] else f'px/{s[3]}.mp4'
    vf=(s[6]+',' if s[6] else '')+f'setpts=(PTS-STARTPTS)/{s[5]},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}'
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(s[4]),'-i',src,'-an','-vf',vf,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    F=np.frombuffer(b,np.uint8).reshape(-1,H,W,3);return F[:round((s[2]-s[1])*FPS)][::-1] if s[0]=='d' else F
yy=np.linspace(0,1,H,dtype=np.float32)[:,None]
def frame(s,F,i):
    n=round((s[2]-s[1])*FPS);u=i/n;z=s[7]+(s[8]-s[7])*u;f=F[min(i,len(F)-1)]
    M=np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]);f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*s[9]
    g=f.mean(2,keepdims=True);f=g+(f-g)*.92;f=f*np.float32([1.03,1.0,.985])  # توحيد لون هادئ
    k=s[0];cy=T.get(k,(0,0,960))[2]/H
    sh=1-.38*np.exp(-((yy-cy)/.17)**2) if k in T and k!='l' else np.ones_like(yy)
    f*=sh[:,:,None]
    for kk in ([k] if k!='l' else ['m']):
        if kk not in T: continue
        a0,a1,y=T[kk];t=i/FPS-a0;d=a1-a0
        if t<0 or t>d: continue
        inn=min(1,t/.28) if not(kk=='a') else min(1,.6+t/.3);inn=1-(1-inn)**3;out=min(1,(d-t)/.14) if kk in 'l' else 1
        al=inn*out if kk in 'akmdi' else min(1,.35+inn);dy=int(round((1-inn)*46));c=cap[kk] if kk!='a' else num[NUM+int(round((1-min(1,(i/FPS)/1.15))**2.2*(74-NUM)))];y0=y-350+dy;p=c[max(0,-y0):min(700,H-y0)];y0=max(0,y0)
        A=p[:,:,3:]/255*al;f[y0:y0+len(p)]=f[y0:y0+len(p)]*(1-A)+p[:,:,:3]*A
    t=s[1]+i/FPS;a=min(1,max(0,(t-.05)/.9))*min(1,max(0,(17.8-t)/.35))  # الشعار المثبت: دخول متدرج، ويختفي قبل شعار النهاية
    a=a*a*(3-2*a)
    if a>0 and s[0]!='l': f[122:380,822:1080]=f[122:380,822:1080]*(1-BD[:,:,3:]/255*a)+BD[:,:,:3]*(BD[:,:,3:]/255*a)
    return f
S=S[:1] if PART=='a' else S[1:]
with ThreadPoolExecutor(4) as x: Fs=list(x.map(load,S))
for s,F in zip(S,Fs): print(s[0],len(F),round((s[2]-s[1])*FPS))
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','rw_%s.mp4'%(NUM if PART=='a' else 'rest')],stdin=subprocess.PIPE)
XF={'k':10,'l':12}
def job(a):
    q,i=a;s=S[q];f=frame(s,Fs[q],i);k=XF.get(s[0],0)
    if i<k:
        p=S[q-1];n=round((p[2]-p[1])*FPS);w=(i+1)/(k+1);f=f*w+frame(p,Fs[q-1],n+i)*(1-w)
    return np.clip(f,0,255).astype(np.uint8).tobytes()
J=[(q,i) for q,s in enumerate(S) for i in range(round((s[2]-s[1])*FPS))]
with ThreadPoolExecutor(4) as x:
    for b in range(0,len(J),24):
        for o in x.map(job,J[b:b+24]): enc.stdin.write(o)
enc.stdin.close();enc.wait()

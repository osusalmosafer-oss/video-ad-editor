# يركب الموشن الشفاف فوق لقطات الحرم الليلية. usage: night.py f0 f1 out | night.py pv t...
import sys,subprocess,numpy as np,cv2,os
W,H,FPS=1080,1920,60;FR='../mja/les3/renders/frames/f_%06d.jpg'
# start,end,clip,in,zoom0,zoom1,ay(0 أعلى),gain
B=[(0,3.65,'40124009',0,1.0,1.06,.5,1),(3.65,6.25,'40124009',2.4,1.06,1.1,.5,1.0),(6.25,10.85,'35189233',0,1.05,1.12,.5,.95),(10.85,13.4,'35170561',0,1.02,1.1,.5,.95),(13.4,17.15,'35189224',.3,1.05,1.12,.5,1.0),(17.15,24.3,'41070641',0,1.1,1.2,.3,1.0),(24.3,26.68,'35189234',0,1.05,1.12,.5,.9),(26.68,28.95,'35170561',2.3,1.05,1.12,.5,.95),(28.95,32.6,'35189233',4.7,1.1,1.16,.5,.5),(32.6,37.4,'35189224',0,1.05,1.1,.5,.34)]
import json;P=json.load(open('lesmap.json'));inv=lambda t:next(a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]) for a,b in zip(P,P[1:]) if t<=b[0]+1e-9)
B=[(round(inv(b[0]),3),round(inv(b[1]),3))+b[2:] for b in B];IRIS={round(inv(x),3):0 for x in(3.65,28.95,32.6)}
BD=cv2.imread('capr/badge.png',-1).astype(np.float32)
io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
class Clip:
    def __init__(s,b,t0):
        s.b=b;s.i=max(0,round((t0-(b[0]-.3))*FPS));w=1080 if b[2] not in('198047','35110842','35743721') else 608
        vf=f'fps={FPS},scale=-2:1920:flags=lanczos,crop=1080:1920'
        s.p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','2','-ss',str(max(0,b[3]+s.i/FPS)),'-i',f'px/{b[2]}.mp4','-an','-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);s.f=None
    def next(s,t):
        r=s.p.stdout.read(W*H*3)
        if len(r)==W*H*3: s.f=np.frombuffer(r,np.uint8).reshape(H,W,3)
        b=s.b;u=(t-b[0])/(b[1]-b[0]);z=b[4]+(b[5]-b[4])*u
        g=cv2.warpAffine(s.f,np.float32([[z,0,W/2*(1-z)],[0,z,H*b[6]*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        g=cv2.GaussianBlur(g,(0,0),1.1);return np.clip(g.astype(np.float32)*b[7]*np.float32([1.04,1.0,.98]),0,255)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];SH=1-.62*np.clip((yy-.6)/.22,0,1)
SHIFT=0;DM=np.clip((np.arange(1180,H,dtype=np.float32)-1220)/220,0,1)[:,None,None]
xx=np.linspace(-1,1,W,dtype=np.float32)[None,:,None];VG=1-.26*np.clip((xx**2*.55+((yy-.45)*2)**2*.5),0,1);_r=np.random.default_rng(3);GR=[np.repeat(_r.normal(0,2.6,(H,W,1)).astype(np.float32),3,2) for _ in range(8)]
def run(f0,f1,emit):
    cl={}
    for f in range(f0,f1):
        t=f/FPS;act=[i for i,b in enumerate(B) if b[0]-.3<=t<b[1]+.3]
        for i in list(cl):
            if i not in act: cl.pop(i).p.kill()
        g=None
        for i in act:
            if i not in cl: cl[i]=Clip(B[i],t)
            q=cl[i].next(t)
            if g is None: g=q;continue
            s0=B[i][0]
            if s0 in IRIS: k=io((t-s0+.2)/.4);g=g*(1-k)+q*k
            else: # الخلفية تلف مع لفّة الجوال
                k=min(1,max(0,(t-s0+.28)/.56));e=4*k**3 if k<.5 else 1-(-2*k+2)**3/2;x=int(round(W*e));v=(12*k*k if k<.5 else 12*(1-k)**2)
                if x>=W: g=q
                elif x>0: g=np.hstack([g[:,x:],q[:,:x]])
                n=int(v*70)
                if n>3: g=cv2.blur(g,(n,1),borderType=cv2.BORDER_REPLICATE)
        lo=g[1180:];sb=cv2.resize(cv2.GaussianBlur(cv2.resize(lo,(270,185),interpolation=cv2.INTER_AREA),(0,0),5.5),(W,H-1180));g=g.copy();DW=DM*(.55 if t<3.95 else 1);g[1180:]=lo*(1-DW)+sb*DW*1.0
        w=io((t-4.0)/.5)
        if w>0: b=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA),(0,0),3.4),(W,H));g=g*(1-w)+b*w
        g=g*(1-w+w*SH)
        m=cv2.imread(FR%f,cv2.IMREAD_UNCHANGED)
        m=m.astype(np.float32);A=m[:,:,3:]/255;g=g*(1-A)+m[:,:,:3]*A
        gl=cv2.resize(cv2.GaussianBlur(cv2.resize(np.maximum(g-150,0),(270,480),interpolation=cv2.INTER_AREA),(0,0),14),(W,H));g=g+gl*.38;g=g*VG+GR[f%8]
        a=io((t-.1)/1.0)*io((40.45-t)/.35)
        if a>0: g[122:380,822:1080]=g[122:380,822:1080]*(1-BD[:,:,3:]/255*a)+BD[:,:,:3]*(BD[:,:,3:]/255*a)
        emit(np.clip(g,0,255).astype(np.uint8),f)
if sys.argv[1]=='pv':
    for t in map(float,sys.argv[2:]):
        f=round(t*FPS)
        if os.path.exists(FR%f): run(f,f+1,lambda g,f:cv2.imwrite(f'h/n3_{f:06d}.png',g))
else:
    f0,f1=int(sys.argv[1]),int(sys.argv[2]);e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
    run(f0,f1,lambda g,f:e.stdin.write(g.tobytes()));e.stdin.close();e.wait()

# يركب الموشن الشفاف فوق لقطات الحرم الليلية. usage: night.py f0 f1 out | night.py pv t...
import sys,subprocess,numpy as np,cv2,os
W,H,FPS=1080,1920,60;FR='../mja/harn/renders/frames/f_%06d.jpg'
# start,end,clip,in,zoom0,zoom1,ay(0 أعلى),gain
B=[(0,3.6,'41070642',9.5,1.2,1.3,0,.8),(3.6,6.8,'198047',0,1.0,1.1,.5,.85),(6.8,9.4,'35110842',0,1.02,1.12,.5,.6),(9.4,14.4,'35155756',0,1.12,1.2,0,.75),(14.4,18.4,'34683762',0,1.05,1.14,.5,.55),(18.4,21.4,'35189260',0,1.0,1.1,.5,.9),
(21.4,25.8,'35189219',0,1.05,1.14,0,.8),(25.8,28.8,'35110842',7,1.12,1.22,.5,.6),(28.8,32.4,'35743721',0,1.0,1.1,.5,1.5),(32.4,35.8,'198047',11,1.0,1.1,.5,.75),(35.8,39.6,'35189219',10,1.0,1.1,.5,.75),(39.6,44.6,'34683762',3.6,1.1,1.2,.5,.42),(44.6,49,'41070642',13.2,1.2,1.28,0,.5)]
IRIS={39.6:(.45,1000),44.6:(.5,960)}
BD=cv2.imread('capr/badge.png',-1).astype(np.float32)
io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
class Clip:
    def __init__(s,b,t0):
        s.b=b;s.i=max(0,round((t0-(b[0]-.3))*FPS));w=1080 if b[2] not in('198047','35110842','35743721') else 608
        vf=f'fps={FPS},scale=-2:1920:flags=lanczos,crop=1080:1920'
        s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(max(0,b[3]+s.i/FPS)),'-i',f'px/{b[2]}.mp4','-an','-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);s.f=None
    def next(s,t):
        r=s.p.stdout.read(W*H*3)
        if len(r)==W*H*3: s.f=np.frombuffer(r,np.uint8).reshape(H,W,3)
        b=s.b;u=(t-b[0])/(b[1]-b[0]);z=b[4]+(b[5]-b[4])*u
        g=cv2.warpAffine(s.f,np.float32([[z,0,W/2*(1-z)],[0,z,H*b[6]*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        g=cv2.GaussianBlur(g,(0,0),1.6);return np.clip(g.astype(np.float32)*b[7]*np.float32([1.12,1.0,.93]),0,255)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];SH=1-.5*np.exp(-((yy-.21)/.13)**2)-.18*np.clip((yy-.7)/.3,0,1)
SHIFT=80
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
            if s0 in IRIS: # نفس دائرة الانتقال في الموشن
                d,cy=IRIS[s0];k=min(1,max(0,(t-s0+d/2)/d));R=2203*(0 if k<=0 else 2**(10*k-10))*1.05+1 if k>0 else 0
                M=np.zeros((H,W),np.uint8);cv2.circle(M,(540,cy+SHIFT),int(R),255,-1,cv2.LINE_AA);M=M[:,:,None].astype(np.float32)/255;g=g*(1-M)+q*M
            else: # الخلفية تلف مع لفّة الجوال
                k=min(1,max(0,(t-s0+.28)/.56));e=4*k**3 if k<.5 else 1-(-2*k+2)**3/2;x=int(round(W*e));v=(12*k*k if k<.5 else 12*(1-k)**2)
                if x>=W: g=q
                elif x>0: g=np.hstack([g[:,x:],q[:,:x]])
                n=int(v*70)
                if n>3: g=cv2.blur(g,(n,1),borderType=cv2.BORDER_REPLICATE)
        g=g*SH
        m=cv2.imread(FR%f,cv2.IMREAD_UNCHANGED)
        m=np.vstack([np.repeat(m[:1],SHIFT,0),m[:-SHIFT]]).astype(np.float32);A=m[:,:,3:]/255;g=g*(1-A)+m[:,:,:3]*A
        a=io((t-3.75)/1.2)*io((44.6-t)/.4)
        if a>0: g[92:350,822:1080]=g[92:350,822:1080]*(1-BD[:,:,3:]/255*a)+BD[:,:,:3]*(BD[:,:,3:]/255*a)
        emit(np.clip(g,0,255).astype(np.uint8),f)
if sys.argv[1]=='pv':
    for t in map(float,sys.argv[2:]):
        f=round(t*FPS)
        if os.path.exists(FR%f): run(f,f+1,lambda g,f:cv2.imwrite(f'h/nv_{f:06d}.png',cv2.resize(g,(324,576),interpolation=cv2.INTER_AREA)))
else:
    f0,f1=int(sys.argv[1]),int(sys.argv[2]);e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
    run(f0,f1,lambda g,f:e.stdin.write(g.tobytes()));e.stdin.close();e.wait()

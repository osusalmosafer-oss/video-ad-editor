# مواجهة: نصفين بخط مائل، ولقطة كل نصف تتبدل بعكس الثاني
import cv2,numpy as np,subprocess,sys
W,H=1080,1920;CT=[0,3.1,6.1,9.1,12.1,14.8];TR=.42
e=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
yy=np.arange(H,dtype=np.float32)[:,None];xx=np.arange(W,dtype=np.float32)[None,:];DV=600-120*yy/H
MR=np.clip(xx-DV+.5,0,1)[:,:,None];LN=np.clip(7.5-np.abs(xx-DV),0,1)[:,:,None]
GM=dict(v1=.95,v2=.8,v3=.76,v4=.95,v5=.92,d1=.95,d2=1,d3=.84,d4=.95,d5=.8)
class R:
    def __init__(s,f):s.c=cv2.VideoCapture(f'cl/{f}.mp4');s.n=-1;s.g=None;s.l=(255*(np.arange(256)/255)**GM[f]).clip(0,255).astype(np.uint8)
    def at(s,n):
        n=max(0,n)
        if n>s.n+40 or n<s.n:s.c.set(1,n);s.n=n-1
        while s.n<n:
            ok,g=s.c.read();s.n+=1
            if ok:s.g=g
            else:break
        return s.l[s.g].astype(np.float32)
C={}
def half(p,i,t):
    f=f'{p}{i+1}'
    if f not in C:C[f]=R(f)
    g=C[f].at(int(round((t-CT[i]+(TR/2 if i else 0))*60)));m=g.mean(2,keepdims=True);return np.clip((m+(g-m)*1.18),0,255)
def side(p,t,d):
    for i in range(5):
        c=CT[i+1]
        if i<4 and abs(t-c)<TR/2:
            k=e((t-c)/TR+.5);A,B=half(p,i,t),half(p,i+1,t);s=int(round(k*H));o=np.empty_like(A);v=int(6*(k*(1-k))*70)|1
            if d>0:o[:H-s]=A[s:];o[H-s:]=B[:s]      # لفوق
            else:o[s:]=A[:H-s];o[:s]=B[H-s:]        # لتحت
            return cv2.blur(o,(1,v))
        if t<c or i==4:return half(p,i,t)
def frame(n):
    t=n/60;R_=side('v',t,1);L_=side('d',t,-1);k=min(1,(t+.22)/.42);x=int((1-k)**3*600);O=np.empty((H,W,3),np.float32);r=np.zeros((H,W,3),np.float32)+np.float32([60,28,18]);l=r.copy()
    r[:,320+x:]=R_[:,:760-x];l[:,:760-x]=L_[:,x:]
    O=l*(1-MR)+r*MR;q=min(1,max(0,(t-.12)/.2));a=LN*(yy<H*q)[:,:,None];O=O*(1-a)+255*a
    return np.clip(O,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for n in map(int,sys.argv[2:]):cv2.imwrite(f'st/a{n:05d}.png',cv2.resize(frame(n),(216,384),interpolation=cv2.INTER_AREA))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n).tobytes())
        p.stdin.close();p.wait()

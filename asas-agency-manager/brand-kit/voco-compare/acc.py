# أكورديون: ثلاث شرائح حية، وكل وحدة تاخذ الشاشة بدورها
import cv2,numpy as np,subprocess,json,sys
W,H=1080,1920;FY=1120;GAP=10
KF=[(0,(1,1,1)),(2.9,(1,1,1)),(3.45,(1,0,0)),(6.3,(1,0,0)),(6.85,(0,1,0)),(10.0,(0,1,0)),(10.55,(0,0,1)),(17.2,(0,0,1)),(17.75,(1,1,1)),(20.8,(1,1,1))]
e=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def wt(t):
    for (a,p),(b,q) in zip(KF,KF[1:]):
        if t<b:k=e((t-a)/(b-a)) if p!=q else 0;v=np.array(p)*(1-k)+np.array(q)*k;return v/v.sum()
    return np.ones(3)/3
# (ملف، بداية العرض في الفيلم، تفتيح)
TR=[[('k1',0,.86),('k2',17.1,.8)],[('q1',0,.84),('q2',6.2,.84),('q3',17.1,.84)],[('s1',0,.72),('s2',9.95,.76),('s3',17.1,.76)]]
LU={g:(255*(np.arange(256)/255)**g*1.03).clip(0,255).astype(np.uint8) for g in(.86,.8,.84,.72,.76)}
class R:
    def __init__(s,f):s.c=cv2.VideoCapture(f'cl/{f}.mp4');s.n=-1;s.g=None
    def at(s,n):
        if n>s.n+30:s.c.set(1,n);s.n=n-1
        while s.n<n:
            ok,g=s.c.read();s.n+=1
            if ok:s.g=g
            else:break
        return s.g
C={}
def clip(i,t):
    f,a,g=[q for q in TR[i] if t>=q[1]-1e-6][-1];
    if f not in C:C[f]=R(f)
    im=cv2.LUT(C[f].at(int(round((t-a)*60))),LU[g]).astype(np.float32);m=im.mean(2,keepdims=True);return (m+(im-m)*1.2)*np.float32([1.02,1,1])
def frame(n):
    t=n/60;w=wt(t);v=np.abs(wt(t+1/60)-w).max();O=np.full((H,W,3),255,np.float32);y=0.
    # الشرائح الخارجية تدخل من الجانبين أول الفيلم
    ed=np.concatenate([[0],np.cumsum(w)*H])
    for i in range(3):
        a,b=ed[i]+(GAP/2 if ed[i]>.5 else 0),ed[i+1]-(GAP/2 if ed[i+1]<H-.5 else 0);a,b=int(round(a)),int(round(b));h=b-a
        if h<2:continue
        g=clip(i,t);off=int(np.clip(FY-h/2,0,H-h));z=1.06-.06*(h/H);s=g[off:off+h]
        dx=0;k=(t+.26-i*.09)/.4
        if k<1:k=max(0,k);dx=int((1-k)**3*W*(1 if i%2==0 else -1))
        if dx:s=cv2.warpAffine(s,np.float32([[1,0,dx],[0,1,0]]),(W,h),borderValue=(60,28,18))
        O[a:b]=s
    if v>.004:O=cv2.blur(O,(1,int(v*900)|1))
    return np.clip(O,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for n in map(int,sys.argv[2:]):cv2.imwrite(f'st/a{n:05d}.png',cv2.resize(frame(n),(216,384),interpolation=cv2.INTER_AREA))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n).tobytes())
        p.stdin.close();p.wait()

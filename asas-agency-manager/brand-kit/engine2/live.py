# live.py in t0 t1 out.mp4 dur z0 z1 cx cy [gamma] : لقطة حية قصيرة تُنظَّف إطاراً بإطار (دمج الجيران) وتُبطَّأ بالتدفق البصري
import sys,cv2,numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor as TP
f,a,b,o=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];d,z0,z1,cx,cy=map(float,sys.argv[5:10]);g=float(sys.argv[10]) if len(sys.argv)>10 else 1;cv2.setNumThreads(1)
c=cv2.VideoCapture(f);fps=c.get(5);c.set(1,round(a*fps));F=[c.read()[1] for _ in range(round((b-a)*fps))];F=[x for x in F if x is not None];n=len(F)
G=[cv2.cvtColor(x,6) for x in F];K=[cv2.ORB_create(2500).detectAndCompute(x,None) for x in G]
def H(i,j):
    M=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,True).match(K[j][1],K[i][1]),key=lambda x:x.distance)[:600];h,q=cv2.findHomography(np.float32([K[j][0][x.queryIdx].pt for x in M]),np.float32([K[i][0][x.trainIdx].pt for x in M]),cv2.RANSAC,1.5);return h if h is not None and q.sum()>80 else None
S=np.diag([1080/F[0].shape[1],1920/F[0].shape[0],1.])
def one(i):
    ref=cv2.resize(F[i],(1080,1920),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);A=ref.copy();W=np.ones((1920,1080,1),np.float32)
    for j in range(max(0,i-6),min(n,i+7)):
        if j==i:continue
        h=H(i,j)
        if h is None:continue
        w=cv2.warpPerspective(F[j],S@h,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT).astype(np.float32);k=np.exp(-cv2.blur(np.abs(w-ref).mean(2),(5,5))/6)[...,None];A+=w*k;W+=k
    X=A/W;X=X+(X-cv2.GaussianBlur(X,(0,0),2.2))*.75+(X-cv2.GaussianBlur(X,(0,0),1))*.4;X=255*(np.clip(X,0,255)/255)**g;m=X.mean(2,keepdims=True);return np.clip(m+(X-m)*1.08,0,255).astype(np.uint8)
with TP(4) as e:Q=list(e.map(one,range(n)))
D=cv2.DISOpticalFlow_create(2);sm=[cv2.resize(cv2.cvtColor(x,6),(540,960)) for x in Q];FL=[(D.calc(sm[i],sm[i+1],None),D.calc(sm[i+1],sm[i],None)) for i in range(n-1)];yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32)
N=round(d*60);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 11 -preset veryfast -pix_fmt yuv420p {o}'.split(),stdin=subprocess.PIPE)
def out(q):
    t=q/(N-1)*(n-1);i=min(n-2,int(t));u=t-i;fa,fb=[cv2.resize(x,(1080,1920))*2 for x in FL[i]];A=cv2.remap(Q[i],xx-fa[...,0]*u,yy-fa[...,1]*u,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);B=cv2.remap(Q[i+1],xx-fb[...,0]*(1-u),yy-fb[...,1]*(1-u),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);X=cv2.addWeighted(A,1-u,B,u,0);z=z0+(z1-z0)*q/N;return cv2.warpAffine(X,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
with TP(4) as e:
    for s in range(0,N,24):
        for X in e.map(out,range(s,min(N,s+24))):p.stdin.write(X.tobytes())
p.stdin.close();p.wait();print(n,N)

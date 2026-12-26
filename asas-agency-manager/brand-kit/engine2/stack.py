# stack.py in t0 t1 out.png [gamma] : يدمج إطارات شبه ثابتة في صورة واحدة أنظف وأوضح (من نفس اللقطة الحقيقية)
import sys,cv2,numpy as np
f,a,b,o=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];g=float(sys.argv[5]) if len(sys.argv)>5 else 1
c=cv2.VideoCapture(f);fps=c.get(5);c.set(1,int(a*fps));F=[]
for _ in range(int((b-a)*fps)):
    ok,m=c.read()
    if ok:F.append(m)
sh=[cv2.Laplacian(cv2.cvtColor(m,6),cv2.CV_64F).var() for m in F];r=int(np.argmax(sh));U=[cv2.resize(m,(1080,1920),interpolation=cv2.INTER_LANCZOS4) for m in F];R=cv2.cvtColor(U[r],6);S=[];o_=cv2.ORB_create(4000);k0,d0=o_.detectAndCompute(R,None);n=0
for i,m in enumerate(U):
    if i==r:S.append(m);continue
    k,d=o_.detectAndCompute(cv2.cvtColor(m,6),None);M=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,True).match(d,d0),key=lambda x:x.distance)[:900]
    H,q=cv2.findHomography(np.float32([k[x.queryIdx].pt for x in M]),np.float32([k0[x.trainIdx].pt for x in M]),cv2.RANSAC,2)
    if H is None or q.sum()<150:continue
    w=cv2.warpPerspective(m,H,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT);S.append(w)
S=np.stack(S).astype(np.float32);ref=U[r].astype(np.float32);D=np.abs(S-ref).mean(3,keepdims=True);W=np.exp(-(cv2.GaussianBlur if 0 else (lambda x:x))(D)/9);X=(S*W).sum(0)/W.sum(0)
X=X+(X-cv2.GaussianBlur(X,(0,0),2.2))*.9+(X-cv2.GaussianBlur(X,(0,0),1))*.5;X=255*(np.clip(X,0,255)/255)**g;m=X.mean(2,keepdims=True);X=m+(X-m)*1.08;print(len(F),len(S),r,round(max(sh)));cv2.imwrite(o,np.clip(X,0,255))

# تثبيت رقم على كل سرير: تتبع نقاط الصورة حول السرير
import cv2,numpy as np,json
def tr(f,key,pt,a,b,R=150):
    c=cv2.VideoCapture(f);F=[]
    while 1:
        ok,g=c.read()
        if not ok:break
        F.append(cv2.cvtColor(cv2.resize(g,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY))
    k0=int(key*60);out={}
    for st in(1,-1):
        p=np.float32(pt)/2;k=k0;out[k]=p.copy();e=min(len(F)-1,int(b*60)) if st>0 else int(a*60)
        while k!=e:
            m=np.zeros((960,540),np.uint8);cv2.circle(m,(int(p[0]),int(p[1])),R//2,255,-1);q=cv2.goodFeaturesToTrack(F[k],120,.004,5,mask=m);d=None
            if q is not None:
                n,s,_=cv2.calcOpticalFlowPyrLK(F[k],F[k+st],q,None,winSize=(25,25),maxLevel=4);r,s2,_=cv2.calcOpticalFlowPyrLK(F[k+st],F[k],n,None,winSize=(25,25),maxLevel=4);g=(s[:,0]>0)&(np.linalg.norm(r-q,axis=2)[:,0]<.8)
                if g.sum()>5:
                    M,_=cv2.estimateAffinePartial2D(q[g],n[g],ransacReprojThreshold=2);d=(M@np.float32([*p,1]))-p if M is not None else np.median((n-q)[g][:,0],0)
            p=p+(d if d is not None else 0);k+=st;out[k]=p.astype(np.float32).copy()
    K=sorted(out);A=np.array([out[k] for k in K])*2;w=np.hanning(9);w/=w.sum()
    for j in(0,1):A[:,j]=np.convolve(np.pad(A[:,j],4,'edge'),w,'valid')
    return {int(k):[round(float(x),1) for x in v] for k,v in zip(K,A)}
KEY=json.load(open('key.json'));json.dump([dict(n=q['n'],at=q['at'],off=q['off'],out=q['out'],p=tr(q['f'],q['key'],q['pt'],q['a'],q['b'],q.get('R',150))) for q in KEY],open('trk.json','w'))
for q in json.load(open('trk.json')):P=q['p'];L=list(P);print(q['n'],P[L[0]],P[L[len(L)//2]],P[L[-1]])

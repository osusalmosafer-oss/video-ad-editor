import cv2,json,numpy as np
D={}
for k in range(4):D.update({int(a):b for a,b in json.load(open(f'fb/h/det{k}.json')).items()})
K=sorted(D);T=[];SC={}
for i in K:
    B=[b for b in D[i] if b[2]>=13 and b[4]>=.45]
    k=cv2.dnn.NMSBoxes([b[:4] for b in B],[b[4] for b in B],.1,.25) if B else []
    used=set()
    for b in sorted([B[j] for j in np.array(k).flatten()],key=lambda b:-b[4]):
        cx,cy=b[0]+b[2]/2,b[1]+b[3]/2;best=None;bd=1e9
        for t in T:
            j=max(t)
            if id(t) in used or not 0<i-j<=24:continue
            q=t[j];ks=sorted(t);v=0
            if len(ks)>2:
                a=ks[-3];v=((q[0]+q[2]/2)-(t[a][0]+t[a][2]/2))/(j-a)
            d=np.hypot(cx-q[0]-q[2]/2-v*(i-j),cy-q[1]-q[3]/2)
            if d<max(16,.8*b[3]) and .5<b[3]/q[3]<2 and d<bd:bd,best=d,t
        if best is None:best={};T.append(best)
        best[i]=np.array(b[:4],float);SC.setdefault(id(best),[]).append(b[4]);used.add(id(best))
def ok(t):
    s=np.array(SC[id(t)]);w=np.median([b[2] for b in t.values()]);return len(t)>=3 and (s.max()>=.7 and np.mean(s)>=.52) and w>=14
T=[t for t in T if ok(t)]
if __name__=='__main__':
    print(len(T),sorted([round(float(np.median([b[2] for b in t.values()]))) for t in T]))
    c=cv2.VideoCapture('f174/raw.mp4');R=[]
    for t0 in(0,2.5,5,7.5,10,11.5,13,14.5,17,19,21,22.5,24,25,26,27,28,29.5,30.5):
        i=round(t0*60);c.set(1,i);_,f=c.read();s=cv2.convertScaleAbs(f[1060:1280],alpha=1.4,beta=8)
        for t in T:
            ks=sorted(t)
            if ks[0]-8<=i<=ks[-1]+8:
                x,y,w,h=[np.interp(i,ks,[t[j][q] for j in ks]) for q in range(4)];cv2.ellipse(s,(int(x+w/2),int(y+h/2-1060)),(int(w*.6),int(h*.6)),0,0,360,(0,0,255),1)
        cv2.putText(s,str(t0),(4,214),0,.6,(0,255,255),2);R.append(s)
    cv2.imwrite('fb/h/o1.png',np.vstack(R[:10]));cv2.imwrite('fb/h/o2.png',np.vstack(R[10:]))

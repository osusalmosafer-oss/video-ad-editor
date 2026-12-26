# pre.py film ... : شريط 10 إطارات لكل لقطة من المصدر قبل الإخراج
import sys,cv2,numpy as np,concurrent.futures as cf
def strip(l):
    f,p,a,d,sp,n=l;c=cv2.VideoCapture(p);R=[]
    for i in range(10):
        c.set(0,1000*(a+d*i/9.2));ok,m=c.read()
        if not ok:m=np.zeros((1280,720,3),np.uint8)
        h,w=m.shape[:2];k=max(96/w,170/h);m=cv2.resize(m,None,fx=k,fy=k,interpolation=3);m=m[(m.shape[0]-170)//2:][:170,(m.shape[1]-96)//2:][:,:96];R.append(m)
    s=np.hstack(R);cv2.putText(s,f'{f} {n}',(3,18),0,.55,(0,255,255),2);return s
L=[]
for f in sys.argv[1:]:
    p=f'f{f}/cuts.txt' if not f.startswith('k') else f'kit/cuts_{f[1:]}.txt'
    for l in open(p):
        x=l.split()
        if x and 'spl/' not in x[1]:L.append((x[0],x[1],float(x[2]),float(x[3]),x[4],x[5]))
with cf.ThreadPoolExecutor(4) as ex:S=list(ex.map(strip,L))
while len(S)%2:S.append(np.zeros_like(S[0]))
cv2.imwrite('kit/PRE.png',np.vstack([np.hstack([S[i],np.zeros((170,12,3),np.uint8),S[i+1]]) for i in range(0,len(S),2)]))

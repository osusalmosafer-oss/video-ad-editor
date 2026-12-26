# look.py out clip[:a:b] … : شريط 12 إطار لكل مقطع مع الثواني
import sys,cv2,numpy as np,concurrent.futures as cf
def st(q):
    p=q.split(':');f=p[0].replace('/','/raw/')+'.mp4';c=cv2.VideoCapture(f);D=c.get(7)/max(1,c.get(5));a,b=(float(p[1]),float(p[2])) if len(p)>1 else (0,D-.1);R=[]
    for i in range(12):
        t=a+(b-a)*i/11;c.set(0,1000*t);ok,m=c.read()
        if not ok:m=np.zeros((1280,720,3),np.uint8)
        h,w=m.shape[:2];k=max(108/w,192/h);m=cv2.resize(m,None,fx=k,fy=k,interpolation=3);m=m[(m.shape[0]-192)//2:][:192,(m.shape[1]-108)//2:][:,:108].copy();cv2.putText(m,f'{t:.1f}',(2,186),0,.45,(0,255,255),1);R.append(m)
    s=np.hstack(R);cv2.putText(s,p[0],(3,16),0,.5,(0,255,0),2);return s
with cf.ThreadPoolExecutor(4) as x:cv2.imwrite(sys.argv[1],np.vstack(list(x.map(st,sys.argv[2:]))))

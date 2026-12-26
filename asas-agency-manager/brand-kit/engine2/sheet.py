# sheet.py out file:t0:t1 ... : ورقة لقطات (6 لكل مقطع)
import cv2,sys,numpy as np
R=[]
for a in sys.argv[2:]:
    f,x,y=a.split(':');c=cv2.VideoCapture(f);d=c.get(7)/c.get(5);x=float(x);y=min(float(y) or d,d-.1);I=[]
    for i in range(8):
        t=x+(y-x)*i/7;c.set(0,t*1000);ok,m=c.read()
        m=cv2.resize(m,(180,320)) if ok else np.zeros((320,180,3),np.uint8);cv2.putText(m,f[-6:-4]+' %.1f'%t,(5,25),0,.7,(0,255,255),2);I.append(m)
    R.append(np.hstack(I))
n=len(R)
if n>4:
    if n%2:R.append(np.zeros_like(R[0]))
    k=len(R)//2;o=np.hstack([np.vstack(R[:k]),np.vstack(R[k:])])
else:o=np.vstack(R)
cv2.imwrite(sys.argv[1],o)

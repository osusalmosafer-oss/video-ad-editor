import cv2,sys,json,numpy as np
cv2.setNumThreads(1);k,n=int(sys.argv[1]),int(sys.argv[2])
import glob
m=[x for x in open('kit/faceblur.py').read().split("'") if x.endswith('.onnx')][0]
c=cv2.VideoCapture('f174/raw.mp4');N=int(c.get(7));out={}
d=cv2.FaceDetectorYN.create(m,'',(640,640),.3,.3,500)
a,b=N*k//n,N*(k+1)//n;c.set(1,a)
for i in range(a,b):
    ok,f=c.read()
    if not ok:break
    if i%4:continue
    r=[]
    for z,W in((2.5,380),(1.5,620)):
        for x0 in range(0,1080,W-90):
            s=f[1040:1040+min(W,560),x0:x0+W];
            if s.shape[1]<120:continue
            s=cv2.convertScaleAbs(cv2.resize(s,None,fx=z,fy=z,interpolation=3),alpha=1.35,beta=8);d.setInputSize((s.shape[1],s.shape[0]));_,g=d.detect(s)
            for q in (g if g is not None else []):r.append([round(float(v),2) for v in(x0+q[0]/z,1040+q[1]/z,q[2]/z,q[3]/z,q[14])])
    out[i]=r
json.dump(out,open(f'fb/h/det{k}.json','w'))

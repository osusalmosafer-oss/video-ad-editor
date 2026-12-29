# facekey.py in out w h t:x:y … : يغبش وجهاً واحداً بمواضع محددة باليد (بأي معدل إطارات)، بدخول وخروج ناعم، ويبقي الصوت
import sys,cv2,numpy as np,subprocess
i,o=sys.argv[1:3];w,h=map(int,sys.argv[3:5]);K=np.array([[float(v) for v in k.split(':')] for k in sys.argv[5:]])
c=cv2.VideoCapture(i);fps=c.get(5);W,H=int(c.get(3)),int(c.get(4));ok,f=c.read();H,W=f.shape[:2]
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {fps} -i - -i {i} -map 0:v -map 1:a -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p -c:a copy {o}'.split(),stdin=subprocess.PIPE)
ym,xm=np.mgrid[0:H,0:W];n=0
while ok:
    t=n/fps;g=min(1,max(0,(t-K[0,0])/.06+1))*min(1,max(0,(K[-1,0]-t)/.06+1))
    if g>0:
        X,Y=(np.interp(t,K[:,0],K[:,j]) for j in(1,2));y0,y1,x0,x1=max(0,int(Y-2*h)),min(H,int(Y+2*h)),max(0,int(X-2*w)),min(W,int(X+2*w))
        s=f[y0:y1,x0:x1].astype(np.float32);b=cv2.GaussianBlur(s,(0,0),max(5,w*.42));m=g*np.clip((1.12-np.sqrt(((xm[y0:y1,x0:x1]-X)/w)**2+((ym[y0:y1,x0:x1]-Y)/h)**2))/.24,0,1)[...,None];f[y0:y1,x0:x1]=s*(1-m)+b*m
    p.stdin.write(f.tobytes());ok,f=c.read();n+=1
p.stdin.close();p.wait()

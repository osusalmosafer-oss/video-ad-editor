# headblur.py in out x y [w h] : يتتبع رأس شخص واحد محدد ويغبشه فقط
import sys,cv2,numpy as np,subprocess
i,o=sys.argv[1:3];x,y=map(int,sys.argv[3:5]);w,h=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (62,78)
c=cv2.VideoCapture(i);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
g=[cv2.cvtColor(f,6) for f in F];P=[(x,y)];tw,th=70,110 # قالب: الرأس والكتف
for q in range(1,len(F)):
    X,Y=P[-1];pad=140;a=cv2.copyMakeBorder(g[q-1],pad,pad,pad,pad,cv2.BORDER_REFLECT);b=cv2.copyMakeBorder(g[q],pad,pad,pad,pad,cv2.BORDER_REFLECT);t=a[Y+pad-60:Y+pad+th,X+pad-tw:X+pad+tw];R=b[Y+pad-75:Y+pad+th+15,X+pad-tw-15:X+pad+tw+15];r=cv2.matchTemplate(R,t,5);yy,xx=np.unravel_index(r.argmax(),r.shape);P.append((X+int(xx)-15,Y+int(yy)-15))
P=np.array(P,float);k=np.ones(9)/9;P=np.stack([np.convolve(np.pad(P[:,j],4,'edge'),k,'valid') for j in(0,1)],1);print(P[0],P[len(P)//2],P[-1])
H,W=F[0].shape[:2];ym,xm=np.mgrid[0:H,0:W];p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 60 -i - -c:v libx264 -crf 11 -preset veryfast -pix_fmt yuv420p {o}'.split(),stdin=subprocess.PIPE)
for f,(X,Y) in zip(F,P):
    y0,y1,x0,x1=max(0,int(Y-2*h)),min(H,int(Y+2*h)),max(0,int(X-2*w)),min(W,int(X+2*w));s=f[y0:y1,x0:x1].astype(np.float32);b=cv2.GaussianBlur(s,(0,0),19);m=np.clip((1.12-np.sqrt(((xm[y0:y1,x0:x1]-X)/w)**2+((ym[y0:y1,x0:x1]-Y)/h)**2))/.24,0,1)[...,None];f[y0:y1,x0:x1]=s*(1-m)+b*m;p.stdin.write(f.tobytes())
p.stdin.close();p.wait()

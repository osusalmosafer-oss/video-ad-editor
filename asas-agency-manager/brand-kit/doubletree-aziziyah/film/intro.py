# المشهد الافتتاحي: درون حقيقي للحرم ← قمر صناعي ← صورة الفندق الحقيقية
import cv2,numpy as np,subprocess,glob
W,H=1080,1920;io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
pr=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p cl/intro.mp4'.split(),stdin=subprocess.PIPE)
def zoom(im,z,cx=540,cy=960):
    M=np.float32([[z,0,540-z*cx],[0,z,960-z*cy]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR if z>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
def radial(im,s): # تمويه تقريب
    if s<.01:return im
    o=np.zeros_like(im,np.float32)
    for k in range(9):o+=zoom(im,1+s*k/8)
    return o/9
FC=cv2.imread('cl/fac.png');h,w=1332,1120;Q=2726/1332
def facade(t): # 0..3 ثوان
    z=1.0+.26*io(t/3.2);ch=1332/z;cw=ch*9/16;cx=495-20*io(t/3);cy=min(1332-ch/2,max(ch/2,760+90*io(t/3)));x=np.clip(cx-cw/2,0,w-cw);y=cy-ch/2
    M=np.float32([[W/cw/Q,0,-x*W/cw],[0,H/ch/Q,-y*H/ch]]);g=cv2.warpAffine(FC,M,(W,H),flags=cv2.INTER_CUBIC).astype(np.float32);m=g.mean(2,keepdims=True);return np.clip((m+(g-m)*1.12)*1.06,0,255)
import json,math
from scipy.interpolate import CubicHermiteSpline
P=json.load(open('../dt/pyr.json'));IM={int(z):cv2.imread(f'../dt/pyr{z}.jpg') for z in P};KA=(21.4225,39.8262);HO=(21.40075,39.872796)
mer=lambda la,lo:((lo+180)/360,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2)
ka,ho=mer(*KA),mer(*HO)
lnw=CubicHermiteSpline([1.95,2.3,2.95,3.55,4.35],[math.log(1600),6.0,3.05,2.4,math.log(1.91)],[-2.9,-5.2,-1.5,-1.4,-2.5])
def pyr1(t):
    w=math.exp(float(lnw(t)));k=io((t-3.0)/1.05);cx=ka[0]*(1-k)+ho[0]*k;cy=ka[1]*(1-k)+ho[1]*k
    res=w*1000/1080;zz=math.log2(156543.034*math.cos(math.radians(21.41))/res);z=min(17,max(6,math.ceil(zz-.25)));m=P[str(z)];n=2**z*256;s=2**(zz-z)
    X,Y=cx*n-m[0]*256,cy*n-m[1]*256;return cv2.warpAffine(IM[z],np.float32([[s,0,540-s*X],[0,s,960-s*Y]]),(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
def pyr(t):
    t=max(1.95,t);v=abs(float(lnw(min(4.35,t),1)));n=5 if v>2.2 else 3 if v>1.2 else 1
    if n==1:return pyr1(t)
    return sum(pyr1(min(4.35,max(1.95,t+(k/(n-1)-.5)*.6/60))) for k in range(n))/n
rd=lambda d,f,n:cv2.imread(f'../dt/{d}/{min(n,max(0,f)):05d}.jpg').astype(np.float32)
T1,T2,T3,D=1.95,4.35,5.75,8.8;N=int((D+.6)*60);AL=[]
def gr(g):m=g.mean(2,keepdims=True);return np.clip((m+(g-m)*1.12)*1.04,0,255)
def mix(a,b,k):return a*(1-k)+b*k
for f in range(N):
    t=f/60
    if t<T1-.14:g=rd('frg',f,123)
    elif t<T1+.02:k=io((t-T1+.14)/.16);g=mix(radial(zoom(rd('frg',f,123),1+.12*k),.3*k),radial(pyr(t) if t>=T1 else pyr(T1),.3*(1-k)),k)
    elif t<T2-.1:g=pyr(t)
    elif t<T2+.1:g=mix(pyr(t),rd('frc',round((t-T2)*60),111),io((t-T2+.1)/.2))
    elif t<T3-.17:g=rd('frc',round((t-T2)*60),111)
    elif t<T3+.23:
        k=io((t-T3+.17)/.4);a=rd('frc',round((t-T2)*60),111);g=mix(radial(zoom(a,1+1.8*k),.6*k),radial(facade(max(0,t-T3)),.4*(1-k)),k)
    else:g=facade(t-T3)
    alt=(2.75*6371*math.exp(-1.65*max(0,(t-.55)/1.4)**2.3)) if t<T1 else math.exp(float(lnw(min(t,4.35))))/.4775 if t<T2 else 4*math.exp(math.log(215/4000)*(1-(1-min(1,(t-T2)/2.3))**2));AL.append(round(alt,3))
    pr.stdin.write(gr(g).astype(np.uint8).tobytes())
pr.stdin.close();pr.wait();json.dump(AL,open('alt.json','w'))

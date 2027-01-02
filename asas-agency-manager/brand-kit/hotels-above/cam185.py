# كاميرا واحدة فوق صورة Esri الحقيقية: الحرم كامل ← جهة الساعة ← إبراهيم الخليل ← أم القرى ← الحرم كامل
import math,numpy as np,json,sys;sys.path.insert(0,'aer')
from pins import P,px,w,s
c1=px(21.4238,39.8190);v=lambda a,b:(c1[0]+a/.7-1000,c1[1]+b/.7-900)
P.update(dtree=v(426,845),hconv=v(925,945),address=v(655,1115),anjum=v(870,390))
_o=lambda la,lo,a,b:(px(la,lo)[0]+a,px(la,lo)[1]+b)
# إضافة المالك: روتانا (3 أبراج مقابل حياة ريجنسي)، سوفيتيل (4 بعده)، شيراتون (مخطط OSM، السطح ذو المهبط)، إيلاف كندة (مخطط OSM)
P.update(rotana=_o(21.4199,39.8213,-15,-85),sofitel=_o(21.4199,39.8213,-35,490),sheraton=_o(21.4251,39.8197,-50,-105),kinda=_o(21.4187,39.8242,37,31))
ST=.62;A0=3.1;A1=A0+10*ST+.15;B0=A1+.75;B1=B0+7*ST+.15;C0=B1+.75;C1=C0+6*ST+.15;Q=C1+.9;D=Q+3.3
def at(c,wd,sy=900):  # مركز c يظهر عند y=sy
    return (c[0],c[1]+(960-sy)*wd/1080,wd)
O=px(21.4214,39.8230)
K=[(0,at(O,4350,1210)),(2.35,at(O,4000,1210)),(A0+.05,at(s(840,830),1760)),(A1,at(s(840,830),1640)),(B0,at(w(930,1350),1600)),(B1,at(w(930,1350),1520)),(C0,at(v(650,700),1600,1010)),(C1,at(v(650,700),1530,1010)),(Q-.05,at(O,4000,1210)),(D+.1,at(O,4250,1210))]
def cam(t):
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:
            u=max(0,(t-a)/(b-a));fast=b-a<1;e=u*u*(3-2*u) if fast else u
            W=math.exp(math.log(p[2])*(1-e)+math.log(q[2])*e);f=e if abs(q[2]-p[2])<1e-6 or not fast else (W-p[2])/(q[2]-p[2]) if abs(q[2]-p[2])>300 else e
            return p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f,W
    return K[-1][1]
if __name__=='__main__':
    import cv2,subprocess as sp
    im=cv2.imread('aer/e19n.png');N=1024;pyr=[im]
    for i in range(3):pyr.append(cv2.pyrDown(pyr[-1]))
    o=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 aer/base2.mp4'.split(),stdin=sp.PIPE)
    lut=np.clip(np.arange(256)*1.06+3,0,255).astype(np.uint8)
    for n in range(int((D+1.5)*60)):
        x,y,W=cam(n/60);y+=N;assert y-960*W/1080>0 and y+960*W/1080<im.shape[0] and x-W/2>0 and x+W/2<im.shape[1],(n,x,y,W);z=1080/W;l=min(3,max(0,int(math.log2(1/z)+.35))) if z<1 else 0;k=z*2**l;r=2**l
        M=np.float32([[k,0,540-k*x/r],[0,k,960-k*y/r]])
        o.stdin.write(lut[cv2.warpAffine(pyr[l],M,(1080,1920),flags=cv2.INTER_LINEAR if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)].tobytes())
    o.stdin.close();o.wait()

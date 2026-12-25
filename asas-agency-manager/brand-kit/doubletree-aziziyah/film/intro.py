# المشهد الافتتاحي: درون حقيقي للحرم ← قمر صناعي ← صورة الفندق الحقيقية
import cv2,numpy as np,subprocess,glob
W,H=1080,1920;io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
pr=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p cl/intro.mp4'.split(),stdin=subprocess.PIPE)
subprocess.run('ffmpeg -v error -y -ss 4 -t 4 -i ../real/px/198048.mp4 -vf minterpolate=fps=60:mi_mode=blend,scale=-2:1920:flags=lanczos,unsharp=5:5:0.6 -c:v libx264 -crf 12 -pix_fmt yuv420p cl/dr.mp4'.split(),check=True)
c=cv2.VideoCapture('cl/dr.mp4');DR=[]
def zoom(im,z,cx=540,cy=960):
    M=np.float32([[z,0,540-z*cx],[0,z,960-z*cy]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR if z>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
def radial(im,s): # تمويه تقريب
    if s<.01:return im
    o=np.zeros_like(im,np.float32)
    for k in range(9):o+=zoom(im,1+s*k/8)
    return o/9
FC=cv2.imread('../dt/hi/1.png');h,w=FC.shape[:2]
def facade(t): # 0..3 ثوان
    z=1.0+.26*io(t/3.2);ch=1332/z;cw=ch*9/16;cx=495-20*io(t/3);cy=min(1332-ch/2,max(ch/2,760+90*io(t/3)));x=np.clip(cx-cw/2,0,w-cw);y=cy-ch/2
    M=np.float32([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]]);g=cv2.warpAffine(FC,M,(W,H),flags=cv2.INTER_CUBIC).astype(np.float32);m=g.mean(2,keepdims=True);return np.clip((m+(g-m)*1.12)*1.06,0,255)
mp=lambda f:cv2.imread(f'../dt/fra/{min(339,max(0,f)):05d}.jpg').astype(np.float32)
A,B,TR=3.0,8.0,.42;N=int(11.2*60);last=None
for f in range(N):
    t=f/60;d=m=p=None
    if t<A+TR:
        ok,q=c.read()
        if ok:last=q
        x0=int(np.clip(1590-540+0*t,0,last.shape[1]-W));d=last[:,x0:x0+W].astype(np.float32);d=zoom(d,1.42-.14*io(t/3),548,900);mn=d.mean(2,keepdims=True);d=np.clip(mn+(d-mn)*1.18,0,255)*np.float32([1.02,1,1.03])
    if A-.05<=t<B+TR:m=mp(round((t-A)*60))
    if t>=B-.02:p=facade(t-B)
    if t<A:g=d
    elif t<A+TR:
        k=io((t-A)/TR);g=radial(d,.35*k)*(1-k)+radial(m,.35*(1-k))*k
    elif t<B:g=m
    elif t<B+TR:
        k=io((t-B)/TR);g=radial(zoom(m,1+1.4*k),.5*k)*(1-k)+radial(p,.35*(1-k))*k
    else:g=p
    pr.stdin.write(np.clip(g,0,255).astype(np.uint8).tobytes())
pr.stdin.close();pr.wait()

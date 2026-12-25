# نزول من فوق مكة إلى نقطة بصور فضائية حقيقية (Esri)
import cv2,numpy as np,subprocess,math,os,sys,concurrent.futures as cf
la,lo,W0,W1,D,out=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6];rot=float(sys.argv[7]) if len(sys.argv)>7 else 14
MPP=lambda z:156543.034*math.cos(math.radians(la))/2**z
def get(a):
    z,x,y=a;f=f'sat/{z}_{x}_{y}.jpg'
    if not os.path.exists(f):subprocess.run(['curl','-sS','-m','25','-o',f+'.t'+str(os.getpid()),f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'])
    t=f+'.t'+str(os.getpid())
    if os.path.exists(t):os.replace(t,f)
    return cv2.imread(f)
L={}
for z in range(11,20):
    n=2**z;fx=(lo+180)/360*n;fy=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n;R=6;x0,y0=int(fx)-R,int(fy)-R;J=[(z,x0+i,y0+j) for j in range(2*R+1) for i in range(2*R+1)];im=np.zeros(((2*R+1)*256,)*2+(3,),np.uint8)
    with cf.ThreadPoolExecutor(16) as ex:
        for k,t in enumerate(ex.map(get,J)):
            if t is not None:j,i=divmod(k,2*R+1);im[j*256:j*256+256,i*256:i*256+256]=t
    L[z]=(im,(fx-x0)*256,(fy-y0)*256)
def lay(z,mw,ang):
    im,cx,cy=L[z];s=1080/(mw/MPP(z));a=math.radians(ang);c,d=math.cos(a)*s,math.sin(a)*s;M=np.float32([[c,-d,540-c*cx+d*cy],[d,c,960-d*cx-c*cy]]);return cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
# توحيد لون المستويات
mean={z:lay(z,1080*MPP(z)*.9,0) for z in L}
G={19:np.ones(3)}
for z in range(18,10,-1):
    w=1080*MPP(z+1)*.9;A=lay(z+1,w,0).reshape(-1,3).mean(0);B=lay(z,w,0).reshape(-1,3).mean(0);G[z]=np.clip(G[z+1]*A/B,.75,1.35)
N=int(D*60);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p out/{out}.mp4'.split(),stdin=subprocess.PIPE)
for i in range(N):
    u=i/(N-1);e=u*u*(3-2*u)*.75+u*.25;mw=W0*(W1/W0)**e;ang=rot*(1-e);zf=min(19,max(11,math.log2(156543.034*math.cos(math.radians(la))/(mw/1080))+.45));z=int(zf);k=zf-z
    g=lay(z,mw,ang)*G[z]
    if k>.6 and z<19:q=(k-.6)/.4;g=g*(1-q)+lay(z+1,mw,ang)*G[z+1]*q
    m=g.mean(2,keepdims=True);g=np.clip((m+(g-m)*1.18)*1.12+4,0,255);p.stdin.write(g.astype(np.uint8).tobytes())
p.stdin.close();p.wait()

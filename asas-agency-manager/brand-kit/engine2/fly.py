# طيران فوق صور فضائية حقيقية يمر على نقاط، ويحفظ مكان كل نقطة على الشاشة لكل إطار
import cv2,numpy as np,subprocess,math,os,sys,json,concurrent.futures as cf
cv2.setNumThreads(4)
P=json.load(open(sys.argv[1]));mode=sys.argv[2]
la0,lo0=P['center'];MPP=lambda z:156543.034*math.cos(math.radians(la0))/2**z
def mxy(la,lo):n=2**19*256;return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def get(a):
    z,x,y=a;f=f'sat/{z}_{x}_{y}.jpg'
    if not os.path.exists(f):
        t=f+'.t'+str(os.getpid());subprocess.run(['curl','-sS','-m','25','-o',t,f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'])
        if os.path.exists(t):os.replace(t,f)
    return cv2.imread(f)
cx,cy=mxy(la0,lo0);L={}
for z in range(12,20):
    s=2**(19-z);fx,fy=cx/s/256,cy/s/256;R=P.get('R',11 if z>=18 else 6);x0,y0=int(fx)-R,int(fy)-R;J=[(z,x0+i,y0+j) for j in range(2*R+1) for i in range(2*R+1)];im=np.zeros(((2*R+1)*256,)*2+(3,),np.uint8)
    with cf.ThreadPoolExecutor(16) as ex:
        for k,t in enumerate(ex.map(get,J)):
            if t is not None:j,i=divmod(k,2*R+1);im[j*256:j*256+256,i*256:i*256+256]=t
    L[z]=(im,x0*256,y0*256,s)
def mat(px,py,mw,ang,z):
    im,x0,y0,s=L[z];X,Y=px/s-x0,py/s-y0;k=1080/(mw/MPP(z));a=math.radians(ang);c,d=math.cos(a)*k,math.sin(a)*k;return np.float32([[c,-d,540-c*X+d*Y],[d,c,P.get('fy',860)-d*X-c*Y]]),k
def lay(px,py,mw,ang,z):M,k=mat(px,py,mw,ang,z);return cv2.warpAffine(L[z][0],M,(1080,1920),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
G={19:np.ones(3)}
for z in range(18,11,-1):
    w=1080*MPP(z+1)*.9;A=lay(cx,cy,w,0,z+1).reshape(-1,3).mean(0);B=lay(cx,cy,w,0,z).reshape(-1,3).mean(0);G[z]=np.clip(G[z+1]*A/B,.75,1.35)
K=P['keys'] # [t, lat, lon, width, ang]
T=np.array([k[0] for k in K]);XY=np.array([mxy(k[1],k[2]) for k in K]);LW=np.log([k[3] for k in K]);AN=np.array([k[4] for k in K])
def at(t):
    i=int(np.clip(np.searchsorted(T,t,side='right')-1,0,len(T)-2));u=np.clip((t-T[i])/(T[i+1]-T[i]),0,1);e=u*u*u*(u*(6*u-15)+10);e=.82*e+.18*u
    return XY[i]*(1-e)+XY[i+1]*e,math.exp(LW[i]*(1-e)+LW[i+1]*e),AN[i]*(1-e)+AN[i+1]*e
def frame(t):
    (px,py),mw,ang=at(t);zf=min(19,max(12,math.log2(156543.034*math.cos(math.radians(la0))/(mw/1080))+.45));z=int(zf);k=zf-z;g=lay(px,py,mw,ang,z)*G[z]
    if k>.6 and z<19:q=(k-.6)/.4;g=g*(1-q)+lay(px,py,mw,ang,z+1)*G[z+1]*q
    m=g.mean(2,keepdims=True);g=np.clip((m+(g-m)*1.2)*1.1+4,0,255).astype(np.uint8)
    M,_=mat(px,py,mw,ang,19);pts=[]
    for la,lo in P['pts']:X,Y=mxy(la,lo);v=M@np.float32([X-L[19][1],Y-L[19][2],1]);pts.append([round(float(v[0]),1),round(float(v[1]),1)])
    return g,pts
if mode=='still':
    for t in map(float,sys.argv[4:]):
        g,p=frame(t)
        for n,(x,y) in enumerate(p):cv2.circle(g,(int(x),int(y)),16,(0,0,255),-1);cv2.putText(g,str(n+1),(int(x)+18,int(y)),0,1.6,(0,255,255),4)
        cv2.imwrite(f'{sys.argv[3]}_{t}.jpg',g)
else:
    D=P['D'];N=int(round(D*60));A=[];p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
    for i in range(N):g,q=frame(i/60);A.append(q);p.stdin.write(g.tobytes())
    p.stdin.close();p.wait();json.dump(A,open(sys.argv[3]+'.json','w'))

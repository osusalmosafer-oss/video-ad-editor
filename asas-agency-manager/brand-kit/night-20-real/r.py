# الفيلم الواقعي: لقطات + شرائح زجاج + سحب بين الشرائح
import sys,json,subprocess,numpy as np,cv2,os
cv2.setNumThreads(1)
W,H,FPS=1080,1920,60
C=json.load(open('conf.json'));T=C['cuts'];D=C['D'];P='../real/px/';F='../fm/src/'
# file,in,out,grade,z0,z1  لكل مشهد
S=[(P+'20324052.mp4',0,3.4,'n',1.16,1.36),(F+'03.mp4',.3,4.3,'r',1,1.05),(F+'05.mp4',52.6,56.4,'d',1,1.05),(P+'35189268.mp4',.5,4.2,'b',1.0,1.09),(P+'35019531.mp4',1,2.9,'w',1.12,1.02),(F+'06.mp4',10.4,13.9,'d',1,1.05),(P+'35189218.mp4',.3,4.1,'n',1.0,1.09),(F+'04.mp4',51.6,55.6,'r',1,1.04),(F+'05.mp4',62.2,65.2,'d',1.02,1.1),(F+'05.mp4',30.9,34.4,'d',1,1.05),(P+'198047.mp4',1,5.6,'e',1.0,1.12)]
io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
TR=.24
def tr(t,i): # حركة الشريحة i عند الزمن t: إزاحة ومقياس
    a,b=T[i],T[i+1]
    if i>0 and t<a+TR: p=(t-a+TR)/(2*TR)
    elif i<len(S)-1 and t>b-TR: p=1+(t-b+TR)/(2*TR)
    else: return 0,1
    q=p if p<=1 else p-1;q=min(1,max(0,q));e=4*q**3 if q<.5 else 1-(-2*q+2)**3/2
    return ((e-1) if p<=1 else e)*1130,1-.13*np.sin(np.pi*q)
def pre(i):
    f,a,b,*_=S[i];d=T[i+1]-T[i]+2*TR;sp=(b-a)/d
    vf=f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setpts=(PTS-STARTPTS)/{sp},"+("minterpolate=fps=60:mi_mode=blend" if sp<.95 else "fps=60")+(',unsharp=5:5:0.6' if 'src' in f else '')
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a+.2),'-i',f,'-an','-vf',vf,'-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',f'seg/{i:02d}.mp4'],check=True)
def track():
    c=cv2.VideoCapture('seg/00.mp4');ok,f=c.read();g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);x0,y0,w=400,1080,300
    x0,y0=TRK0[0]-w//2,TRK0[1]-w//2;tp=g[y0:y0+w,x0:x0+w];o=[]
    while ok:
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);r=cv2.matchTemplate(g[y0-120:y0+w+120,x0-120:x0+w+120],tp,cv2.TM_CCOEFF_NORMED);_,v,_,m=cv2.minMaxLoc(r);o.append((x0-120+m[0]+w/2,y0-120+m[1]+w/2,v));ok,f=c.read()
    o=np.array(o);k=np.ones(9)/9
    for j in(0,1):o[:,j]=np.convolve(np.pad(o[:,j],4,'edge'),k,'valid')
    print(o[0],o[-1],o[:,2].min());np.save('trk.npy',o)
TRK0=(521,1212)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];xx=np.linspace(-1,1,W,dtype=np.float32)[None,:,None]
VG=1-.22*np.clip((xx**2+((yy-.5)*2)**2)*.5,0,1)
def grade(g,k):
    m=g.mean(2,keepdims=True)
    if k=='r':g=255*(np.clip(g,0,255)/255)**.9;m=g.mean(2,keepdims=True);return (m+(g-m)*1.12)*np.float32([1.0,1,1.02])
    if k=='d':g=255*(np.clip(g,0,255)/255)**.8*1.04;m=g.mean(2,keepdims=True);return (m+(g-m)*1.1)*np.float32([1.05,1,.98])
    if k=='w':return (m+(g-m)*1.25)*np.float32([.97,1,1.03])
    if k=='e':return g
    if k=='b':g=m+(g-m)*1.3;return g*(np.float32([.86,.7,.58])*(.72+.28*np.clip((yy-.3)/.25,0,1)))
    return m+(g-m)*1.08
def rr(w,h,r,s=1): # قناع مستطيل بحواف دائرية
    m=np.zeros((h,w),np.float32);r=int(max(1,min(r,w//2,h//2)));cv2.rectangle(m,(r,0),(w-r-1,h),1,-1);cv2.rectangle(m,(0,r),(w,h-r-1),1,-1)
    for x,y in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1)):cv2.circle(m,(x,y),r,1,-1,cv2.LINE_AA)
    return m
BD=cv2.imread('../real/capr/badge.png',-1).astype(np.float32)
class V:
    def __init__(s):s.i=-1;s.d={}
    def get(s,i,n):
        if i not in s.d:s.d[i]=[cv2.VideoCapture(f'seg/{i:02d}.mp4'),-1,None]
        q=s.d[i]
        while q[1]<n:
            ok,f=q[0].read();q[1]+=1
            if ok:q[2]=f
            elif q[2] is not None:break
        for k in list(s.d):
            if k<i-1:del s.d[k]
        return q[2]
def shot(v,i,t):
    n=round((t-T[i]+TR)*FPS) if i else round(t*FPS)
    f=v.get(i,n);u=(t-T[i])/(T[i+1]-T[i]);z=S[i][4]+(S[i][5]-S[i][4])*u
    if i==0:
        z=1.16+.2*io(t/3.2)+.1*np.exp(-max(0,t-1.72)*8)*(t>=1.72);c=TK[min(n,len(TK)-1)];M=np.float32([[z,0,540-z*c[0]],[0,z,1300-z*c[1]]])
    else:
        z*=1+.07*np.exp(-max(0,t-T[i]-.1)*7)*(t>T[i]+.1)*(i not in(4,5));M=np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]])
    g=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    g=np.clip(grade(g,S[i][3]),0,255)*VG
    if i==10:
        b=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA),(0,0),5),(W,H));g=b*.42+np.float32([34,16,10])
    return g
TK=np.load('trk.npy') if os.path.exists('trk.npy') else None
def frame(v,f,ov,panels):
    t=f/FPS;act=[i for i in range(len(S)) if T[i]-(TR if i else 0)<=t<T[i+1]+(TR if i<len(S)-1 else 0)]
    if len(act)==1:g=shot(v,act[0],t);vel=0
    else:
        A=shot(v,act[0],t);B=shot(v,act[1],t)
        bg=cv2.resize(cv2.GaussianBlur(cv2.resize(B,(135,240),interpolation=cv2.INTER_AREA),(0,0),8),(W,H))*.3+np.float32([26,12,8]);g=bg
        for im,i in((A,act[0]),(B,act[1])):
            dx,s=tr(t,i);w,h=int(W*s),int(H*s);r=int(70*min(1,(1-s)/.06));x=int(round((W-w)/2+dx));y=(H-h)//2
            c=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);m=rr(w,h,r)[:,:,None] if r>1 else np.ones((h,w,1),np.float32)
            a,b=max(0,x),min(W,x+w)
            if b>a:q=g[y:y+h,a:b];mm=m[:,a-x:b-x];q[:]=q*(1-mm)+c[:,a-x:b-x]*mm
        vel=abs(tr(t+1/FPS,act[1])[0]-tr(t,act[1])[0])
    if panels: # زجاج: تمويه حقيقي للقطة خلف الشريحة
        bl=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA),(0,0),7),(W,H))
        for x,y,w,h,r,o in panels:
            x,y,w,h=[int(round(k)) for k in(x,y,w,h)]
            if w<4 or h<4:continue
            m=rr(w,h,r)[:,:,None]*o;x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
            if x1<=x0 or y1<=y0:continue
            m=m[y0-y:y1-y,x0-x:x1-x];q=g[y0:y1,x0:x1];q[:]=q*(1-m)+(bl[y0:y1,x0:x1]*.52+np.float32([58,30,20])*.62)*m
    a=ov[:,:,3:].astype(np.float32)/255
    if a.any():
        sh=cv2.resize(cv2.GaussianBlur(cv2.resize(a[:,:,0],(270,480),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))[:,:,None]*.55
        g=g*(1-sh*(1-a))*(1-a)+ov[:,:,:3].astype(np.float32)*a
    if vel>8:g=cv2.blur(g,(int(vel*.45)|1,1),borderType=cv2.BORDER_REPLICATE)
    o=io(t/1.2)*(1-io((t-25.2)/.3))
    if o>0:h,w=BD.shape[:2];A=BD[:,:,3:]/255*o;q=g[122:122+h,822:822+w];q[:]=q*(1-A)+BD[:,:,:3]*A
    return np.clip(g,0,255).astype(np.uint8)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='pre':pre(int(sys.argv[2]))
    elif m=='track':track()
    else:
        PJ={int(k):v for k,v in json.load(open('ov/panels.json')).items()} if os.path.exists('ov/panels.json') else {}
        for q in os.listdir('ov'):
            if q.startswith('p_'):PJ.update({int(k):v for k,v in json.load(open('ov/'+q)).items()})
        v=V()
        if m=='still':
            for f in map(int,sys.argv[2:]):cv2.imwrite(f'st/{f:05d}.png',frame(v if False else V(),f,cv2.imread(f'ov/{f:05d}.png',-1),PJ.get(f,[])))
        else:
            a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
            pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-crf','16','-preset','medium','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',out],stdin=subprocess.PIPE)
            for f in range(a,b):pr.stdin.write(frame(v,f,cv2.imread(f'ov/{f:05d}.png',-1),PJ.get(f,[])).tobytes())
            pr.stdin.close();pr.wait()

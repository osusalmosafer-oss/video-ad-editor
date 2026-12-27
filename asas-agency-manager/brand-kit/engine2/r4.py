# الفيلم الواقعي: لقطات + شرائح زجاج + سحب بين الشرائح
import sys,json,subprocess,numpy as np,cv2,os
cv2.setNumThreads(1)
W,H,FPS=1080,1920,60
C=json.load(open('conf.json'));T=C['cuts'];D=C['D'];exec(open('cfg.py').read())
io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
TR=.24
KT=C.get('tr') or ['h']*len(T);NEW='wuxdsigfpk';MV=globals().get('MV',{})
def tr(t,i): # حركة الشريحة i عند الزمن t: إزاحة ومقياس
    a,b=T[i],T[i+1]
    if i>0 and t<a+TR: p=(t-a+TR)/(2*TR)
    elif i<len(S)-1 and t>b-TR: p=1+(t-b+TR)/(2*TR)
    else: return 0,1
    q=p if p<=1 else p-1;q=min(1,max(0,q));e=4*q**3 if q<.5 else 1-(-2*q+2)**3/2
    return ((e-1) if p<=1 else e)*1130,1-.13*np.sin(np.pi*q)
def pre(i):
    if S[i][0].endswith('.mp4') and S[i][0].startswith('cl/'):
        import shutil;shutil.copy(S[i][0],f'seg/{i:02d}.mp4');return
    f,a,b,*_=S[i]
    if a==b:
        d=T[i+1]-T[i]+2*TR;subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f,'-frames:v','1','-vf','scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.7',f'seg/{i:02d}.png'],check=True);subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','60','-t',str(d+.2),'-i',f'seg/{i:02d}.png','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',f'seg/{i:02d}.mp4'],check=True);return
    f,a,b,*_=S[i];d=T[i+1]-T[i]+2*TR;sp=(b-a)/d
    vf=f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setpts=(PTS-STARTPTS)/{sp},"+("minterpolate=fps=60:mi_mode=blend" if sp<.95 else "fps=60")+(',unsharp=5:5:0.6' if 'src' in f else '')
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a+.2),'-i',f,'-an','-vf',vf,'-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',f'seg/{i:02d}.mp4'],check=True)
def track():
    for i,(cx,cy) in STB.items():
        c=cv2.VideoCapture(f'seg/{i:02d}.mp4');ok,f=c.read();w=260;R=130;o=[];g0=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);tp=g0[cy-w//2:cy+w//2,cx-w//2:cx+w//2];x,y=cx,cy
        while ok:
            g=cv2.copyMakeBorder(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),R,R,R,R,cv2.BORDER_REFLECT);X,Y=int(x)+R,int(y)+R
            q=g[max(0,Y-w//2-60):Y+w//2+60,max(0,X-w//2-60):X+w//2+60];r=cv2.matchTemplate(q,tp,cv2.TM_CCOEFF_NORMED);_,v,_,m=cv2.minMaxLoc(r);x=max(0,X-w//2-60)+m[0]+w/2-R;y=max(0,Y-w//2-60)+m[1]+w/2-R;o.append((x,y,v));ok,f=c.read()
        o=np.array(o);k=np.ones(7)/7
        for j in(0,1):o[:,j]=np.convolve(np.pad(o[:,j],3,'edge'),k,'valid')
        print(i,o[0].round(1),o[-1].round(1),o[:,2].min().round(2));np.save(f'trk{i}.npy',o)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];xx=np.linspace(-1,1,W,dtype=np.float32)[None,:,None]
VG=1-(.06 if C.get('bk') or C.get('hq') else .22)*np.clip((xx**2+((yy-.5)*2)**2)*.5,0,1)
def grade(g,k):
    m=g.mean(2,keepdims=True)
    if k=='r':g=255*(np.clip(g,0,255)/255)**.9;m=g.mean(2,keepdims=True);return (m+(g-m)*1.12)*np.float32([1.0,1,1.02])
    if k=='d':g=255*(np.clip(g,0,255)/255)**.8*1.04;m=g.mean(2,keepdims=True);return (m+(g-m)*1.1)*np.float32([1.05,1,.98])
    if k=='l':g=255*(np.clip(g,0,255)/255)**.62*1.05;m=g.mean(2,keepdims=True);return (m+(g-m)*1.15)*np.float32([1.03,1,.98])
    if k=='w':return (m+(g-m)*1.25)*np.float32([.97,1,1.03])
    if k in('e','k'):return g
    if k in('s','q'):
        x=np.clip(g,0,255)/255;x=x**(.90 if k=='s' else .74);x=x+.07*(x-.5)*4*x*(1-x);g=255*x;m=g.mean(2,keepdims=True);return m+(g-m)*(1.10 if k=='s' else 1.16)
    if k=='h':g=255*(np.clip(g,0,255)/255)**.72*1.03;m=g.mean(2,keepdims=True);return m+(g-m)*1.12
    if k=='v':return (m+(g-m)*1.22)*np.float32([1.03,1,.99])*1.02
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
            if type(k) is int and k<i-1:del s.d[k]
        return q[2]

def warp(im,z=1,r=0,dx=0,dy=0):
    M=cv2.getRotationMatrix2D((W/2,H/2),r,z);M[0,2]+=dx;M[1,2]+=dy;return cv2.warpAffine(im,M.astype(np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def mix(kd,v,act,t):
    i=act[1];p=min(1,max(0,(t-T[i]+TR)/(2*TR)));e=4*p**3 if p<.5 else 1-(-2*p+2)**3/2;sg=1 if i%2 else -1
    B=shot(v,i,t)
    if p>=.999:return B.astype(np.float32) # نهاية الانتقال
    A=shot(v,act[0],t)
    if kd in 'wu': # سحبة كاميرا خاطفة بتمويه الحركة
        de=(12*p**2 if p<.5 else 3*(2-2*p)**2);k=int(min(230,de*95))|1;g=np.empty((H,W,3),np.float32)
        if kd=='w':
            o=int(round(e*W));C2=np.concatenate([A,B],1) if sg>0 else np.concatenate([B,A],1);x=o if sg>0 else W-o;g=C2[:,x:x+W];return cv2.blur(g,(k,1),borderType=cv2.BORDER_REPLICATE) if k>3 else g.copy()
        o=int(round(e*H));C2=np.concatenate([A,B],0) if sg>0 else np.concatenate([B,A],0);y=o if sg>0 else H-o;g=C2[y:y+H];return cv2.blur(g,(1,k),borderType=cv2.BORDER_REPLICATE) if k>3 else g.copy()
    if kd=='x': # ومضة: قطع حاد مع وهج أبيض يهدأ
        q=(t-T[i]);f=np.exp(-q*11) if q>=0 else 0;g=warp(B,1+.10*np.exp(-q*8)) if q>=0 else warp(A,1+.05*p);return g*(1-.75*f)+np.float32([255,250,240])*.75*f
    if kd=='k': # قطع متقطع: الصورتان تتبادلان على الإطارات
        n=int(p*14);return (warp(B,1.06) if n in(5,7,8) or n>=10 else warp(A,1.03))
    if kd=='d': # شريطان من ألوان الهوية يمسحان الشاشة
        xx2=np.arange(W,dtype=np.float32)[None,:]+(np.arange(H,dtype=np.float32)[:,None]-H/2)*.32*sg;x0=-900+e*(W+1800);xs=xx2 if sg>0 else W-xx2
        g=np.where((xs<x0-330)[:,:,None],B,A)
        for lo,hi,c in((x0-330,x0-150,(255,132,40)),(x0-150,x0-110,(255,255,255)),(x0-110,x0+90,(73,36,31))):
            m=np.clip(xs-lo,0,1)*np.clip(hi-xs,0,1);g=g*(1-m[:,:,None])+np.float32(c)*m[:,:,None]
        return g
    if kd=='s': # لفة مع اقتراب
        r=38*sg
        if p<.5:q=2*p;return sum(warp(A,1+.7*q*q+j*.03,-(r*q*q+j*1.4*q)) for j in range(4))/4
        q=2-2*p;return sum(warp(B,1+.7*q*q+j*.03,(r*q*q+j*1.4*q)) for j in range(4))/4
    if kd=='i': # دائرة تكبر وتكشف
        m=np.zeros((H,W),np.float32);R=int(e*1130);cv2.circle(m,(W//2,int(H*.44)),max(1,R),1,-1,cv2.LINE_AA);g=warp(A,1+.06*p)*(1-m[:,:,None])+warp(B,1.12-.12*e)*m[:,:,None]
        if 4<R<1120:cv2.circle(g,(W//2,int(H*.44)),R,(255,208,111),14,cv2.LINE_AA)
        return g
    if kd=='g': # شرائح أفقية تتبدل
        g=A.copy();N=9;h=H/N
        for j in range(N):
            q=min(1,max(0,p*1.55-j*.06));q=4*q**3 if q<.5 else 1-(-2*q+2)**3/2;o=int(q*W);y0,y1=int(j*h),int((j+1)*h)
            if o<=0:continue
            if j%2:g[y0:y1,:W-o]=A[y0:y1,o:];g[y0:y1,W-o:]=B[y0:y1,:o]
            else:g[y0:y1,o:]=A[y0:y1,:W-o];g[y0:y1,:o]=B[y0:y1,W-o:]
        return g
    if kd=='f': # ذوبان هادئ
        q=p*p*(3-2*p);return warp(A,1+.07*q)*(1-q)+warp(B,1.07-.07*q)*q
    if kd=='p': # بابان ينفتحان
        g=warp(B,.86+.14*e)*(.55+.45*e);o=int(e*(W/2+4));m=W//2
        if o<m:g[:,:m-o]=A[:,o:m];g[:,m+o:]=A[:,m:W-o]
        return g
def camz(i,t,z): # حركة الكاميرا داخل المشهد
    k=MV.get(i,'punch');u=(t-T[i])/(T[i+1]-T[i]);q=max(0,t-T[i]-.1);dx=dy=r=0
    if k=='punch':z*=1+.07*np.exp(-q*7)*(q>0)
    elif k=='pull':z*=1.17-.17*(1-(1-min(1,max(0,u)))**2)
    elif k=='push':z*=1+.14*min(1,max(0,u))**1.5
    elif k in('dl','dr'):z*=1.09;dx=(42-84*u)*(1 if k=='dl' else -1)
    elif k=='tilt':z*=1.09;dy=50-100*u
    elif k=='roll':r=-2.2+4.4*u;z*=1.08
    for b in C.get('beats',[]):
        w=t-b
        if 0<=w<.6 and T[i]<=b+.01<T[i+1]:z*=1+.055*np.exp(-w*9);a=9*np.exp(-w*11);dx+=a*np.sin(w*95);dy+=a*.7*np.cos(w*83)
    return z,r,dx,dy
def shot(v,i,t):
    n=round((t-T[i]+TR)*FPS) if i else round(t*FPS)
    f=v.get(i,n);u=(t-T[i])/(T[i+1]-T[i]);z=S[i][4]+(S[i][5]-S[i][4])*u
    if i in STB:
        z*=1+.09*np.exp(-max(0,t-T[i]-.1)*7)*(t>T[i]+.1);TK=TKS[i];c=TK[min(n,len(TK)-1)];X,Y=TGT[i]
        tx=min(0,max(W-z*W,X-z*c[0]));ty=min(0,max(H-z*H,Y-z*c[1]));M=np.float32([[z,0,tx],[0,z,ty]])
    else:
        z,r_,dx_,dy_=camz(i,t,z);M=cv2.getRotationMatrix2D((W/2,H/2),r_,z).astype(np.float32);M[0,2]+=dx_;M[1,2]+=dy_
    g=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    g=np.clip(grade(g,S[i][3]),0,255)*VG
    ft=C.get('focus',{}).get(str(i))
    if ft and t<ft+.12:
        q=min(1,max(0,(ft+.12-t)/.12));b=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA),(0,0),7),(W,H));g=g*(1-q)+b*q*.8
    if i in BLUR:
        b=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA),(0,0),2.2),(W,H));g=b*.55+np.float32([24,11,7])
    if i==len(S)-1 and not C.get('bk'):
        b=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA),(0,0),5),(W,H));g=b*.26+np.float32([34,16,10])
    return g
# الجوال: شاشة 618×1200 حقيقية داخل إطار، بميلان ثلاثي الأبعاد يهدأ بسرعة
SX,SY,SS=240,200,.971;BZ=16
BAR=cv2.imread('bar.png') if os.path.exists('bar.png') else None
def scr(k,t,v):
    f,a,b,crop,t0,t1=PH[k];n=int(round(min(1,max(0,(t-t0)/((t1-t0)*.7)))*(max(1,round((b-a)*30))-1)))
    q=v.d.setdefault(('p',k),[None,-1,None])
    if q[0] is None:q[0]=cv2.VideoCapture(f'ps/{k:02d}.mp4')
    while q[1]<n:
        ok,im=q[0].read();q[1]+=1
        if ok:q[2]=im
        else:break
    return q[2]
def prep(k):
    f,a,b,c,*_=PH[k];x,y,w,h=c;H2=1200 if h>1100 and w<640 else 1046
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(max(.07,b-a)),'-i',f,'-an','-vf',f'crop={w}:{h}:{x}:{y},scale=618:{H2}:flags=lanczos,fps=30,unsharp=5:5:0.5','-c:v','libx264','-crf','8','-pix_fmt','yuv444p',f'ps/{k:02d}.mp4'],check=True)
def fit(im):
    if im.shape[0]==1200:return im
    c=np.zeros((1200,618,3),np.uint8);c[:60]=BAR[:60];c[60:1106]=im;c[1106:]=BAR[60:154];return c
def phone(g,t,v):
    t0,t1=PHT
    if not(t0<=t<t1):return g
    ks=[k for k in range(len(PH)) if PH[k][4]<=t];k=ks[-1] if ks else 0;A=fit(scr(k,t,v));e=(t-PH[k][4])/.32
    if k>0 and 0<=e<1:
        q=1-(1-e)**3;o=int(618*q);B=fit(scr(k-1,t,v));c=np.empty_like(A);
        c[:,o:]=B[:,:618-o]
        if o:c[:,:o]=A[:,618-o:]
        A=c
    w,h=618+2*BZ,1200+2*BZ;P=np.zeros((h,w,4),np.float32);bm=rr(w,h,78);P[:,:,:3]=(46,34,28);P[:,:,3]=bm;im=rr(w-6,h-6,75);z=P[3:h-3,3:w-3];z[:,:,:3]=z[:,:,:3]*(1-im[:,:,None])+np.float32([14,10,8])*im[:,:,None]
    sm=rr(618,1200,62)[:,:,None];q=P[BZ:BZ+1200,BZ:BZ+618];q[:,:,:3]=q[:,:,:3]*(1-sm)+A.astype(np.float32)*sm
    dt=t-t0;en=np.exp(-dt*5.5)*np.cos(dt*7);ang=-34*en;last=t-PH[k][4]
    if k>0:ang+=13*np.exp(-last*8)*np.sin(min(1,last/.12)*np.pi/2)*(1 if k%2 else -1)
    ang+=1.2*np.sin(t*1.1)*0;ex=io((t-t1+.32)/.32);dy=1500*np.exp(-dt*7.5)*(1 if dt<1.2 else 0)+1700*ex**2
    sc=SS*(1+.05*np.exp(-last*8));r=np.deg2rad(ang);D=2600.;cx,cy=SX+309*SS,SY+600*SS+dy
    src=np.float32([[0,0],[w,0],[w,h],[0,h]]);dst=[]
    for X,Y in src:
        x,y=(X-w/2)*sc,(Y-h/2)*sc;zz=D+x*np.sin(r);dst.append([cx+x*np.cos(r)*D/zz,cy+y*D/zz])
    M=cv2.getPerspectiveTransform(src,np.float32(dst));L=cv2.warpPerspective(P,M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR);a=L[:,:,3:]
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(a[:,:,0],(270,480),interpolation=cv2.INTER_AREA),(0,0),11),(W,H))[:,:,None]*.6
    return g*(1-sh*(1-a))*(1-a)+L[:,:,:3]*a
TKS={i:np.float64([[*STB[i],1]]) for i in STB}
def frame(v,f,ov,panels):
    t=f/FPS;act=[i for i in range(len(S)) if T[i]-(TR if i else 0)<=t<T[i+1]+(TR if i<len(S)-1 else 0)]
    kd=KT[act[1]] if len(act)>1 else 'h'
    if len(act)>1 and kd=='c':act=[act[0] if t<T[act[1]] else act[1]]
    if len(act)==1:g=shot(v,act[0],t);vel=0
    elif kd in NEW:g=mix(kd,v,act,t);vel=0
    elif kd=='z':
        p=(t-T[act[1]]+TR)/(2*TR);A=shot(v,act[0],t);B=shot(v,act[1],t);ez=p*p*(3-2*p);w=float(np.clip((p-.38)/.24,0,1))
        def zm(im,s):return cv2.warpAffine(im,np.float32([[s,0,W/2*(1-s)],[0,s,H/2*(1-s)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
        g=0
        if w<1:
            q=sum(zm(A,1+(ez+j*.035)*1.1) for j in range(4))/4 if p>.08 else A;g=q*(1-w)
        if w>0:
            u=1-ez;q=sum(zm(B,1/(1+(u+j*.03)*.9)) for j in range(4))/4 if p<.92 else B;g=g+q*w
        g=g*(1+.25*np.sin(np.pi*p));vel=0
    else:
        A=shot(v,act[0],t);B=shot(v,act[1],t)
        bg=cv2.resize(cv2.GaussianBlur(cv2.resize(B,(135,240),interpolation=cv2.INTER_AREA),(0,0),8),(W,H))*.3+np.float32([26,12,8]);g=bg
        for im,i in((A,act[0]),(B,act[1])):
            dx,s=tr(t,i);dy=0
            if kd=='v':dy=-dx*1990/1130;dx=0
            w,h=int(W*s),int(H*s);r=int(70*min(1,(1-s)/.06));x=int(round((W-w)/2+dx));y=int(round((H-h)/2+dy))
            c=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);m=rr(w,h,r)[:,:,None] if r>1 else np.ones((h,w,1),np.float32)
            a,b=max(0,x),min(W,x+w);a2,b2=max(0,y),min(H,y+h)
            if b>a and b2>a2:q=g[a2:b2,a:b];mm=m[a2-y:b2-y,a-x:b-x];q[:]=q*(1-mm)+c[a2-y:b2-y,a-x:b-x]*mm
        vel=abs(tr(t+1/FPS,act[1])[0]-tr(t,act[1])[0])
    g=phone(g,t,v)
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
    if vel>8 and not(PHT[0]<=t<PHT[1]):g=cv2.blur(g,(1,int(vel*.7)|1) if kd=='v' else (int(vel*.45)|1,1),borderType=cv2.BORDER_REPLICATE)
    o=io(t/1.2)*(1-io((t-T[-2]+.4)/.3))
    if o>0:h,w=BD.shape[:2];A=BD[:,:,3:]/255*o;q=g[122:122+h,822:822+w];q[:]=q*(1-A)+BD[:,:,:3]*A
    return np.clip(g,0,255).astype(np.uint8)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='pre':pre(int(sys.argv[2]))
    elif m=='prep':prep(int(sys.argv[2]))
    else:
        PJ={int(k):v for k,v in json.load(open('ov/panels.json')).items()} if os.path.exists('ov/panels.json') else {}
        for q in os.listdir('ov'):
            if q.startswith('p_'):PJ.update({int(k):v for k,v in json.load(open('ov/'+q)).items()})
        v=V()
        if m=='still':
            for f in map(int,sys.argv[2:]):cv2.imwrite(f'st/{f:05d}.png',frame(v if False else V(),f,cv2.imread(f'ov/{f:05d}.png',-1),PJ.get(f,[])))
        else:
            a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
            pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-crf','14' if C.get('bk') or C.get('hq') else '16','-preset','medium','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',out],stdin=subprocess.PIPE)
            for f in range(a,b):pr.stdin.write(frame(v,f,cv2.imread(f'ov/{f:05d}.png',-1),PJ.get(f,[])).tobytes())
            pr.stdin.close();pr.wait()

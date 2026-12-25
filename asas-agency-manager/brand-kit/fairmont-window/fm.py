import sys,subprocess,numpy as np,cv2,os
W,H,FPS=1080,1920,60
# clip,in,out,dur,grade(view/room/none),z0,z1
S=[('01',6.9,9.2,2.1,'v',1.0,1.03),('01',9.2,10.95,2.05,'v',1.03,1.03),('01',10.95,12.95,1.6,'vr',1.03,1.0),('35170546',0,3.4,2.6,'n',1.12,1.0),('09',1.8,7.4,2.0,'r',1,1.04),('07',0,2.55,1.7,'h',1.05,1),('04',24.6,28.3,2.0,'r',1,1.04),('04',15.2,17.6,1.5,'r',1.04,1),('04',7.95,10.1,1.3,'r',1,1.05),('02',1.6,6.6,2.6,'rv',1,1),('02',6.6,9.4,2.9,'v',1,1.1),('08',0,3.4,2.6,'v',1.12,1),('10',17.6,22.1,4.5,'v',1.05,1.12)]
T=[0]
for s in S:T.append(round(T[-1]+s[3],3))
CAP=[(-.4,2.0),(2.55,5.5),(5.95,8.2),(8.5,10.2),(10.45,11.9),(12.15,13.9),(14.12,15.4),(15.6,16.7),(17.05,19.1),(19.5,22.2),(22.55,24.8)]
WH=[8.35,10.35,12.05,14.05,15.55,22.35]
eo=lambda x:1-(1-min(1,max(0,x)))**4
io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
def pre(i):
    c,a,b,d,*_=S[i];sp=(b-a)/d;o=f'seg/{i:02d}.mp4';n=max(1,round(sp*.6))
    tm='zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,' if c=='07' else ''
    vf=f"{tm}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setpts=(PTS-STARTPTS)/{sp},fps=60"+(f',tmix=frames={min(5,n+1)}' if sp>2.2 else '')+(',unsharp=5:5:0.7' if c not in('07','35170546') else '')
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a+.15),'-i',f'src/{c}.mp4','-an','-vf',vf,'-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];xx=np.linspace(-1,1,W,dtype=np.float32)[None,:,None]
SC=1-.62*np.clip((yy-.6)/.2,0,1);VG=1-.2*np.clip(xx**2*.5+((yy-.5)*2)**2*.5,0,1)
def view(g): # يشيل ضباب الزجاج ويدفي
    m=g.mean(2,keepdims=True);g=m+(g-m)*1.35;g=(g-22)*1.22;return g*np.float32([.97,1,1.03])
def room(g): g=255*(np.clip(g,0,255)/255)**.86;m=g.mean(2,keepdims=True);return (m+(g-m)*1.1)*np.float32([.97,1,1.03])
def grade(g,k,u):
    if k=='v':return view(g)
    if k=='r':return room(g)
    if k=='vr':w=io((u-.2)/.3);return view(g)*(1-w)+room(g)*w
    if k=='rv':w=io((u-.6)/.4);return room(g)*(1-w)+view(g)*w
    if k=='n':m=g.mean(2,keepdims=True);return m+(g-m)*1.08
    return g
rd=lambda f:cv2.imread(f,-1).astype(np.float32)
CI=[[rd(f'cap/t{i}_{k}.png') for k in range(9) if os.path.exists(f'cap/t{i}_{k}.png')] for i in range(len(CAP))];SI={i:rd(f'cap/s{i}.png') for i in(2,9)};EI=[rd(f'cap/e{i}.png') for i in range(4)]
BD=rd('../real/capr/badge.png')
def put(g,im,y,a,clip=None):
    y=int(round(y));h=im.shape[0];s0=max(0,-y);A=im[s0:,:,3:]/255*a;c=im[s0:,:,:3]
    if clip is not None: q=max(0,min(h,clip-y));A=A[:q];c=c[:q]
    sh=cv2.GaussianBlur(A[:,:,0],(0,0),16)[:,:,None]*.55 if A.size else 0
    y+=s0;R=g[y:y+A.shape[0]]
    if A.size: R[:]=(R*(1-sh))*(1-A)+c*A
def run(f0,f1,emit):
    cur=-1;cap=None
    for f in range(f0,f1):
        t=f/FPS;i=max(j for j in range(len(S)) if T[j]<=t+1e-6);n=f-round(T[i]*FPS)
        if i!=cur: cap=cv2.VideoCapture(f'seg/{i:02d}.mp4');cur=i;pos=-1;last=None
        while pos<n:
            ok,q=cap.read();pos+=1
            if ok:last=q
        g=last;u=(t-T[i])/S[i][3];z=S[i][5]+(S[i][6]-S[i][5])*u
        dx=0;bl=0
        for c in WH:
            d=t-c
            if abs(d)<.2: k=(1-abs(d)/.2)**2;dx=(-1 if d<0 else 1)*k*620;bl=int(k*170)
        for c in(5.75,24.95):
            if 0<=t-c<.6: z*=1+.16*np.exp(-(t-c)*9)
        if 2.1<=t<2.6: z*=1+.0*t
        M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)]])
        if z!=1 or dx: g=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        if bl>3: g=cv2.blur(g,(bl,1),borderType=cv2.BORDER_REFLECT)
        g=np.clip(grade(g.astype(np.float32),S[i][4],u),0,255)
        E=io((t-24.95)/.5)
        if E>0:
            b=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA),(0,0),7),(W,H));g=g*(1-E)+(b*.34+np.float32([30,14,10]))*E
        g=g*(SC*(1-E)+E)*VG
        for c,p in((5.75,.55),(2.35,.0)):
            if 0<=t-c<.35: g=g+(255-g)*p*(1-(t-c)/.35)**2
        for j,(a,b) in enumerate(CAP):
            if a<=t<b+.22:
                q=io((t-b)/.22)
                for w,im in enumerate(CI[j]):
                    k=eo((t-a-w*.07)/.5)
                    if k>0: put(g,im,1390+(1-k)*170-q*30,(1-q),1390+232)
                if j in SI:
                    k=eo((t-a-.3)/.5);put(g,SI[j],1598+(1-k)*30,k*(1-q)) if k>0 else 0
        a=io((t-6.1)/1.2)*io((24.9-t)/.35)
        if a>0:R=g[122:380,822:1080];A=BD[:,:,3:]/255*a;R[:]=R*(1-A)+BD[:,:,:3]*A
        if E>0:
            for im,y,s in((EI[0],400,25.05),(EI[1],820,25.35),(EI[2],1090,25.75),(EI[3],1300,26.1)):
                k=eo((t-s)/.6)
                if k>0:put(g,im,y+(1-k)*70,k)
        emit(np.clip(g,0,255).astype(np.uint8),f)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='pre': pre(int(sys.argv[2]))
    elif m=='pv':
        for x in sys.argv[2:]: run(round(float(x)*60),round(float(x)*60)+1,lambda g,f:cv2.imwrite(f'pv_{f:05d}.png',cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA)))
    else:
        e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        run(int(m),int(sys.argv[2]),lambda g,f:e.stdin.write(g.tobytes()));e.stdin.close();e.wait()

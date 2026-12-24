import subprocess,numpy as np,cv2,sys,math
from concurrent.futures import ThreadPoolExecutor
W,H,FPS=1080,1920,30
S=[('a',0,2.6,'40124009',.1,1,None,1.0,1.12,.95),('b',2.6,7.2,'40124009',0,1,None,1.12,1.2,.68),('c',7.2,9.2,'35189234',.5,1,None,1.05,1.12,.8),('d',9.2,13.2,'35189224',.3,1,None,1.05,1.12,.68),
('e',13.2,17.6,'20710425',12.1,1,None,1.05,1.12,.72),('f',17.6,20.8,'35189233',.5,1,None,1.02,1.1,.68),('g',20.8,25.4,'198048',6,1,'crop=608:1080:656:0',1.0,1.1,.5),('h',25.4,29.6,'35189260',4,1,None,1.0,1.06,.62)]
PART=int(sys.argv[1]);S=S[:4] if PART==0 else S[4:]
rd=lambda f:cv2.imread(f,-1)
cap={k:rd(f'caph/{k}.png').astype(np.float32) for k in 'abcdefghm'}
CP={'a':(0,2.6,1480),'b':(.35,4.6,1520),'c':(.1,2,1520),'d':(.15,4,1520),'e':(.15,4.4,1520),'f':(.15,3.2,1520),'g':(.2,4.6,1450),'h':(.15,1.75,600),'m':(1.85,4.2,830)}
BD=rd('caph/../capr/badge.png').astype(np.float32);body=rd('h/body.png').astype(np.float32);smask=rd('h/smask.png').astype(np.float32)[:,:,None]/255;status=rd('h/status.png')[:,:,:3]
SW,SH=786,1704;pg={}
for n in('az_today','az_tom','live','home','memory','se_res')+tuple(f'se{i}' for i in range(7)):
    q=cv2.imread(f'h/s/{n}.png');pg[n]=cv2.resize(q,(SW,round(q.shape[0]*SW/q.shape[1])),interpolation=cv2.INTER_AREA)
PC={'b':rd('h/p_b.png'),'d':rd('h/p_d.png'),'e':rd('h/p_e.png'),'f':rd('h/p_f.png'),'g':rd('h/qrcard.png')};PC={k:v.astype(np.float32) for k,v in PC.items()}
PP={'b':(2.35,1130),'d':(1.7,1130),'e':(2.75,1130),'f':(1.35,935)}
io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
eo=lambda x:1-(1-min(1,max(0,x)))**4
def page(n,y): # y بوحدة css
    p=pg[n];h=SH-108;y=int(round(y*2));y=max(0,min(y,p.shape[0]-h)) if p.shape[0]>h else 0;v=p[y:y+h]
    if len(v)<h: v=np.vstack([v,np.full((h-len(v),SW,3),255,np.uint8)])
    return np.vstack([status,v]).copy()
def tap(im,x,y,t):
    if 0<t<.5:
        o=im.copy();r=int(26+34*eo(t/.5));cv2.circle(o,(int(x),int(y)),r,(255,132,40),-1,cv2.LINE_AA);a=.5*(1-t/.5);im[:]=cv2.addWeighted(o,a,im,1-a,0)
def screen(k,t):
    if k=='b':
        y=430+470*io((t-.25)/1.0);n='az_today' if t<1.75 else 'az_tom';im=page(n,y);tap(im,159.5*2,(989-y)*2+108,t-1.6);return im
    if k=='c': return page('home',0+60*io((t-.3)/1.6))
    if k=='d': return page('live',40+240*io((t-.4)/1.1))
    if k=='e':
        if t<2.0:
            im=page(f'se{min(6,max(0,int((t-.45)/.2)+ (1 if t>.45 else 0)))}',0);tap(im,200*2,325*2+108,t-.2);return im
        return page('se_res',330*io((t-2.15)/.5))
    if k=='f': return page('memory',300+620*io((t-.2)/2.4))
def load(s):
    n=round((s[2]-s[1])*FPS)+12;src=f'px/{s[3]}.mp4'
    vf=(s[6]+',' if s[6] else '')+f'setpts=(PTS-STARTPTS)/{s[5]},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s[4]),'-i',src,'-an','-vf',vf,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None]
def over(f,p,cx,cy,al,sc=1):
    if al<=0: return
    if sc!=1: p=cv2.resize(p,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    h,w=p.shape[:2];x0,y0=int(round(cx-w/2)),int(round(cy-h/2));a,b=max(0,x0),max(0,y0);c,d=min(W,x0+w),min(H,y0+h)
    if c<=a or d<=b: return
    q=p[b-y0:d-y0,a-x0:c-x0];A=q[:,:,3:]/255*al;f[b:d,a:c]=f[b:d,a:c]*(1-A)+q[:,:,:3]*A
bh,bw=body.shape[:2]
def phone(f,im,T,ent):
    b=body.copy();sx,sy=12+16,28;b[sy:sy+SH,sx:sx+SW,:3]=b[sy:sy+SH,sx:sx+SW,:3]*(1-smask)+im*smask
    # انعكاس زجاج خفيف
    gx=np.linspace(0,1,bw,dtype=np.float32)[None]+np.linspace(0,.55,bh,dtype=np.float32)[:,None];gl=np.exp(-((gx-.62-.12*math.sin(T*.7))/.09)**2)*13;b[:,:,:3]+=gl[:,:,None]*(b[:,:,3:]>200)
    ry=math.radians(-7+5*math.sin(T*.55)+1.2*math.sin(T*2.1));rx=math.radians(3+1.6*math.sin(T*.8+1));rz=math.radians(-1.2+1.1*math.sin(T*.9)+.35*math.sin(T*3.1))
    s=715/bw;P=np.float32([[-bw/2,-bh/2,0],[bw/2,-bh/2,0],[bw/2,bh/2,0],[-bw/2,bh/2,0]])*s
    Rx=np.array([[1,0,0],[0,math.cos(rx),-math.sin(rx)],[0,math.sin(rx),math.cos(rx)]]);Ry=np.array([[math.cos(ry),0,math.sin(ry)],[0,1,0],[-math.sin(ry),0,math.cos(ry)]]);Rz=np.array([[math.cos(rz),-math.sin(rz),0],[math.sin(rz),math.cos(rz),0],[0,0,1]])
    Q=(Rz@Ry@Rx@P.T).T;F=3200;cx=522+5*math.sin(T*1.3);cy=1165+7*math.sin(T*1.05)+(1-ent)*1500
    D=np.float32([[cx+q[0]*F/(F+q[2]),cy+q[1]*F/(F+q[2])] for q in Q]);M=cv2.getPerspectiveTransform(np.float32([[0,0],[bw,0],[bw,bh],[0,bh]]),D)
    pre=b.copy();pre[:,:,:3]*=pre[:,:,3:]/255;w=cv2.warpPerspective(pre,M,(W,H),flags=cv2.INTER_AREA);A=np.clip(w[:,:,3:]/255,0,1)
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(A[:,:,0],(270,480)),(0,0),11),(W,H));sh=np.roll(np.roll(sh,26,0),14,1)[:,:,None]*.6
    f*=1-sh*(1-A);f*=1-A;f+=np.clip(w[:,:,:3],0,255)
def frame(s,F,i):
    k=s[0];n=round((s[2]-s[1])*FPS);t=i/FPS;T=s[1]+t;z=s[7]+(s[8]-s[7])*(i/n)
    if k=='a': z+=.14*math.exp(-t*5)
    f=F[min(i,len(F)-1)];M=np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]);f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    ph=k in 'bcdef'
    if ph or k=='g':
        bl=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA),(0,0),5 if ph else 1.2),(W,H));m=io(t/.4) if k=='b' else 1;f=cv2.addWeighted(bl,m,f,1-m,0)
        gn=1+(s[9]-1)*m
    else: gn=s[9]
    f=f.astype(np.float32)*gn;g=f.mean(2,keepdims=True);f=(g+(f-g)*.92)*np.float32([1.03,1.0,.985])
    if ph:
        im=screen(k,t)
        if k!='b' and t<.24:
            kk='bcdef'['bcdef'.index(k)-1];L={'b':4.6,'c':2,'d':4,'e':4.4}[kk];pr=screen(kk,L);x=int(SW*(1-eo(t/.24)));im=np.hstack([im[:,:],pr])[:,SW-(SW-x) if False else 0:SW*2];c=np.empty_like(pr);c[:,:x]=pr[:,SW-x:] if x else pr[:,:0];c[:,x:]=im[:,:SW-x];im=c
        phone(f,im,T,eo((t-.05)/.6) if k=='b' else (eo(1) if not(k=='f' and t>2.95) else 1-io((t-2.95)/.25)**2*.9))
        sd=1-.86*np.clip((yy-.635)/.11,0,1);f*=sd[:,:,None]
        if k in PP:
            t0,y=PP[k];q=t-t0
            if q>0: e=eo(q/.4);over(f,PC[k],540,y+4*math.sin(T*1.6),min(1,q/.12)*(1 if not(k=='f') else 1-io((t-2.95)/.2)),.72+.28*e+.05*math.sin(min(1,q/.4)*math.pi))
    elif k=='g': e=eo(t/.5);over(f,PC['g'],540,800,min(1,t/.15),.8+.2*e)
    elif k=='a': f*=(1-.66*np.clip((yy-.63)/.1,0,1))[:,:,None]
    for c in ([k] if k!='h' else ['h','m']):
        a0,a1,y=CP[c];q=t-a0;d=a1-a0
        if 0<=q<=d: inn=eo(q/.3) if c!='a' else max(.75,eo((q+.1)/.3));out=min(1,(d-q)/.12) if c=='h' else 1;over(f,cap[c],540,y+(1-inn)*46,inn*out)
    a=io((T-.4)/1.2)*io((26.9-T)/.5)
    if a>0: f[122:380,822:1080]=f[122:380,822:1080]*(1-BD[:,:,3:]/255*a)+BD[:,:,:3]*(BD[:,:,3:]/255*a)
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>2: # معاينة
        for T in map(float,sys.argv[2:]):
            for s in S:
                if s[1]<=T<s[2]: cv2.imwrite(f'h/pv_{T:05.2f}.png',cv2.resize(frame(s,load(s),round((T-s[1])*FPS)),(360,640),interpolation=cv2.INTER_AREA))
        sys.exit()
    with ThreadPoolExecutor(4) as x: Fs=list(x.map(load,S))
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',f'h/v{PART}.mp4'],stdin=subprocess.PIPE)
    J=[(q,i) for q,s in enumerate(S) for i in range(round((s[2]-s[1])*FPS))]
    with ThreadPoolExecutor(3) as x:
        for b in range(0,len(J),18):
            for o in x.map(lambda a:frame(S[a[0]],Fs[a[0]],a[1]).tobytes(),J[b:b+18]): enc.stdin.write(o)
    enc.stdin.close();enc.wait()

# لقطة وحدة: الواجهة وشبابيكها ← شباك ← الغرفة ← شباك الغرفة ← جبل النور
import cv2,numpy as np,subprocess,json,sys
W,H=1080,1920;io=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)));io5=lambda x:(lambda t:t*t*t*(t*(t*6-15)+10))(min(1,max(0,x)))
DA,DB,RA,RB,TE=4.9,6.25,9.6,10.75,15.0;N=int((TE+.6)*60)
F0=cv2.imread('ph/h_Exterior.jpg')[:,1130:3175];g=cv2.cvtColor(F0,cv2.COLOR_BGR2GRAY);th=cv2.adaptiveThreshold(cv2.GaussianBlur(g,(3,3),0),255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,81,16)
WN=[tuple(w) for w in json.load(open('win.json'))]
c,_=cv2.findContours(th,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for k in c:
    x,y,w,h=cv2.boundingRect(k)
    if 8<=w<=40 and 14<=h<=60 and cv2.contourArea(k)/(w*h)>.6 and .9<h/w<3.8 and 900<y<3130 and x<1500 and not any(abs(x+w/2-a-cc/2)<cc/2+3 and abs(y+h/2-b-d/2)<d/2+3 for a,b,cc,d in WN):WN.append((x,y,w,h))
SEL=min(WN,key=lambda w:abs(w[0]+w[2]/2-1552)+abs(w[1]+w[3]/2-1512));wx,wy,ww,wh=SEL;WC=(wx+ww/2,wy+wh/2);print(len(WN),SEL)
rg=np.random.default_rng(4);TM=[];
for w in WN:TM.append(.45+2.75*min(1,max(0,.72*rg.random()**.75+.28*(1-(w[1]-700)/2450))));
TM[WN.index(SEL)]=2.2
NT=F0.astype(np.float32)*np.float32([.46,.30,.25])
yy=np.linspace(0,1,F0.shape[0],dtype=np.float32)[:,None,None];NT*=.75+.35*yy
COL=np.zeros_like(NT);
for w,t in zip(WN,TM):
    x,y,a,b=w;v=.62+.38*rg.random();c=np.float32([95+50*rg.random(),190+22*rg.random(),255])*v;gx=np.linspace(0,1,b-4 if b>8 else b,dtype=np.float32)[:,None,None];COL[y+2:y+2+gx.shape[0],x+2:x+a-2]=c*(1.08-.35*gx)
MK=(COL.max(2)>0).astype(np.float32);tex=np.clip(F0.astype(np.float32).mean(2)/90,.45,1.15)[:,:,None]
LN=np.clip(NT*(1-MK[:,:,None])+COL*tex*MK[:,:,None]+cv2.GaussianBlur(COL,(0,0),16)*.75,0,255)
cv2.imwrite('lit.png',LN)
# نسخة نصف الدقة لمرحلة الإضاءة
hf=lambda a:cv2.resize(a,(1240,2204),interpolation=cv2.INTER_AREA)
Dh,Nh=hf(F0.astype(np.float32)),hf(NT);Ch=hf(COL*tex*MK[:,:,None]);Mh=hf(MK);k=1240/2045
TI=np.full(Mh.shape,99,np.float32)
for w,t in zip(WN,TM):
    x,y,a,b=[int(round(q*k)) for q in w];TI[max(0,y-2):y+b+2,max(0,x-2):x+a+2]=t
def lit(t):
    a=np.clip((t-TI)/.07,0,1);fl=a*(1+.9*np.exp(-np.clip(t-TI,0,9)*9));m=io((t-.1)/1.2);b=Dh*(1-m)+Nh*m;e=Ch*fl[:,:,None];al=(Mh*a)[:,:,None]
    gl=cv2.resize(cv2.GaussianBlur(cv2.resize(e,(310,551),interpolation=cv2.INTER_AREA),(0,0),3),(1240,2204));return np.clip(b*(1-al)+e+gl*.8,0,255)
RM=cv2.imread('ph/h_Guest-Room.jpg');a=cv2.imread('hi/w1.png');b=cv2.imread('hi/w2.png');PT=np.concatenate([a[:,:1080],b[:,40:]],1);PO=(2600,1540)
def mip(im):
    L=[im.astype(np.uint8)]
    while min(L[-1].shape[:2])>500:L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
MF,MR,MP=mip(LN),mip(RM),mip(PT)
def warp(M,L,s,tx,ty,bd=cv2.BORDER_REPLICATE): # بكسل المصدر*s + (tx,ty)
    i=min(len(M)-1,max(0,int(np.floor(np.log2(max(1e-6,1/s))+.35)))) if s<1 else 0;q=M[i];f=M[0].shape[1]/q.shape[1]
    return cv2.warpAffine(q,np.float32([[s*f,0,tx],[0,s*f,ty]]),(W,H),flags=cv2.INTER_LINEAR if s*f<2 else cv2.INTER_CUBIC,borderMode=bd).astype(np.float32)
def view(M,cx,cy,h,bd=cv2.BORDER_REPLICATE):s=H/h;return warp(M,0,s,540-cx*s,960-cy*s,bd)
def path(c0,h0,c1,h1,k):h=h0*(h1/h0)**k;q=(h-h1)/(h0-h1);return c1[0]+(c0[0]-c1[0])*q,c1[1]+(c0[1]-c1[1])*q,h
def zoom(im,z):return cv2.warpAffine(im,np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def rad(im,s):return im if s<.012 else sum(zoom(im,1+s*j/8) for j in range(9))/9
H1=wh*1.;hs=lambda t:3635-230*io(t/DA*.9);R0=(2901,2046.5);RH=4093;PC=(2866,1848);PH=498
def fcam(t):
    h=hs(t);c=(1022.5,1817.5+(-40)*io(t/DA));lim=lambda v,a,L:min(L-a,max(a,v));c=(lim(c[0],h*9/32,2045),lim(c[1],h/2,3635))
    if t<DA:return c[0],c[1],h
    return path(c,hs(DA),WC,H1,io5((t-DA)/(DB-DA))*.6+.4*((t-DA)/(DB-DA))**2)
def rcam(t):
    h=RH*(1-.07*io((t-DB)/(RA-DB)));
    q=(h-PH)/(RH-PH);c=(PC[0]+(R0[0]-PC[0])*q,PC[1]+(R0[1]-PC[1])*q)
    if t<RA:return c[0],c[1],h
    k=(t-RA)/(RB-RA);return path(c,RH*.93,PC,PH,io5(min(1,k))*.5+.5*min(1,k)**1.8) if k<1 else (PC[0],PC[1],PH)
def room(t):
    cx,cy,h=rcam(t);g=view(MR,cx,cy,h);a=io((1700-h)/600)
    if a>0:
        s=H/h;p=warp(MP,0,s/4,540+(PO[0]-cx)*s,960+(PO[1]-cy)*s);x0,y0=540+(PO[0]-cx)*s,960+(PO[1]-cy)*s;x1,y1=x0+550*s,y0+620*s
        X=np.clip(np.minimum(np.arange(W)-x0,x1-np.arange(W))/(12*s),0,1)[None,:,None];Y=np.clip(np.minimum(np.arange(H)-y0,y1-np.arange(H))/(12*s),0,1)[:,None,None];m=(X*Y*a).astype(np.float32);g=g*(1-m)+p*m
    return g
def gr(g,s=1.1,b=1.03):m=g.mean(2,keepdims=True);return np.clip((m+(g-m)*s)*b,0,255)
def frame(f):
    t=f/60
    if t<DB:
        cx,cy,h=fcam(t);s=H/h
        if t<DA-.02:
            q=s/k;g=cv2.warpAffine(lit(t),np.float32([[q,0,540-cx*s],[0,q,960-cy*s]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        else:
            g=view(MF,cx,cy,h)
            a=io((np.log(700)-np.log(h))/(np.log(700)-np.log(180)))
            if a>0:
                u=H1/RH*s;r=warp(MR,0,u,540+(WC[0]-cx)*s-R0[0]*u,960+(WC[1]-cy)*s-R0[1]*u);r=gr(r)
                x0,x1=540+(wx+.4-cx)*s,540+(wx+ww-.4-cx)*s;y0,y1=960+(wy+.2-cy)*s,960+(wy+wh-.2-cy)*s;e=max(1.,1.2*s)
                X=np.clip(np.minimum(np.arange(W)-x0,x1-np.arange(W))/e,0,1)[None,:,None];Y=np.clip(np.minimum(np.arange(H)-y0,y1-np.arange(H))/e,0,1)[:,None,None];m=(X*Y*a).astype(np.float32);g=g*(1-m)+r*m
            v=abs(np.log(fcam(min(DB,t+1/60))[2]/h))
            g=rad(g,min(.3,v*1.5))
        return g
    if t<RB+.3:
        g=gr(room(t));h=rcam(t)[2];v=abs(np.log(rcam(t+1/60)[2]/h));g=rad(g,min(.3,v*1.6))
        if t>RB-.12:
            q=io((t-RB+.12)/.4);n=cv2.imread(f'fra/{max(0,round((t-RB)*60)):05d}.jpg').astype(np.float32);g=rad(zoom(g,1+.35*q),.25*q)*(1-q)+rad(gr(n),.3*(1-q))*q
        return g
    return gr(cv2.imread(f'fra/{min(291,round((t-RB)*60)):05d}.jpg').astype(np.float32))
if __name__=='__main__':
    m=sys.argv[1]
    if m=='pos':json.dump([[round(540+(WC[0]-c[0])*H/c[2],1),round(960+(WC[1]-c[1])*H/c[2],1),round(wh*H/c[2],1)] for c in (fcam(f/60) for f in range(int(DB*60)))],open('pos.json','w'))
    elif m=='still':
        for f in map(int,sys.argv[2:]):cv2.imwrite(f'st/i{f:05d}.png',np.clip(frame(f),0,255))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);pr=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 11 -preset veryfast -pix_fmt yuv420p {sys.argv[4]}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):pr.stdin.write(np.clip(frame(f),0,255).astype(np.uint8).tobytes())
        pr.stdin.close();pr.wait()

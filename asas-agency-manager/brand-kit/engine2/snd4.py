import re
# محرك الأصوات 2: انتقالات تتبع حركة الصورة، ضربات بطبقات، شهقة قبل الكشف، صدى يناسب المكان، وجو حقيقي يسبق المشهد
import sys,os,json,subprocess,numpy as np;sys.path.insert(0,'../kit');import amb
from scipy.signal import stft,istft,fftconvolve,butter,sosfilt
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);cuts=C['cuts'];rg=np.random.default_rng(int(D*1000)%9973)
RV=dict(room=(.28,.10),hall=(.55,.16),lobby=(1.5,.2),haram=(1.9,.2),out=(.7,.12),air=(1.3,.22))
def kind(k):
    if k=='wind':return 'air'
    if k in('crowd','cn_yard','haram','sq2'):return 'haram'
    if 'lobby' in k or 'mall' in k or 'cafe' in k:return 'lobby'
    if 'street' in k or 'sign' in k or 'door' in k or 'bus' in k:return 'out'
    if 'corr' in k or 'hall' in k or 'lift' in k:return 'hall'
    return 'room'
FX=np.zeros((N+SR*3,2),np.float32)
def put(x,at,g=1,pan=0):
    if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    p=int(at*SR);o=max(0,-p);x=x[o:];p=max(0,p);n=min(len(x),len(FX)-p)
    if n>0:FX[p:p+n]+=x[:n]*g
CT=np.zeros_like(FX) # عدّاد الأرقام: لا ينخفض تحت الكلام
def nz(d):return rg.normal(0,1,int(d*SR)).astype(np.float32)
def norm(x):return x/np.abs(x).max()
def sweep(d,f0,fp,f1,w=.9,pk=.5,sharp=2.2): # ضجيج مرشح يتحرك تردده
    f,t,Z=stft(nz(d+.1),SR,nperseg=1024,noverlap=768);u=np.clip(t/d,0,1);lf=np.interp(u,[0,pk,1],np.log2([f0,fp,f1]));G=np.exp(-.5*((np.log2(np.maximum(f,20))[:,None]-lf)/w)**2);x=istft(Z*G,SR,nperseg=1024,noverlap=768)[1][:int(d*SR)];v=np.arange(len(x))/len(x);e=np.where(v<pk,(v/pk)**sharp,((1-v)/(1-pk))**(sharp*.9));return norm(x*e).astype(np.float32)
def move(x,a=-.85,b=.85):p=np.linspace(a,b,len(x));return np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*1.2
def whoosh(i): # يمشي من اليسار لليمين مثل السحب
    f=rg.uniform(.85,1.2);a=sweep(.62,260*f,2300*f,420*f,.85,.47);b=sweep(.5,900*f,6200*f,1500*f,.55,.5,3.2);n=len(a);b=np.pad(b,(int(.05*SR),n))[:n];return move(norm(a+.38*b))
def sub(d,f0,f1,dec):t=np.arange(int(d*SR))/SR;f=f1+(f0-f1)*np.exp(-t*22);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec);x[:96]*=np.linspace(0,1,96);return np.tanh(x*1.7).astype(np.float32)/.94
def click(fc,d=.03,q=.7):
    x=nz(d)*np.exp(-np.arange(int(d*SR))/SR*170);s=butter(2,[fc*(1-q*.5),min(fc*(1+q),20000)],'bandpass',fs=SR,output='sos');return norm(sosfilt(s,x)).astype(np.float32)
def thud(f=95,dec=26):return sub(.22,f*1.7,f,dec)
def impact(big=0):
    a=sub(1.5 if big else .5,150,38 if big else 46,2.7 if big else 8.5);n=len(a);b=sweep(.35,3500,900,300,1.2,.03,1.4);c=click(2600,.05);a[:len(b)]+=b*(.34 if big else .2);a[:len(c)]+=c*.3;return norm(a)
def riser(d):a=sweep(d,180,1500,6500,.75,.96,2.6);k=int(.03*SR);a[-k:]*=np.linspace(1,0,k);return move(a,-.3,.3)
def shutter():x=np.zeros(int(.2*SR),np.float32);a,b=click(3800,.035),click(2300,.05);x[:len(a)]+=a;p=int(.075*SR);x[p:p+len(b)]+=b*.8;return x

_SX={}
def sx(n,rate=1.):
    if n not in _SX:_SX[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../kit/sx/{n}.wav','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy();_SX[n]/=np.abs(_SX[n]).max()
    x=_SX[n]
    if rate!=1:k=np.arange(0,len(x)-1,rate);x=np.stack([np.interp(k,np.arange(len(x)),x[:,c]) for c in(0,1)],1).astype(np.float32)
    return x
HIT=dict(whlow=.16,whhigh=.145,whmid=.22,whdark=.325,whlong=.385,whairy=.241,ris1=.92,ris2=1.825,sub15=.365,sub1=.2,sw2=.055,swup=.065,sll=.09,slr=.1,keys=.39)
def cue(n,t,g=.6,rate=1.,pan=0):
    x=sx(n,rate);put(x if not pan else x*np.float32([1-max(0,pan),1+min(0,pan)]),t-HIT.get(n,0)/rate,g)
def heart(t,g=.9):put(sub(.34,82,46,15),t,g);put(sub(.26,72,40,19),t+.23,g*.62)
def clock(t,g=.6,hi=0):put(click(2900 if hi else 2100,.05,.35),t,g,.2 if hi else -.2);put(thud(190,60),t,g*.35)
def step(t,g=.6,s=1):put(sweep(.16,900,420,160,1.1,.12,1.2),t,g*.4,.25*s);put(thud(62,34),t,g)
def count(t,d,g=.6,n=34): # نقرة مع كل قفزة رقم: سريعة أول ثم تهدأ مع الرقم، وترتفع حدتها لين الوصول
    global FX
    last=-1;keep=FX;FX=CT
    for k in range(1,n+1):
        q=t+d*(1-(1-k/n)**(1/3))
        if q-last<.034:continue
        last=q;u=k/n;v=g*(.55+.6*u);p=.3*(1 if k%2 else -1);cue('tap',q,v*1.1,1.15+.75*u,p);put(click(1900+1700*u,.03,.45),q,v*.8,p);put(thud(150+90*u,55),q,v*.35)
    FX=keep
def bus(t,g=.6): # مرور حافلة من جهة لجهة
    x=sweep(1.5,120,260,90,1.1,.5,1.6)+.5*sweep(1.5,500,1300,350,.9,.5,2.4);put(move(norm(x),-1,1),t,g)
FN=dict(heart=heart,clock=clock,step=step,count=count,bus=bus)
TX=dict(tap=('tap',.55),tick=('tick',.5),swish=('sw2',.3),hit=('hit',.6),tog=('tog',.3),none=None)
TRS=dict(w=[('whhigh',.55),('sll',.6),('slr',.6)],u=[('swup',.55),('whlow',.5)],x=[('boomtight',.6),('shut',.7)],d=[('whmid',.55)],s=[('whlong',.55)],i=[('whairy',.55)],g=[('sw2',.5),('swup',.45)],f=[('whairy',.2)],p=[('whlow',.5)],k=[('shut',.6)],h=[('whmid',.5),('whlow',.5)],v=[('whlow',.5)],c=[('hit',.6)],z=[('boomdark',.6)])
big=C.get('big',[]);hits=[h for h in C['hits'] if all(abs(h-b)>.12 for b in big)]
if C.get('open','std')=='std':put(impact(),.03,.62);put(sweep(.7,300,2600,500,.9,.12,1.8),0,.42)
KT=C.get('tr') or ['h']*len(cuts)
for q,x in enumerate(cuts[1:-1]):
    k_=KT[q+1];L_=TRS.get(k_,TRS['h']);n_,g_=L_[(q+C.get('seed',0))%len(L_)];cue(n_,x,g_,rg.uniform(.92,1.1))
    if k_ in'zx':cue('ris1',x,.32)
    if k_ in'psd':cue('hit',x+.2,.45)
last=-9;TS=C.get('txs',['tap'])
for q,x in enumerate(hits):
    if any(a-.05<=x<=b+.05 for a,b in C.get('mute',[])):continue
    w=TX[TS[q%len(TS)]]
    if w:g=.6 if x-last<.5 else 1;last=x;cue(w[0],x,w[1]*g,rg.uniform(.9,1.15),rg.uniform(-.25,.25))
for c in C.get('fx',[]):
    n,t_,*r=c
    if n in FN:FN[n](t_,*r)
    else:cue(n,t_,*r)
for x in big:
    r=min(1.1,max(.5,x-.2));put(riser(r),x-r-.05,.5);put(impact(1),x,.95);put(whoosh(9),x-.2,.45)
for k,x in C.get('foley',[]):put(dict(shutter=shutter)[k](),x,.7)
rooms=C['rooms'];wet=np.zeros_like(FX);t=np.arange(len(FX))/SR
for kd in set(map(kind,rooms)):
    d,g=RV[kd];m=np.zeros(len(FX),np.float32)
    for i,k in enumerate(rooms):
        if kind(k)==kd:m+=np.clip((t-cuts[i]+.12)/.24,0,1)*np.clip(((cuts[i+1] if i<len(rooms)-1 else 1e9)-t+.12)/.24,0,1)
    ir=np.stack([nz(d*1.3),nz(d*1.3)],1)*np.exp(-np.arange(int(d*1.3*SR))/SR*6.9/d)[:,None];ir=sosfilt(butter(1,[250,6500 if d<1 else 4200],'bandpass',fs=SR,output='sos'),ir,axis=0);ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
    for c in(0,1):wet[:,c]+=fftconvolve(FX[:,c]*m,ir[:,c])[:len(FX)]*g*2.0
S=(FX+wet)[:N];VO=np.zeros(N,np.float32)
OUTV=re.compile(r'(rj/raw/(0|1[0-9]\.|6[49]|7[03-8]|8[07])|n7/raw/|n8/raw/0|vo/raw/(4[5-9]|5)|n3/raw/01|dl/raw/01|n5/raw/01|n6/raw/15|cn/raw/0[1-6])')
NAT=np.zeros((N,2),np.float32);NM=np.zeros(N,np.float32) # nat: صوت التصوير الأصلي بشارعه (ستيريو، بلا عزل)
for f,a,b,at,*g in C.get('vo',[]):
    HP,NR=85,9;src='../'+f
    if C.get('nat') and f.startswith('rj/raw/'):
        i=int(np.searchsorted(cuts,at+.02,'right'))-1;st=max(0,cuts[i]-.1);ss=a-(at-st);lead=max(0,-ss);ss=max(0,ss);dur=cuts[i+1]-st+.14-lead
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-t',f'{dur:.3f}','-i',src,'-vn','-ac','2','-ar','48000','-af','highpass=f=105,equalizer=f=260:t=q:w=1:g=-2,equalizer=f=3400:t=q:w=.9:g=5,treble=g=5:f=7000,acompressor=threshold=-20dB:ratio=2:attack=8:release=180','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
        r=np.sqrt(np.convolve((x**2).mean(1),np.ones(9600)/9600,'same'));x*=.15/np.percentile(r,80);k=int(.22*SR);x[:k]*=np.sin(np.linspace(0,np.pi/2,k))[:,None];x[-k:]*=np.cos(np.linspace(0,np.pi/2,k))[:,None]
        p=int((st+lead)*SR);n=min(len(x),N-p);NAT[p:p+n]+=x[:n];NM[p:p+n]=1;continue
    if OUTV.search(f): # كلام في الشارع: يُفصل الصوت عن ضجيج الشارع والهواء
        nm=f.replace('/','_').rsplit('.',1)[0]+'.wav';src='../dn/out/'+nm;NR=4
        if not os.path.exists(src):
            subprocess.run(['ffmpeg','-v','error','-y','-i','../'+f,'-vn','-ac','1','-ar','48000','../dn/in/'+nm],check=True);subprocess.run(['../dn/df','-o','../dn/out','../dn/in/'+nm],check=True,capture_output=True);os.remove('../dn/in/'+nm)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,a-.02)),'-t',str(b-a+.06),'-i',src,'-vn','-ac','1','-ar','48000','-af',f'highpass=f={HP},afftdn=nr={NR}:nf=-38,equalizer=f=3000:t=q:w=1.2:g=2.5,acompressor=threshold=-24dB:ratio=3:attack=5:release=110','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    r=np.sqrt(np.convolve(x**2,np.ones(9600)/9600,'same'));x*=.15/np.percentile(r,80);k=int(.04*SR);x[:k]*=np.linspace(0,1,k);k=int(.16*SR);x[-k:]*=np.cos(np.linspace(0,np.pi/2,k))**1.5;p=int(at*SR);n=min(len(x),N-p);VO[p:p+n]+=x[:n]*(g[0] if g else 1)
bg=amb.track(cuts,rooms,N,.38)*C.get('ambg',1.25)
e=np.sqrt(np.convolve((S**2).mean(1),np.ones(2400)/2400,'same'));dk=np.convolve(np.clip(e/.12,0,1),np.ones(7200)/7200,'same');bg*=(1-.45*dk)[:,None]
ev=np.sqrt(np.convolve(VO**2,np.ones(4800)/4800,'same'));dv=np.convolve(np.clip(ev/.05,0,1),np.ones(9600)/9600,'same')[:,None];bg*=1-.62*dv;bg*=(1-.85*np.convolve(NM,np.ones(9600)/9600,'same'))[:,None];S=S*(1-.6*dv)+np.tanh(VO*1.15)[:,None]*.62+np.tanh(NAT*1.15)*.62
A=S*1.3+CT[:N]*.85+bg*1.2;k=int(.5*SR);A[-k:]*=np.linspace(1,0,k)[:,None];A[:240]*=np.linspace(0,1,240)[:,None]
A.astype(np.float32).tofile('mix.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','mix.f32','-map','0:v','-map','1:a','-af','acompressor=threshold=-14dB:ratio=2:attack=12:release=160:makeup=1.55,alimiter=limit=0.8:level=0:attack=2:release=70','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','raw.mp4'],check=True)

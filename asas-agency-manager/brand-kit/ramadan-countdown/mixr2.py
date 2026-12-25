# usage: mixr.py N  — صوت مازن واضح فوق الخلفية: الأجواء أخفض من الكلام بنحو 22 ديسيبل
import sys,subprocess,numpy as np
SR=48000;D=21.6;N=int(D*SR);NUM=sys.argv[1]
rd=lambda f,ch=2:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
A=np.zeros((N,2),np.float32);B=np.zeros((N,2),np.float32);V=np.zeros(N,np.float32)
def nz(x,db): return x*(10**(db/20)/(np.sqrt((x**2).mean())+1e-9))
def add(o,x,at,g=1,fi=.02,fo=.05,dur=None):
    if dur: x=x[:int(dur*SR)]
    x=x.copy();a,b=int(fi*SR),int(fo*SR);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];p=int(at*SR);x=x[:N-p];o[p:p+len(x)]+=x*g
def loop(x,d):
    f=int(.5*SR);y=x.copy()
    while len(y)<d*SR: w=np.linspace(0,1,f)[:,None];y=np.concatenate([y[:-f],y[-f:]*(1-w)+x[:f]*w,x[f:]])
    return y[:int(d*SR)]
sky,cor,har=[nz(rd(f'px/{i}.mp4'),-27) for i in(20324052,3309006,20710425)]
pk=lambda x:x/np.abs(x).max()
add(A,loop(sky,6.3),0,1,.05,.4);add(A,loop(cor,4),6.0,1,.3,.4);add(A,loop(sky,5.4),9.6,1,.2,.4);add(A,loop(har,6.9),14.7,1,.3,1.2)
imp,wh,tk=[pk(rd(f'sfx/{i}.mp3')) for i in(788,1461,1059)]
one=tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.09*SR)]
def sub(d=.6,f0=95,f1=40):
    n=int(d*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*9);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5.5);x=np.tanh(x*2.2)*.7;x[:96]*=np.linspace(0,1,96);return np.repeat(x[:,None],2,1).astype(np.float32)
def rise(d=.55):
    n=int(d*SR);r=np.random.default_rng(5).normal(0,1,(n,2));k=np.fft.rfftfreq(n,1/SR);out=np.zeros((n,2));t=np.linspace(0,1,n)
    for lo,hi,p in((300,1200,1.2),(1200,3500,2.2),(3500,9000,3.6)):
        F=np.fft.rfft(r,axis=0);F[(k<lo)|(k>hi)]=0;b=np.fft.irfft(F,n,axis=0);out+=b/np.abs(b).max()*(t**p)[:,None]
    out[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))[:,None];return pk(out.astype(np.float32))
SB,RS=sub(),rise();H=imp[int(2.05*SR):int(3.5*SR)];OP=imp[int(1.93*SR):int(4.6*SR)]
add(B,OP,0,.42,.05,1.2);add(B,wh,0,.45);add(B,SB,.05,.55)
for q,t in enumerate(np.linspace(0,1.1,14)**1.15):add(B,one,float(t),.34+.012*q,.001,.03)
add(B,H,1.14,.5,.004,.8);add(B,SB,1.14,.6)
for k,t in enumerate((3.1,4.6,6.1,8.2,9.7,11.0,12.2,13.5,14.8,17.8)):
    big=t in(3.1,6.1,9.7,14.8,17.8);add(B,wh,t-.17,.62);add(B,H,t+.02,.45 if big else .3,.004,.7);add(B,SB,t+.02,.6 if big else .36)
    if big:add(B,RS,t-.5,.26)
for q in range(7):add(B,one,3.35+q*.38,.24,.001,.03)
v=rd('vr/v.mp3',1)[:,0];w=rd('vr/w.mp3',1)[:,0]
def mn(x,a,b): # أهدأ نقطة (إغلاق الكاف)
    h=int(.006*SR);r=[np.sqrt((x[i:i+h]**2).mean()) for i in range(int(a*SR),int(b*SR),h//2)];i=int(np.argmin(r));print('cut',round(a+i*h/2/SR,3),round(20*np.log10(r[i]+1e-9)));return int(a*SR)+i*h//2
c1,c2=mn(v,7.74,7.95),mn(v,9.40,9.54);x=int(.006*SR);r=np.linspace(0,1,x)
fat=np.concatenate([v[int(6.5*SR):c1-x],v[c1-x:c1]*(1-r)+v[c2-x:c2]*r,v[c2:int(10.06*SR)]])
bk=rd('vh/12.mp3',1)[:,0]
S=[(v[0:int(3.0*SR)],.08,1.04),(v[int(3.18*SR):int(6.22*SR)],3.1,1.03),(fat,6.12,1),(v[int(8.73*SR):int(10.06*SR)],8.18,1),(v[int(31.72*SR):int(33.0*SR)],9.7,1),(v[int(14.18*SR):int(15.35*SR)],11.0,1),(w[int(1.36*SR):int(2.66*SR)],12.2,1),(w[int(2.98*SR):int(4.2*SR)],13.5,1),(v[int(19.88*SR):int(22.68*SR)],14.84,1),(bk[int(2.13*SR):int(4.76*SR)],18.05,1)]
last=0
for s,at,tp in S:
    if tp!=1: s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=s.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32)
    s=s.copy();f=int(.015*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
    ac=np.abs(s)>.01;s*=10**(-17/20)/np.sqrt((s[ac]**2).mean());p=int(at*SR);V[p:p+len(s)]+=s;print(round(at,2),round(at+len(s)/SR,2),'OVERLAP' if at<last else '');last=at+len(s)/SR
act=(np.abs(V)>.01).astype(np.float32);e=np.convolve(act[::480],np.ones(24)/24,'same');e=np.clip(e*4,0,1);e=np.convolve(e,np.ones(14)/14,'same');E=np.interp(np.arange(N),np.arange(len(e))*480,e)
bg=A*(1-.8*E)[:,None]+B*(1.25-.74*E)[:,None]
sp=E>.95;print('voice-bg dB',round(20*np.log10(np.sqrt((V[act>0]**2).mean())/np.sqrt((bg[sp]**2).mean())),1))
y=bg+np.tanh(V)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i',f'rw_{NUM}f.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=1.2dB,alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',f'ramadan-{NUM}-sync.mp4'],input=y.astype(np.float32).tobytes(),check=True)

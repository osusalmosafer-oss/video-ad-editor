import subprocess,numpy as np
SR=48000;D=29.45;N=int(D*SR);A=np.zeros((N,2),np.float32);X=np.zeros((N,2),np.float32);R='../real/'
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
pk=lambda x:x/np.abs(x).max()
def add(x,t,g,pan=0,o=None):
    o=X if o is None else o
    p=int(t*SR)
    if p<0:x=x[-p:];p=0
    x=x[:N-p]*np.float32([1-max(0,pan),1+min(0,pan)]);o[p:p+len(x)]+=x*g
def fade(x,a,b):
    x=x.copy();a,b=int(a*SR),int(b*SR);x[:a]*=np.linspace(0,1,a)[:,None]**2;x[-b:]*=np.linspace(1,0,b)[:,None]**2;return x
im,wh,tk=[pk(rd(R+f'sfx/{i}.mp3')) for i in(788,1461,1059)]
full=lambda a,b,fo:fade(im[int(a*SR):int(b*SR)],.05,fo)
nz=lambda x,db:x*10**(db/20)/np.sqrt((x**2).mean())
h1,h2=nz(rd(R+'px/20710425.mp4'),-25),nz(rd(R+'px/3309006.mp4'),-25)
# أجواء الحرم: حاضرة مع الإطلالة، وتختفي داخل الغرف
add(fade(h1[:int(4.9*SR)],.05,1.2),0,1,0,A);add(fade(h2[:int(6*SR)],1.4,.8),18.7,1,0,A);add(fade(h1[:int(5*SR)],.8,1.5),24.4,.6,0,A)
add(full(1.93,4.6,1.2),0,.42);add(wh,0,.45)
add(fade(im[int(1.1*SR):int(2.3*SR)],.3,.1),1.25,.55) # صعود قبل الابتعاد
add(full(2.02,5,1.5),2.42,.5);add(wh,4.05,.4,.3) # الستارة
add(fade(im[int(1.3*SR):int(2.3*SR)],.3,.08),4.72,.4);add(full(2.02,5.2,1.6),5.75,.6);add(wh,5.6,.5)
for k,t in enumerate((8.35,10.35,12.05,14.05,15.55)): add(wh,t-.17,.62,.35*(-1)**k);add(full(2.05,3.3,.8),t+.1,.34)
add(wh,16.7,.35)
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
for q in np.linspace(0,1,9):add(one,17.4+1.7*q**.8,.12+.12*q)
add(fade(im[int(.9*SR):int(2.3*SR)],.4,.08),17.95,.5);add(full(2.02,6,2),19.35,.62)
add(wh,22.18,.62);add(full(2.05,4,1),22.45,.4);add(wh,24.8,.45);add(full(2.02,5.4,1.8),25.05,.45)
for t in(25.35,25.75,26.1):add(one,t,.22)
BIG=[(0.02, 0.8), (2.37, 1), (5.75, 1.1), (8.35, 1), (10.35, 1), (12.05, 1), (14.05, 1), (15.55, 0.9), (19.42, 1.15), (22.35, 1), (24.95, 1)]
SMALL=[4.55, 16.85, 25.35, 26.1]
# طبقة القوة: صعود ثم ضربة عميقة مع كل انتقال (نفس فيديو الروضة)
Z=np.zeros((N,2),np.float32);SHORT=(2.37,28.42) # ضربات قصيرة الذيل: بعدها كلام مباشرة
def sub(d=.6,f0=95,f1=40):
    n=int(d*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*9);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5.5);x=np.tanh(x*2.2)*.7;x[:96]*=np.linspace(0,1,96);return np.repeat(x[:,None],2,1).astype(np.float32)
def rise(d=.55):
    n=int(d*SR);r=np.random.default_rng(5).normal(0,1,(n,2));k=np.fft.rfftfreq(n,1/SR);out=np.zeros((n,2));t=np.linspace(0,1,n)
    for lo,hi,p in((300,1200,1.2),(1200,3500,2.2),(3500,9000,3.6)):
        F=np.fft.rfft(r,axis=0);F[(k<lo)|(k>hi)]=0;b=np.fft.irfft(F,n,axis=0);out+=b/np.abs(b).max()*(t**p)[:,None]
    out[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))[:,None];return pk(out.astype(np.float32))
SB,RS=sub(),rise();n1,n2=int(2.08*SR),int(2.7*SR);CR=im[n1:n2]*np.linspace(1,0,n2-n1)[:,None];TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None]
def addz(x,t,g,pan=0):
    p=int(t*SR)
    if p<0:x=x[-p:];p=0
    x=x[:N-p]*np.float32([1-max(0,pan),1+min(0,pan)]);Z[p:p+len(x)]+=x*g
for k,(t,g) in enumerate(BIG):
    if t>.5 and t!=28.42:addz(RS,t-.55,.26*g,.25*(-1)**k)
    sh=t in SHORT;addz(TH if sh else SB,t,.62*g);addz(CR[:int(.25*SR)]*np.linspace(1,0,int(.25*SR))[:,None] if sh else CR,t,.3*g)
for t in SMALL:addz(TH,t,.34)
V=np.zeros(N,np.float32);last=0
for i,a,b,at,tp in [(0,.05,1.4,.35,1),(0,1.75,3.22,2.65,.93),(1,0,2.5,5.98,1),(2,0,.8,8.6,1),(2,1.2,2.76,10.4,1),(2,2.96,4.3,12.2,1),(2,4.53,5.86,14.1,1),(2,6.07,6.95,15.62,1),(3,0,1.3,17.1,1),(3,1.53,3.28,19.5,1),(3,3.6,5.2,22.55,1),(4,0,4.05,25.15,1)]:
    v=rd(f'vo/{i}.mp3').mean(1)[int(a*SR):int(b*SR)]
    if tp!=1: v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=v.tobytes(),capture_output=True).stdout,np.float32)
    v=v.copy();f=int(.012*SR);v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f);q=np.abs(v)>.01;v*=10**(-16/20)/np.sqrt((v[q]**2).mean());p=int(at*SR);v=v[:N-p];V[p:p+len(v)]+=v;print(at,round(at+len(v)/SR,2),'OVERLAP' if at<last else '');last=at+len(v)/SR
act=np.abs(V)>.01
def env(w,sm): e=np.convolve(act[::480].astype(float),np.ones(w)/w,'same');e=np.convolve(np.clip(e*4,0,1),np.ones(sm)/sm,'same');return np.interp(np.arange(N),np.arange(len(e))*480,e)
E,Q=env(80,40),env(16,10);A*=(.5*(1-E)+.17*E)[:,None];X*=(1.15*(1-Q)+1.0*Q)[:,None]
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);sp=Q>.95;print('voice',db(V[act]),'amb',db(A[sp]),'fx',db(X[sp]))
Z*=(1.5*(1-Q)+.95*Q)[:,None];Y=A+X+Z;Y[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None];A=Y+np.tanh(V)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','fairmont-final-v2.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=0.3dB,alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','fairmont-strong.mp4'],input=A.astype(np.float32).tobytes(),check=True)

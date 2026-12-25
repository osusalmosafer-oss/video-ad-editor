import subprocess,numpy as np
SR=48000;D=32.0;N=int(D*SR);A=np.zeros((N,2),np.float32);R='./'
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
pk=lambda x:x/np.abs(x).max()
def add(x,t,g,pan=0):
    p=int(t*SR)
    if p<0:x=x[-p:];p=0
    x=x[:N-p]*np.float32([1-max(0,pan),1+min(0,pan)]);A[p:p+len(x)]+=x*g
def fade(x,a,b):
    x=x.copy();a,b=int(a*SR),int(b*SR);x[:a]*=np.linspace(0,1,a)[:,None]**2;x[-b:]*=np.linspace(1,0,b)[:,None]**2;return x
im,wh,tk=[pk(rd(R+f'sfx/{i}.mp3')) for i in(788,1461,1059)]
full=lambda a,b,fo:fade(im[int(a*SR):int(b*SR)],.05,fo)
nz=lambda x,db:x*10**(db/20)/np.sqrt((x**2).mean())
z=rd('../mj/night20/renders/final-nobed.mp4')[:N];A[:len(z)]+=z
BIG=[(0.02, 0.7), (1.67, 1.1), (3.5, 1), (8.0, 1), (11.5, 1), (16.0, 1), (20.0, 1), (22.7, 1), (25.28, 1), (28.42, 0.9)]
SMALL=[6.8, 9.15, 12.3, 12.95, 14.3, 17.0, 18.9, 21.6, 23.25, 23.49, 23.73, 26.7]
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
for i,a,b,at,tp in [(4,0,2.55,.8,1),(5,0,4.32,3.55,1),(6,0,2.28,8.2,1),(7,0,.96,11.6,1),(7,1.28,2.26,13.4,1),(7,2.63,3.72,16.15,1),(7,3.89,5.43,17.5,1),(8,0,2.47,20.05,1),(8,2.76,4.3,22.65,1),(9,0,1.54,24.62,1.1),(9,1.74,3.26,26.04,1.1),(9,3.43,4.47,27.44,1.1),(9,4.77,5.72,28.75,1),(9,5.96,7.0,29.85,1)]:
    v=rd(f'vn/{i}.mp3').mean(1)[int(a*SR):int(b*SR)]
    if tp!=1: v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=v.tobytes(),capture_output=True).stdout,np.float32)
    v=v.copy();f=int(.012*SR);v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f);q=np.abs(v)>.01;v*=10**(-16/20)/np.sqrt((v[q]**2).mean());p=int(at*SR);v=v[:N-p];V[p:p+len(v)]+=v;print(at,round(at+len(v)/SR,2),'OVERLAP' if at<last-.01 else '');last=at+len(v)/SR
act=np.abs(V)>.01
def env(w,sm): e=np.convolve(act[::480].astype(float),np.ones(w)/w,'same');e=np.convolve(np.clip(e*4,0,1),np.ones(sm)/sm,'same');return np.interp(np.arange(N),np.arange(len(e))*480,e)
E,Q=env(80,40),env(16,10);A*=(.8*(1-Q)+.42*Q)[:,None]
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);sp=Q>.95;print('voice',db(V[act]),'fx',db(A[sp]))
Z*=(1.5*(1-Q)+.95*Q)[:,None];A=A*(.85+.35*(1-Q))[:,None]+Z;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None];A=A+np.tanh(V)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','night20-final.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=0.3dB,alimiter=limit=0.76:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','night20-strong.mp4'],input=A.astype(np.float32).tobytes(),check=True)

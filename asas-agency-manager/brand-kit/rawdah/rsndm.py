import subprocess,numpy as np
SR=48000;D=45.8;N=int(D*SR);A=np.zeros((N,2),np.float32);R='./'
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
pk=lambda x:x/np.abs(x).max()
M=lambda t:t
def add(x,t,g,pan=0):
    t=M(t)
    p=int(t*SR)
    if p<0:x=x[-p:];p=0
    x=x[:N-p]*np.float32([1-max(0,pan),1+min(0,pan)]);A[p:p+len(x)]+=x*g
def fade(x,a,b):
    x=x.copy();a,b=int(a*SR),int(b*SR);x[:a]*=np.linspace(0,1,a)[:,None]**2;x[-b:]*=np.linspace(1,0,b)[:,None]**2;return x
im,wh,tk=[pk(rd(R+f'sfx/{i}.mp3')) for i in(788,1461,1059)]
full=lambda a,b,fo:fade(im[int(a*SR):int(b*SR)],.05,fo)
nz=lambda x,db:x*10**(db/20)/np.sqrt((x**2).mean())
h1,h2=nz(rd(R+'px/20710425.mp4'),-27),nz(rd(R+'px/3309006.mp4'),-27)
def loop(x,n):
    f=SR//2;y=x.copy()
    while len(y)<n: w=np.linspace(0,1,f)[:,None];y=np.concatenate([y[:-f],y[-f:]*(1-w)+x[:f]*w,x[f:]])
    return y[:n]
AMB=loop(np.concatenate([h1,h2]),N);e=np.interp(np.arange(N)/SR,[0,3,4,D-1,D],[.7,.7,.4,.4,0])[:,None];AMB*=e
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(full(2.05,3,.6),.42,.2)
def cnt(t0,d,n):
    for q in np.linspace(0,1,n):add(one,t0+d*q**1.35,.3+.14*q,.3*(q-.5))
    add(full(2.05,3.3,.8),t0+d+.02,.42)
for k,t in enumerate((2.3,5.7,12.8,17.4,25.65,30.45,35.9,40.3)):add(wh,t-.2,.62 if t!=5.7 else .35,.35*(-1)**k);add(full(2.05,3.7,1),t+.12,.4 if t!=5.7 else .2)
cnt(14.15,1.0,18);cnt(22.75,.75,12)
for t in(3.45,15.4,18.8,20.75,25.85,27.12,28.85,30.85,32.5,34.3,37.5,38.6,42.8,43.6):add(one,t,.42);add(full(2.08,2.6,.4),t+.02,.26)
for q in range(9):add(one,23.6+q*.2,.16)
# طبقة القوة: صعود ثم ضربة عميقة مع كل انتقال
def sub(d=.6,f0=95,f1=40):
    n=int(d*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*9);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5.5);x=np.tanh(x*2.2)*.7;x[:96]*=np.linspace(0,1,96);return np.repeat(x[:,None],2,1).astype(np.float32)
def rise(d=.55):
    n=int(d*SR);r=np.random.default_rng(5).normal(0,1,(n,2));k=np.fft.rfftfreq(n,1/SR);out=np.zeros((n,2));t=np.linspace(0,1,n)
    for lo,hi,p in((300,1200,1.2),(1200,3500,2.2),(3500,9000,3.6)):
        F=np.fft.rfft(r,axis=0);F[(k<lo)|(k>hi)]=0;b=np.fft.irfft(F,n,axis=0);out+=b/np.abs(b).max()*(t**p)[:,None]
    out[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))[:,None];return pk(out.astype(np.float32))
SB,RS=sub(),rise()
for k,t in enumerate([0.05,2.3,12.8,17.4,25.65,30.45,35.9,40.3]):add(RS,t-.5,.26,.25*(-1)**k);add(SB,t+.02,.62);add(im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None],t+.02,.3)
for t in [3.45,15.15,18.8,20.75,22.65,25.85,27.12,28.85,30.85,32.5,34.3,37.5,38.6,42.8]:add(SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None],t,.34)
V=np.zeros(N,np.float32);last=0
for i,a,b,at,tp in [(0, 0, 1.98, 0.12, 1), (1, 0, 1.16, 2.34, 1.04), (1, 1.44, 3.62, 3.47, 1.06), (2, 0, 2.93, 5.82, 1), (2, 3.27, 7.2, 8.78, 1), (3, 0, 4.42, 12.86, 1), (4, 0, 1.3, 17.46, 1.05), (4, 1.4, 3.42, 18.74, 1.05), (4, 3.52, 5.4, 20.7, 1.05), (4, 5.6, 8.6, 22.6, 1.05), (5, 0, 1.24, 25.72, 1), (5, 1.64, 3.12, 27.06, 1), (5, 3.28, 4.9, 28.66, 1), (6, 0, 1.68, 30.52, 1), (6, 1.95, 3.74, 32.26, 1), (6, 3.94, 5.5, 34.16, 1), (7, 0, 1.6, 35.96, 1.04), (7, 1.77, 2.92, 37.52, 1.04), (7, 3.03, 4.3, 38.7, 1.04), (8, 0, 2.42, 40.36, 1), ('bookg', .3, 2.3, 42.8, 1)]:
    v=rd(f'vr2/{i}.mp3').mean(1)[int(a*SR):int(b*SR)]
    if tp!=1: v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=v.tobytes(),capture_output=True).stdout,np.float32)
    v=v.copy();f=int(.012*SR);v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f);q=np.abs(v)>.01;v*=10**(-16/20)/np.sqrt((v[q]**2).mean());p=int(at*SR);v=v[:N-p];V[p:p+len(v)]+=v;print(at,round(at+len(v)/SR,2),'OVERLAP' if at<last-.01 else '');last=at+len(v)/SR
act=np.abs(V)>.01
def env(w,sm): e=np.convolve(act[::480].astype(float),np.ones(w)/w,'same');e=np.convolve(np.clip(e*4,0,1),np.ones(sm)/sm,'same');return np.interp(np.arange(N),np.arange(len(e))*480,e)
E,Q=env(80,40),env(16,10);AMB*=(.6*(1-E)+.22*E)[:,None];A*=(2.0*(1-Q)+1.12*Q)[:,None];c0,c1=int(5.4*SR),int(12.55*SR);A[c0:c1]*=.42
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);sp=Q>.95;print('voice',db(V[act]),'amb',db(AMB[sp]),'fx',db(A[sp]))
A=A+AMB;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None];A=A+np.tanh(V)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','h/rwds.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=-0.4dB,alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','rawdah-madinah.mp4'],input=A.astype(np.float32).tobytes(),check=True)

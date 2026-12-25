import subprocess,json,numpy as np
C=json.load(open('conf.json'))
SR=48000;D=29.6;N=int(D*SR);A=np.zeros((N,2),np.float32);R='../real/'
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
AMB=loop(np.concatenate([h1,h2]),N);e=np.interp(np.arange(N)/SR,[0,2.9,3.2,7.5,7.8,11.8,12.1,13.1,13.4,16.3,16.6,25.4,25.8,D-1,D],[.8,.8,.12,.12,.6,.6,.12,.12,.6,.6,.12,.12,.5,.5,0])[:,None];AMB*=e
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
CUT=C['cuts'][1:-1]
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45)
for i in range(24):add(one,.25+i*.035,.16+.008*i,.5-i/24)
add(full(2.05,3.5,.9),1.7,.5)
for i in range(4):add(one,1.78+i*.06,.3)
for k,t in enumerate(CUT):add(wh,t-.2,.62,.4*(-1)**k);add(full(2.05,3.0,.7),t-.02,.3)
for i in range(20):add(one,7.74+1.1*(i/19)**.8,.26+.012*i,.5-i/20)
add(full(2.05,3.3,.8),8.86,.45)
for i in range(6):add(one,13.87+i*.07,.34,.5-i/12)
SM=(3.3,4.55,6.45,9.77,11.31,12.48,13.4,14.2,14.7,17.05,18.05,19.93,20.45,21.9,23.15,24.35,26.2,27.8)
for t in SM:add(one,t,.42);add(full(2.08,2.6,.4),t+.02,.24)
# طبقة القوة: صعود ثم ضربة عميقة مع كل انتقال
def sub(d=.6,f0=95,f1=40):
    n=int(d*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*9);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5.5);x=np.tanh(x*2.2)*.7;x[:96]*=np.linspace(0,1,96);return np.repeat(x[:,None],2,1).astype(np.float32)
def rise(d=.55):
    n=int(d*SR);r=np.random.default_rng(5).normal(0,1,(n,2));k=np.fft.rfftfreq(n,1/SR);out=np.zeros((n,2));t=np.linspace(0,1,n)
    for lo,hi,p in((300,1200,1.2),(1200,3500,2.2),(3500,9000,3.6)):
        F=np.fft.rfft(r,axis=0);F[(k<lo)|(k>hi)]=0;b=np.fft.irfft(F,n,axis=0);out+=b/np.abs(b).max()*(t**p)[:,None]
    out[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))[:,None];return pk(out.astype(np.float32))
SB,RS=sub(),rise()
TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];RS=rise(.34)
add(SB,.03,.55);add(SB,1.7,.66);add(rise(.5),1.2,.2);add(SB,8.88,.62)
for k,t in enumerate(CUT):add(RS,t-.34,.24,.25*(-1)**k);add(SB if t in(10.72,25.6) else TH,t-.03,.64);add(im[int(2.08*SR):int(2.4*SR)]*np.linspace(1,0,int(2.4*SR)-int(2.08*SR))[:,None],t-.03,.3)
for t in SM:add(TH,t,.32)
V=np.zeros(N,np.float32);last=0
for i,a,b,at,tp in [(4, 0, 2.55, 0.35, 1), (5, 0, 4.32, 3.15, 1), ('n20', .1, 2.1, 7.86, 1), ('nw1', .1, .96, 10.85, 1), (7, 1.28, 2.26, 12.0, 1), (7, 2.63, 3.72, 13.35, 1), (7, 3.89, 5.43, 14.6, 1), (8, 0, 2.47, 16.55, 1), (8, 2.76, 4.3, 19.25, 1), ('nt1', .1, 1.5, 21.08, 1), ('nt1', 1.68, 3.2, 22.72, 1), (9, 3.43, 4.47, 24.35, 1), (9, 4.77, 5.72, 25.75, 1), (9, 5.96, 7.0, 26.85, 1)]:
    v=rd(f'../vb/{i}.mp3' if str(i)[0]=='n' else f'../real/vn/{i}.mp3').mean(1)[int(a*SR):int(b*SR)]
    if tp!=1: v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=v.tobytes(),capture_output=True).stdout,np.float32)
    v=v.copy();f=int(.012*SR);v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f);q=np.abs(v)>.01;v*=10**(-16/20)/np.sqrt((v[q]**2).mean());p=int(at*SR);v=v[:N-p];V[p:p+len(v)]+=v;print(at,round(at+len(v)/SR,2),'OVERLAP' if at<last-.01 else '');last=at+len(v)/SR
act=np.abs(V)>.01
def env(w,sm): e=np.convolve(act[::480].astype(float),np.ones(w)/w,'same');e=np.convolve(np.clip(e*4,0,1),np.ones(sm)/sm,'same');return np.interp(np.arange(N),np.arange(len(e))*480,e)
E,Q=env(80,40),env(16,10);AMB*=(.6*(1-E)+.22*E)[:,None];A*=(2.0*(1-Q)+1.12*Q)[:,None]
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);sp=Q>.95;print('voice',db(V[act]),'amb',db(AMB[sp]),'fx',db(A[sp]))
A=A+AMB;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None];A=A+np.tanh(V)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=-0.4dB,alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','night20-real-v2.mp4'],input=A.astype(np.float32).tobytes(),check=True)

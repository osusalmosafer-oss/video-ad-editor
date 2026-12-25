import subprocess,numpy as np
SR=48000;D=39.4;N=int(D*SR);A=np.zeros((N,2),np.float32);R='./'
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
h1,h2=nz(rd(R+'px/20710425.mp4'),-27),nz(rd(R+'px/3309006.mp4'),-27)
def loop(x,n):
    f=SR//2;y=x.copy()
    while len(y)<n: w=np.linspace(0,1,f)[:,None];y=np.concatenate([y[:-f],y[-f:]*(1-w)+x[:f]*w,x[f:]])
    return y[:n]
AMB=loop(np.concatenate([h1,h2]),N);e=np.interp(np.arange(N)/SR,[0,3,4,D-1,D],[1,1,.45,.45,0])[:,None];AMB*=e
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(full(2.05,3,.6),.42,.22)
add(fade(im[int(1.2*SR):int(2.3*SR)],.3,.08),2.45,.5);add(wh,3.12,.6);add(full(2.02,5,1.6),3.5,.6)
TT=[6.2,11.2,14,17,24.4,27.6]
for k,t in enumerate(TT):add(wh,t-.24,.62,.35*(-1)**k);add(full(2.05,3.7,1),t+.2,.4)
for t in(7.55,9.85,12.0,17.35,19.0,22.35,25.35):add(one,t,.4);add(full(2.08,2.6,.4),t+.03,.24)
add(wh,8.65,.4,.2);add(wh,21.15,.45,-.2)
def cnt(t0,d,n):
    for q in np.linspace(0,1,n):add(one,t0+d*q**1.35,.3+.14*q,.3*(q-.5))
    add(full(2.05,3.3,.8),t0+d+.02,.42)
cnt(15.55,.85,14);cnt(19.05,.9,13);cnt(27.75,.85,12)
for q in range(8):add(one,17.7+q*.13,.34,.1*(-1)**q)
add(fade(im[int(1.0*SR):int(2.3*SR)],.4,.08),20.95,.45);add(full(2.02,5,1.6),22.3,.55)
add(one,25.6,.5)
add(wh,29.95,.55);add(full(2.02,4.4,1.3),30.25,.5);add(wh,34.75,.45);add(full(2.02,5,1.6),35.0,.45)
for t in(35.4,35.9,36.3):add(one,t,.26)
A+=AMB;A[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','h/les.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-2:LRA=11,aresample=48000','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','lessons.mp4'],input=A.astype(np.float32).tobytes(),check=True)

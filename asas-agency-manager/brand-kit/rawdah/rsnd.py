import subprocess,numpy as np
SR=48000;D=43.0;N=int(D*SR);A=np.zeros((N,2),np.float32);R='./'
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
AMB=loop(np.concatenate([h1,h2]),N);e=np.interp(np.arange(N)/SR,[0,3,4,D-1,D],[.7,.7,.4,.4,0])[:,None];AMB*=e
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(full(2.05,3,.6),.42,.2)
add(fade(im[int(1.2*SR):int(2.3*SR)],.3,.08),2.6,.5);add(wh,3.4,.6);add(full(2.02,5,1.6),3.65,.55);add(full(2.05,3.4,.9),4.5,.4)
def cnt(t0,d,n):
    for q in np.linspace(0,1,n):add(one,t0+d*q**1.35,.3+.14*q,.3*(q-.5))
    add(full(2.05,3.3,.8),t0+d+.02,.42)
add(wh,6.4,.35);add(full(2.0,6,2.4),6.7,.22) # الحديث: هدوء
for k,t in enumerate((12.5,17.5,24.5,30,35.7)):add(wh,t-.24,.62,.35*(-1)**k);add(full(2.05,3.7,1),t+.2,.4)
cnt(13.15,1.3,20)
for t in(18.15,19.65,25.05,26.25,27.45,30.55,31.75,36.1,37.45):add(one,t,.42);add(full(2.08,2.6,.4),t+.03,.26)
cnt(21.4,.8,12)
for q in range(8):add(one,22.4+q*.2,.16)
add(wh,39.25,.45);add(full(2.02,5,1.6),39.55,.45)
for t in(39.9,40.25,40.65):add(one,t,.26)
A+=AMB;A[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','h/rwd.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-2:LRA=11,aresample=48000','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','rawdah.mp4'],input=A.astype(np.float32).tobytes(),check=True)

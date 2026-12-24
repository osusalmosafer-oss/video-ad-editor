import subprocess,numpy as np
SR=48000;D=29.6;N=int(D*SR);rd=lambda f,a=0:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
o=np.zeros((N,2),np.float32)
def nz(x,db): return x*(10**(db/20)/(np.sqrt((x**2).mean())+1e-9))
def add(x,at,g=1,fi=.02,fo=.05,dur=None):
    if dur: x=x[:int(dur*SR)].copy()
    a,b=int(fi*SR),int(fo*SR);x=x.copy();x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];p=int(at*SR);x=x[:N-p];o[p:p+len(x)]+=x*g
def loop(x,d):
    f=int(.5*SR);y=x.copy()
    while len(y)<d*SR:
        z=x.copy();w=np.linspace(0,1,f)[:,None];y=np.concatenate([y[:-f],y[-f:]*(1-w)+z[:f]*w,z[f:]])
    return y[:int(d*SR)]
sky=nz(rd('px/20324052.mp4'),-27);cor=nz(rd('px/3309006.mp4'),-23);har=nz(rd('px/20710425.mp4'),-22)
add(loop(sky,9),0,1,.05,.25);add(nz(rd('sfx/1177.mp3'),-30),9,.8,.3,.4,2.3)
tick=nz(rd('sfx/1059.mp3'),-24);add(tick,3,1.1,.01,.05,3);add(nz(rd('sfx/1059.mp3'),-22),6,1.2,.01,.03,3)
imp=rd('sfx/788.mp3');imp/=np.abs(imp).max();add(imp,8.92,.42,.005,.4,2.2);add(imp,11.36,.3,.005,.4,1.6)
wh=rd('sfx/1461.mp3');wh/=np.abs(wh).max()
for t in(2.9,4.4,5.9,13.0,14.3,16.1): add(wh,t,.22)
add(loop(sky,5),11.4,.9,.1,.5);add(cor,16.0,1.0,.3,.5,2.8);add(loop(har,11.4),18.2,1.0,.4,1.2)
o/=max(1,np.abs(o).max()/.95)
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,volume=2.2dB,alimiter=limit=0.6:level=0','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','video-10.mp4'],input=o.tobytes(),check=True)

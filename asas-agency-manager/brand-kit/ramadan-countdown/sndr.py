import sys,subprocess,numpy as np
SR=48000;D=25.0;N=int(D*SR);rd=lambda f,a=0:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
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
N0=sys.argv[1]
sky=nz(rd('px/20324052.mp4'),-26);cor=nz(rd('px/3309006.mp4'),-22);har=nz(rd('px/20710425.mp4'),-21)
imp=rd('sfx/788.mp3');imp/=np.abs(imp).max();wh=rd('sfx/1461.mp3');wh/=np.abs(wh).max();tk=rd('sfx/1059.mp3');tk/=np.abs(tk).max()
add(loop(sky,6.2),0,1,.05,.4)
one=tk[int(np.argmax(np.abs(tk[:SR,0]))-.004*SR):][:int(.09*SR)]
for t in np.linspace(0,1.1,14)**1.15: add(one,float(t),.5,.001,.03)
add(imp,1.12,.42,.004,.4,1.9);add(nz(tk,-23),3.2,1.1,.01,.05,2.8)
for t in(3.1,4.5,5.9,9.1,11.7,13.1,14.2,15.3): add(wh,t,.24)
for t in(13.22,14.32,15.42): add(imp,t,.2,.004,.3,.8)
add(loop(cor,6),5.9,.95,.4,.6);add(loop(sky,5.2),11.7,.95,.2,.5);add(loop(har,8.6),16.4,1.0,.4,1.2);add(imp,16.6,.25,.004,.5,1.8)
o/=max(1,np.abs(o).max()/.95)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'rv_{N0}f.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,volume=2.2dB,alimiter=limit=0.6:level=0','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',f'ramadan-{N0}.mp4'],input=o.tobytes(),check=True)

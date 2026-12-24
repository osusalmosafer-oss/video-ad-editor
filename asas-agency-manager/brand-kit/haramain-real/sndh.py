import subprocess,numpy as np
SR=48000;D=29.6;N=int(D*SR);o=np.zeros((N,2),np.float32)
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
nz=lambda x,db:x*(10**(db/20)/(np.sqrt((x**2).mean())+1e-9))
def add(x,at,g=1,fi=.02,fo=.05,dur=None):
    if dur: x=x[:int(dur*SR)]
    x=x.copy();a,b=int(fi*SR),int(fo*SR);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];p=int(at*SR);x=x[:N-p];o[p:p+len(x)]+=x*g
def loop(x,d):
    f=int(.5*SR);y=x.copy()
    while len(y)<d*SR: w=np.linspace(0,1,f)[:,None];y=np.concatenate([y[:-f],y[-f:]*(1-w)+x[:f]*w,x[f:]])
    return y[:int(d*SR)]
sky,cor,har=[nz(rd(f'px/{i}.mp4'),-24) for i in(20324052,3309006,20710425)]
add(loop(har,7.4),0,1,.03,.5);add(loop(sky,2.6),7,1,.3,.4);add(loop(cor,4.5),9,1,.3,.5);add(loop(sky,7.8),13,1,.3,.5);add(loop(har,9.2),20.4,1,.5,1.4)
imp,wh,tk=[(lambda x:x/np.abs(x).max())(rd(f'sfx/{i}.mp3')) for i in(788,1461,1059)];one=tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.08*SR)]
add(imp,0.02,.5,.003,.5,2.2);add(wh,2.6,.35)
def tap(t,g=.5): add(one,t,g,.001,.03)
tap(4.2);tap(13.4);[tap(13.65+.2*i,.32) for i in range(6)];tap(15.2)
for t in(4.95,10.9,15.95,18.95): add(wh,t-.05,.2);add(imp,t,.14,.004,.3,.7)
for t in(7.15,9.15,13.15,17.55,20.75,25.35): add(wh,t,.28)
add(imp,21,.2,.004,.4,1.2);add(imp,27.25,.22,.004,.5,1.6)
subprocess.run(['ffmpeg','-v','error','-y','-i','h/v.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=6dB,alimiter=limit=0.75:level=0','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','haramain-real.mp4'],input=o.tobytes(),check=True)

import subprocess,numpy as np
SR=48000;N=49*SR;rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
fx=rd('../mj/har2/renders/final-nobed.mp4')[:N];fx=np.pad(fx,((0,N-len(fx)),(0,0)))
def amb(i,db): x=rd(f'px/{i}.mp4');return x*(10**(db/20)/np.sqrt((x**2).mean()))
def loop(x,n):
    f=SR//2;y=x.copy()
    while len(y)<n: w=np.linspace(0,1,f)[:,None];y=np.concatenate([y[:-f],y[-f:]*(1-w)+x[:f]*w,x[f:]])
    return y[:n]
a=loop(np.concatenate([amb('20710425',-29),amb('3309006',-29)]),N);a[:SR//10]*=np.linspace(0,1,SR//10)[:,None];a[-SR:]*=np.linspace(1,0,SR)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','h/nightp.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.75:level=0','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','haramain-night-v2.mp4'],input=(fx*.95+a).astype(np.float32).tobytes(),check=True)

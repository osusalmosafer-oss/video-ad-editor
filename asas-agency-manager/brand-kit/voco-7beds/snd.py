import subprocess,json,numpy as np
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='../../real/'
src=open('../../real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j]);t=np.arange(N)/SR
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None];RS=rise(.42)
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,[0,15.4,16.4,18,18.6,22.2,22.9,24.4,D-1,D],[.12,.12,.6,.6,.2,.2,.55,.5,.5,0])[:,None]
r=np.random.default_rng(1).normal(0,1,(N,2));k=np.fft.rfftfreq(N,1/SR);F=np.fft.rfft(r,axis=0);F*=((k>90)*(1/(1+(k/420)**2)))[:,None];W=np.fft.irfft(F,N,axis=0);W=W/np.abs(W).max()*np.interp(t,[0,4.4,5.6,6.1,6.6,D],[0,.03,.55,.5,0,0])[:,None]
def drone(d,f0,f1): # نغمة فضاء منخفضة ترتفع مع النزول
    n=int(d*SR);u=np.arange(n)/SR;f=f0*(f1/f0)**(u/d);p=2*np.pi*np.cumsum(f)/SR;x=(np.sin(p)+.5*np.sin(1.503*p+.4)+.3*np.sin(2.01*p));x*=np.minimum(1,u/.25)*np.minimum(1,(d-u)/.12);return np.stack([x,np.roll(x,260)],1).astype(np.float32)/1.8
add(full(1.93,4.8,1.3),0,.5);add(wh,0,.5);add(SB,.03,.8);add(CR,.03,.4)
add(wh,1.75,.35,.3)
for q,x in enumerate((2.35,2.85,3.35,6.3,6.85,7.75,8.35)):
    add(one,x,.75);add(full(2.02,4.4,.7),x-.01,.3+.03*q);add(SB,x-.01,.42+.05*q);add(CR,x,.16+.02*q)
add(rise(1.1),4.9,.4);add(one,4.75,.5);add(TH,4.75,.5)
add(rise(.6),8.45,.42);add(SB,9.1,.95);add(CR,9.1,.55);add(full(2.02,5,1.5),9.08,.6)
for q,x in enumerate(C['cuts'][1:-1]):add(wh,x-.2,.62,.4*(-1)**q);add(full(2.05,3.2,.8),x-.02,.36);add(RS,x-.42,.26);add(SB,x-.02,.64);add(CR,x-.02,.3)
for x in(9.95,11.4,11.75,13.1,13.75,14.7,16.0,16.5,17.05,18.45,18.95,20.65,20.95,21.35,22.75,23.35,24.65,26.4):add(one,x,.42);add(full(2.08,2.6,.4),x+.02,.24);add(TH,x,.3)
A=A*1.9+AMB*.5+W*.6;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.77:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','voco-7beds.mp4'],input=A.astype(np.float32).tobytes(),check=True)

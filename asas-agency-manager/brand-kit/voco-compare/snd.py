import subprocess,json,numpy as np
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='../../real/'
src=open('../../real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j]);t=np.arange(N)/SR
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None];RS=rise(.42)
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,[0,20.2,21,22.9,23.4,D-1,D],[.1,.1,.6,.6,.5,.5,0])[:,None]
r=np.random.default_rng(1).normal(0,1,(N,2));k=np.fft.rfftfreq(N,1/SR);F=np.fft.rfft(r,axis=0);F*=((k>90)*(1/(1+(k/420)**2)))[:,None];W=np.fft.irfft(F,N,axis=0);W=W/np.abs(W).max()*np.interp(t,[0,2.8,3.2,3.6,6.2,6.6,7,9.9,10.3,10.7,17.1,17.5,17.9,D],[0,0,.6,0,0,.6,0,0,.6,0,0,.6,0,0])[:,None]
def drone(d,f0,f1): # نغمة فضاء منخفضة ترتفع مع النزول
    n=int(d*SR);u=np.arange(n)/SR;f=f0*(f1/f0)**(u/d);p=2*np.pi*np.cumsum(f)/SR;x=(np.sin(p)+.5*np.sin(1.503*p+.4)+.3*np.sin(2.01*p));x*=np.minimum(1,u/.25)*np.minimum(1,(d-u)/.12);return np.stack([x,np.roll(x,260)],1).astype(np.float32)/1.8
add(full(1.93,4.8,1.3),0,.45);add(wh,0,.6,-.5);add(wh,.08,.6,.5);add(SB,.05,.8);add(CR,.05,.4)
for q,x in enumerate((.05,.54,1.42)):add(one,x,.85);add(SB,x,.5+.1*q);add(TH,x,.5);add(full(2.02,4.4,.7),x,.32)
add(SB,1.95,.7);add(CR,1.95,.35)
for x in(3.15,6.55,10.25,17.45):add(wh,x-.32,.8,.3);add(RS,x-.5,.4);add(SB,x+.05,.9);add(CR,x+.05,.5);add(full(2.02,5.2,1.4),x,.5)
add(rise(.7),14.6,.34);add(SB,15.45,1.0);add(CR,15.45,.6);add(full(2.02,5,1.5),15.43,.6)
for q,x in enumerate((17.38,17.75,18.42)):add(one,x,.8);add(SB,x,.45+.1*q);add(full(2.05,4,.6),x,.3)
add(SB,19.4,.6)
for q,x in enumerate(C['cuts'][1:-1]):add(wh,x-.2,.62,.4*(-1)**q);add(full(2.05,3.2,.8),x-.02,.36);add(RS,x-.42,.26);add(SB,x-.02,.64);add(CR,x-.02,.3)
for x in(3.97,5.35,7.53,8.95,11.45,12.52,13.16,15.9,20.85,21.25,21.85,23.35,25.1):add(one,x,.45);add(full(2.08,2.6,.4),x+.02,.24);add(TH,x,.32)
A=A*1.9+AMB*.5+W*.6;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.77:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','voco-compare.mp4'],input=A.astype(np.float32).tobytes(),check=True)

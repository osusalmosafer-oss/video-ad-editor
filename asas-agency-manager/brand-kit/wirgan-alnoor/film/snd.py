import subprocess,json,numpy as np
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='../../real/'
src=open('../../real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j]);t=np.arange(N)/SR
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None];RS=rise(.42)
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,[0,19,20.4,23,23.6,D-1,D],[0,0,.4,.6,.5,.5,0])[:,None]
r=np.random.default_rng(1).normal(0,1,(N,2));k=np.fft.rfftfreq(N,1/SR);F=np.fft.rfft(r,axis=0);F*=((k>90)*(1/(1+(k/420)**2)))[:,None];W=np.fft.irfft(F,N,axis=0);W=W/np.abs(W).max()*np.interp(t,[0,4.8,5.8,6.3,6.6,9.5,10.3,10.8,13.3,14.0,14.5,18,18.8,19.3,22.6,23.6,D],[0,.05,.75,.6,0,.05,.6,0,.04,.6,0,.05,.75,.45,.34,0,0])[:,None]
def drone(d,f0,f1): # نغمة فضاء منخفضة ترتفع مع النزول
    n=int(d*SR);u=np.arange(n)/SR;f=f0*(f1/f0)**(u/d);p=2*np.pi*np.cumsum(f)/SR;x=(np.sin(p)+.5*np.sin(1.503*p+.4)+.3*np.sin(2.01*p));x*=np.minimum(1,u/.25)*np.minimum(1,(d-u)/.12);return np.stack([x,np.roll(x,260)],1).astype(np.float32)/1.8
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(SB,.03,.55)
add(drone(3.4,52,104),0,.16)
rg=np.random.default_rng(9)
for q in range(70):x=.5+2.72*(1-(1-q/70)**1.0);add(one,x+.02*rg.random(),.13+.0035*q,.8*rg.random()-.4)
for x in(.6,1.0,1.7,2.2,2.6,2.9):add(TH,x,.26)
add(rise(1.5),1.8,.36);add(wh,3.1,.6);add(SB,3.27,.78);add(CR,3.27,.42);add(full(2.02,5,1.5),3.25,.55)
add(wh,4.1,.4,.3);add(one,4.5,.8);add(one,4.6,.7);add(TH,4.5,.5)
for x,y in((4.95,6.12),(9.55,10.45),(13.35,14.15),(18.05,18.95)):add(rise(y-x),x,.42);add(wh,y-.35,.75);add(SB,y,.78);add(full(2.02,5.4,1.7),y-.04,.55);add(CR,y,.4)
for x0,x1 in((7.9,9.3),(11,13),(15,17.6)):add(wh,(x0+x1)/2-.3,.16)
add(SB,12.2,.5);add(CR,12.2,.25)
for q,x in enumerate(C['cuts'][1:-1]):add(wh,x-.2,.62,.4*(-1)**q);add(full(2.05,3.2,.8),x-.02,.36);add(RS,x-.42,.26);add(SB,x-.02,.64);add(CR,x-.02,.3)
for x in(6.8,7.0,8.0,8.75,10.85,11.4,14.75,15.25,15.75,16.25,19.6,20.45,21,23.75,25.5):add(one,x,.42);add(full(2.08,2.6,.4),x+.02,.24);add(TH,x,.3)
A=A*1.9+AMB*.5+W*.6;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.77:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','wirgan-alnoor.mp4'],input=A.astype(np.float32).tobytes(),check=True)

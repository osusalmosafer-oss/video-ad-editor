import subprocess,json,numpy as np
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='../../real/'
src=open('../../real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j]);t=np.arange(N)/SR
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None];RS=rise(.42)
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,[0,25.6,26.6,28.6,29.2,D-1,D],[0,0,.4,.6,.5,.5,0])[:,None]
r=np.random.default_rng(1).normal(0,1,(N,2));k=np.fft.rfftfreq(N,1/SR);F=np.fft.rfft(r,axis=0);F*=((k>90)*(1/(1+(k/420)**2)))[:,None];W=np.fft.irfft(F,N,axis=0);W=W/np.abs(W).max()*np.interp(t,[0,.8,1.9,2.5,3.0,3.4,4.2,5.0,5.7,6.0,25.8,26.5,28.6,29.2,D],[.05,.12,.55,.75,.4,.3,.6,.6,.7,0,0,.38,.36,0,0])[:,None]
def drone(d,f0,f1): # نغمة فضاء منخفضة ترتفع مع النزول
    n=int(d*SR);u=np.arange(n)/SR;f=f0*(f1/f0)**(u/d);p=2*np.pi*np.cumsum(f)/SR;x=(np.sin(p)+.5*np.sin(1.503*p+.4)+.3*np.sin(2.01*p));x*=np.minimum(1,u/.25)*np.minimum(1,(d-u)/.12);return np.stack([x,np.roll(x,260)],1).astype(np.float32)/1.8
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(SB,.03,.55)
add(drone(5.7,46,92),0,.2)
add(rise(1.4),.5,.36);add(wh,1.8,.7);add(SB,1.95,.7);add(CR,1.95,.36);add(full(2.02,5,1.5),1.93,.45)
add(SB,2.95,.6);add(full(2.05,3.6,1),2.93,.42);add(wh,3.5,.6,.35);add(SB,3.72,.5)
for q in range(34):add(one,.4+4.65*(q/33)**.72,.13+.004*q,.5*np.sin(q))
for x in(5.1,5.2):add(one,x,.75);add(TH,5.1,.5)
add(rise(1.0),4.72,.4);add(wh,5.6,.75);add(SB,5.86,.8);add(full(2.02,5.6,1.8),5.82,.62);add(CR,5.86,.42)
for q,x in enumerate(C['cuts'][1:-1]):add(wh,x-.2,.62,.4*(-1)**q);add(full(2.05,3.2,.8),x-.02,.36);add(RS,x-.42,.26);add(SB,x-.02,.64);add(CR,x-.02,.3)
for x in(8.25,8.6,10.22,11.82,13.42,15.65,16.05,16.8,18.2,18.5,20.2,20.58,20.96,21.34,24.75,26.4,26.65,27.6,29.35,31.1):add(one,x,.42);add(full(2.08,2.6,.4),x+.02,.24);add(TH,x,.3)
for q in range(34):
    u=1-(1-q/34)**(1/1.6);add(one,23.25+1.15*u,.2+.008*q,.3*(-1)**q)
add(rise(1.0),23.4,.34);add(SB,24.4,.85);add(CR,24.4,.45);add(full(2.02,5,1.5),24.38,.5)
A=A*1.9+AMB*.5+W*.6;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.77:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','doubletree-live.mp4'],input=A.astype(np.float32).tobytes(),check=True)

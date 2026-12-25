import subprocess,json,numpy as np
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='../real/'
src=open('../real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j]);t=np.arange(N)/SR
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None];RS=rise(.42)
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,[0,3,3.6,6,6.6,D-1,D],[.4,.4,.45,.4,.12,.4,0])[:,None]
r=np.random.default_rng(1).normal(0,1,(N,2));k=np.fft.rfftfreq(N,1/SR);F=np.fft.rfft(r,axis=0);F*=((k>90)*(1/(1+(k/420)**2)))[:,None];W=np.fft.irfft(F,N,axis=0);W=W/np.abs(W).max()*np.interp(t,[0,2.8,3.1,3.4,5.8,6.1,6.4,8.8,9.1,9.4,11.8,12.1,12.4,D],[0,0,.6,0,0,.6,0,0,.6,0,0,.6,0,0])[:,None]
def drone(d,f0,f1): # نغمة فضاء منخفضة ترتفع مع النزول
    n=int(d*SR);u=np.arange(n)/SR;f=f0*(f1/f0)**(u/d);p=2*np.pi*np.cumsum(f)/SR;x=(np.sin(p)+.5*np.sin(1.503*p+.4)+.3*np.sin(2.01*p));x*=np.minimum(1,u/.25)*np.minimum(1,(d-u)/.12);return np.stack([x,np.roll(x,260)],1).astype(np.float32)/1.8
add(full(1.93,4.8,1.3),0,.45);add(wh,0,.7,.6);add(wh,.1,.7,-.6);add(SB,.12,.9);add(CR,.12,.5)
add(SB,.72,.95);add(CR,.72,.5);add(full(2.02,5,1.4),.7,.5);add(SB,1.3,.55)
for x in(3.1,6.1,9.1,12.1):add(wh,x-.28,.75,.5);add(wh,x-.22,.6,-.5);add(RS,x-.46,.34);add(SB,x+.02,.85);add(CR,x+.02,.45);add(full(2.02,5.2,1.2),x-.02,.45)
for x in(3.65,7.05,9.65):add(one,x,.8,.4);add(SB,x,.55);add(full(2.05,4,.6),x,.28)
for x in(4.98,8.32,10.35):add(one,x,.8,-.4);add(SB,x,.7);add(CR,x,.25);add(full(2.05,4,.6),x,.32)
for x in(15.93,18.36):add(SB,x,.95);add(CR,x,.5);add(full(2.02,5,1.4),x-.02,.5)
for q,x in enumerate(C['cuts'][1:-1]):add(wh,x-.2,.62,.4*(-1)**q);add(full(2.05,3.2,.8),x-.02,.36);add(RS,x-.42,.26);add(SB,x-.02,.64);add(CR,x-.02,.3)
for x in(3.3,6.3,9.3,12.3,13.0,14.85,16.35,17.45,18.95,19.95,21.7):add(one,x,.45);add(full(2.08,2.6,.4),x+.02,.24);add(TH,x,.32)
A=A*1.9+AMB*.5+W*.6;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.77:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','voco-vs-doubletree.mp4'],input=A.astype(np.float32).tobytes(),check=True)

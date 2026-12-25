import subprocess,json,numpy as np
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='../real/'
src=open('../real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j]);t=np.arange(N)/SR
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None];RS=rise(.42)
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,[0,2.9,3.6,23.6,26,27.6,D-1,D],[1,.95,0,0,.6,.5,.5,0])[:,None]
r=np.random.default_rng(1).normal(0,1,(N,2));k=np.fft.rfftfreq(N,1/SR);F=np.fft.rfft(r,axis=0);F*=((k>90)*(1/(1+(k/420)**2)))[:,None];W=np.fft.irfft(F,N,axis=0);W=W/np.abs(W).max()*np.interp(t,[0,2.8,3.4,5.5,7.8,8.4,23.6,24.3,26.8,27.6,D],[0,.02,.4,.44,.4,0,0,.38,.36,0,0])[:,None]
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(SB,.03,.55)
for x in(3.0,8.0):add(rise(.8),x-.75,.34);add(wh,x-.05,.66);add(SB,x+.2,.7);add(full(2.02,5,1.5),x+.18,.5);add(CR,x+.2,.36)
for q,x in enumerate(C['cuts'][1:-1]):add(wh,x-.2,.62,.4*(-1)**q);add(full(2.05,3.2,.8),x-.02,.36);add(RS,x-.42,.26);add(SB,x-.02,.64);add(CR,x-.02,.3)
for x in(.3,3.55,6.4,8.65,9.1,11.75,14.4,14.9,15.4,17.45,18.65,20.05,20.5,20.95,21.4,23.95,24.8,25.3,27.75,29.5):add(one,x,.42);add(full(2.08,2.6,.4),x+.02,.24);add(TH,x,.3)
A=A*1.9+AMB*.5+W*.6;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.77:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','doubletree-aziziyah.mp4'],input=A.astype(np.float32).tobytes(),check=True)

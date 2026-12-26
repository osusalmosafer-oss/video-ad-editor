import subprocess,json,numpy as np
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='../real/'
src=open('../real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j]);t=np.arange(N)/SR
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None];RS=rise(.42)
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,[0,3.5,3.9,6.3,6.7,8.8,9.2,11.9,12.3,D],[.05,.05,.4,.4,.7,.7,.7,.7,.05,.05])[:,None]

for q,x in enumerate(np.linspace(.05,1.0,12)):add(one,x,.07)
add(SB,.02,.8);add(CR,.02,.4);add(SB,1.16,.8);add(TH,1.16,.5)
for q,x in enumerate(C['cuts'][1:-1]):add(wh,x-.2,.55,.4*(-1)**q);add(RS,x-.42,.2);add(SB,x-.02,.6);add(CR,x-.02,.25)
for x in(2.22,3.2,4.52,5.0,5.24,5.48,5.72,8.25,10.82,11.3,14.42,14.95,16.0,16.85,17.4):add(one,x,.4);add(TH,x,.32)
raw=np.frombuffer(subprocess.run('ffmpeg -v error -i ../up/v.wav -af highpass=f=75,afftdn=nr=5:nf=-40,acompressor=threshold=-20dB:ratio=2.2:attack=6:release=120:makeup=1 -f f32le -ar 48000 -ac 1 -'.split(),capture_output=True).stdout,np.float32)
VO=np.zeros(N,np.float32)
for a,b,at in((0,12.06,0),(16.64,21.66,12.2),(28.66,30.58,17.42)):
    c=raw[int(a*SR):int(b*SR)].copy();k=int(.018*SR);c[:k]*=np.linspace(0,1,k) if a else 1;c[-k*2:]*=np.linspace(1,0,k*2);p=int(at*SR);n=min(len(c),N-p);VO[p:p+n]+=c[:n]
e=np.sqrt(np.convolve(VO**2,np.ones(2400)/2400,'same'));dk=np.clip(e/.05,0,1);dk=np.convolve(dk,np.ones(4800)/4800,'same')
fx=(A*1.5+AMB*.4)*(1-.74*dk)[:,None];OUT=fx*.8+VO[:,None]*2.6
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','22.mp4'],input=OUT.astype(np.float32).tobytes(),check=True)

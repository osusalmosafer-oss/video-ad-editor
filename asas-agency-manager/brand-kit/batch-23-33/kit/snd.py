import subprocess,json,numpy as np
SR=48000;C=json.load(open('conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='../real/'
src=open(R+'rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j]);t=np.arange(N)/SR
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None];RS=rise(.42)
av=C['amb'];X=[];Y=[]
for q,v in enumerate(av):X+=[C['cuts'][q]+.2,C['cuts'][q+1]-.2];Y+=[v,v]
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,X,Y)[:,None]
add(wh,0,.6,-.5);add(SB,.05,.85);add(CR,.05,.45);add(full(1.93,4.8,1.3),0,.4)
for q,x in enumerate(C['cuts'][1:-1]):add(wh,x-.2,.62,.4*(-1)**q);add(full(2.05,3.2,.8),x-.02,.36);add(RS,x-.42,.26);add(SB,x-.02,.64);add(CR,x-.02,.3)
for x in C['hits']:add(one,x,.5);add(full(2.08,2.6,.4),x+.02,.24);add(TH,x,.36)
for x in C.get('big',[]):add(wh,x-.3,.7,.3);add(RS,x-.5,.4);add(SB,x,1.0);add(CR,x,.55);add(full(2.02,5,1.3),x,.5)
A=A*1.9+AMB*.5;A[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.77:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','raw.mp4'],input=A.astype(np.float32).tobytes(),check=True)

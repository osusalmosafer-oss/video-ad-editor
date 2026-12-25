# مؤثرات فقط، بلا صوت: python3 snd3.py <film>
import subprocess,json,sys,re,numpy as np
F=sys.argv[1];SR=48000;C=json.load(open(F+'/conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='real/'
src=open('real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j])
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(np.arange(N)/SR,[0,D-1,D],[.75,.6,0])[:,None]
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();RS=rise(.42);TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.6*SR)]*np.linspace(1,0,int(2.6*SR)-int(2.08*SR))[:,None]
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(SB,.03,.55)
for k,t in enumerate(C['cuts'][1:-1]):add(wh,t-.2,.62,.4*(-1)**k);add(full(2.05,3.2,.8),t-.02,.36);add(RS,t-.42,.26,.25*(-1)**k);add(SB,t-.02,.64);add(CR,t-.02,.3)
E={'gate':dict(big=[1.35],small=[3.8,5.3,6.15,7.15,7.27,8.95,10.75,12.2,14.45,15.1,16.35,16.75,17.35,19.15,21.7],ph=[],tick=(.2,1.35,26),shut=[12.62]),
 'ga':dict(big=[3.25],small=[.2,1.95,5.5,6.95,8.45,9.95,10.7,11.45,12.95,13.95,15.25,16.15,18.35,21.85,23.8],ph=[6.5,8.0,9.72,12.7,14.8,15.95],tick=None,shut=[4.02]),
 'mp':dict(big=[1.55],small=[.12,2.2,4.05,6.1,7.6,8.75,9.7,10.95,12.1,13.75,15.35,17.15,18.7,19.3,22.45,24.4],ph=[7.2,8.5,9.42,11.6,14.85,16.8],tick=None,shut=[5.05])}[F]
for t in E['big']:add(full(2.02,3.8,1.2),t,.52);add(SB,t,.66)
for t in E['small']:add(one,t,.42);add(full(2.08,2.6,.4),t+.02,.24);add(TH,t,.3)
for k,t in enumerate(E['ph']):add(wh,t-.14,.42,.3*(-1)**k);add(TH,t+.05,.36)
for t in E['shut']:add(one,t,.8);add(one,t+.07,.6,.2);add(CR,t,.34)
if E['tick']:
    a,b,n=E['tick']
    for q in range(n):add(one,a+(b-a)*(1-(1-q/n)**.6),.18+.01*q,.5-q/n)
A=A*1.9+AMB*.5;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
out={'gate':'gates-draft.mp4','ga':'guide-draft.mp4','mp':'map-draft.mp4'}[F]
subprocess.run(['ffmpeg','-v','error','-y','-i',F+'/v.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.78:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out],input=A.astype(np.float32).tobytes(),check=True)

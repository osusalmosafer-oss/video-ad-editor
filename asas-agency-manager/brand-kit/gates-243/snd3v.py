# مؤثرات مع صوت مازن: python3 snd3.py <film>
import subprocess,json,sys,re,numpy as np
F=sys.argv[1];SR=48000;C=json.load(open(F+'/conf.json'));D=C['D'];N=int(D*SR);A=np.zeros((N,2),np.float32);R='real/'
src=open('real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j])
AMB=loop(np.concatenate([h1,h2]),N)*np.interp(np.arange(N)/SR,[0,D-1,D],[.75,.6,0])[:,None]
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();RS=rise(.42);TH=SB[:int(.28*SR)]*np.linspace(1,0,int(.28*SR))[:,None];CR=im[int(2.08*SR):int(2.6*SR)]*np.linspace(1,0,int(2.6*SR)-int(2.08*SR))[:,None]
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(SB,.03,.55)
for k,t in enumerate(C['cuts'][1:-1]):add(wh,t-.2,.62,.4*(-1)**k);add(full(2.05,3.2,.8),t-.02,.36);add(RS,t-.42,.26,.25*(-1)**k);add(SB,t-.02,.64);add(CR,t-.02,.3)
E={'gate':dict(big=[2.6],small=[3.9,5.1,6.22,7.45,7.57,8.85,10.3,11.2,13.25,13.95,15.3,15.5,16.3,18.43,20.3],ph=[],tick=(1.05,2.55,26),shut=[11.72]),
 'ga':dict(big=[2.95],small=[.6,1.71,5.62,6.9,8.14,9.5,10.12,10.9,12.8,13.8,15.2,16.05,18.15,22.38,24.4],ph=[6.5,7.72,12.42,14.65,15.82],tick=None,shut=[4.02]),
 'mp':dict(big=[1.5],small=[2.22,3.75,6.3,7.3,8.45,9.75,11.16,12.65,14.5,16.05,17.45,19.7,22.48,24.5],ph=[7.05,8.1,10.58,13.97,15.72],tick=None,shut=[5.25])}[F]
VS={'gate':[(0,.03,2.72,.35),(0,3.05,4.32,3.35),(0,4.48,6.55,4.85),(0,6.89,8.2,7.12),(0,8.33,9.57,8.67),(0,9.6,10.46,10.12),(0,10.58,12.24,11.22),(0,12.47,14.66,13.17),(0,14.77,16.66,15.6),(0,16.94,18.4,17.77),('book',2.13,4.76,19.35)],
 'ga':[(1,.02,2.48,.35),(1,2.65,3.72,2.95),(1,3.94,6.14,4.3),(1,6.42,7.5,6.65),(1,7.63,8.98,7.85),(1,9.2,12.12,9.4),(1,12.27,14.3,12.55),(1,14.43,15.42,14.75),(1,15.54,16.68,15.95),(1,16.98,17.78,17.32),(1,17.94,19.3,18.3),('book',0,1.76,21.35),('book',2.13,4.76,23.25)],
 'mp':[(2,.02,1.02,.35),(2,1.28,2.76,1.5),(2,2.9,5.08,3.22),(2,5.46,6.67,5.75),(2,6.86,7.74,7.15),(2,7.84,8.8,8.2),(2,8.89,10.04,9.37),(2,10.14,11.8,10.7),(2,11.98,13.35,12.55),(2,13.44,14.99,14.1),(2,15.11,16.12,15.85),(2,16.41,18.94,17.15),('book',0,1.76,21.45),('book',2.13,4.76,23.35)]}[F]
for t in E['big']:add(full(2.02,3.8,1.2),t,.52);add(SB,t,.66)
for t in E['small']:add(one,t,.42);add(full(2.08,2.6,.4),t+.02,.24);add(TH,t,.3)
for k,t in enumerate(E['ph']):add(wh,t-.14,.42,.3*(-1)**k);add(TH,t+.05,.36)
for t in E['shut']:add(one,t,.8);add(one,t+.07,.6,.2);add(CR,t,.34)
if E['tick']:
    a,b,n=E['tick']
    for q in range(n):add(one,a+(b-a)*(1-(1-q/n)**.6),.18+.01*q,.5-q/n)
V=np.zeros(N,np.float32);last=0
for i,a,b,at in VS:
    v=rd('real/vr2/book.mp3' if i=='book' else f'vb/{i}.mp3').mean(1)[int(a*SR):int(b*SR)].copy();f=int(.012*SR);v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f);q=np.abs(v)>.01;v*=10**(-16/20)/np.sqrt((v[q]**2).mean());p=int(at*SR);v=v[:N-p];V[p:p+len(v)]+=v
    if at<last:print('OVERLAP',at)
    last=at+len(v)/SR
act=np.abs(V)>.01
def env(w,sm): e=np.convolve(act[::480].astype(float),np.ones(w)/w,'same');e=np.convolve(np.clip(e*4,0,1),np.ones(sm)/sm,'same');return np.interp(np.arange(N),np.arange(len(e))*480,e)
EE,Q=env(80,40),env(16,10);AMB*=(.55*(1-EE)+.2*EE)[:,None];A*=(1.75*(1-Q)+.95*Q)[:,None]
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);sp=Q>.95;print(F,'voice',db(V[act]),'amb',db(AMB[sp]),'fx',db(A[sp]))
A=A+AMB;A[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None];A=A+np.tanh(V)[:,None]
out={'gate':'gates-mazen.mp4','ga':'guide-mazen.mp4','mp':'map-mazen.mp4'}[F]
subprocess.run(['ffmpeg','-v','error','-y','-i',F+'/v.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.77:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out],input=A.astype(np.float32).tobytes(),check=True)

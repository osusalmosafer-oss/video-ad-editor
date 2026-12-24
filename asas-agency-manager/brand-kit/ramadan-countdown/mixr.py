# usage: mixr.py N  — صوت مازن واضح فوق الخلفية: الأجواء أخفض من الكلام بنحو 22 ديسيبل
import sys,subprocess,numpy as np
SR=48000;D=26.2;N=int(D*SR);NUM=sys.argv[1]
rd=lambda f,ch=2:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
A=np.zeros((N,2),np.float32);B=np.zeros((N,2),np.float32);V=np.zeros(N,np.float32)
def nz(x,db): return x*(10**(db/20)/(np.sqrt((x**2).mean())+1e-9))
def add(o,x,at,g=1,fi=.02,fo=.05,dur=None):
    if dur: x=x[:int(dur*SR)]
    x=x.copy();a,b=int(fi*SR),int(fo*SR);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];p=int(at*SR);x=x[:N-p];o[p:p+len(x)]+=x*g
def loop(x,d):
    f=int(.5*SR);y=x.copy()
    while len(y)<d*SR: w=np.linspace(0,1,f)[:,None];y=np.concatenate([y[:-f],y[-f:]*(1-w)+x[:f]*w,x[f:]])
    return y[:int(d*SR)]
sky,cor,har=[nz(rd(f'px/{i}.mp4'),-27) for i in(20324052,3309006,20710425)]
add(A,loop(sky,6.2),0,1,.05,.4);add(A,loop(cor,6),5.9,1,.4,.6);add(A,loop(sky,6.4),11.7,1,.2,.5);add(A,loop(har,8.7),17.5,1,.4,1.2)
imp,wh,tk=[(lambda x:x/np.abs(x).max())(rd(f'sfx/{i}.mp3')) for i in(788,1461,1059)]
one=tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.09*SR)]
for t in np.linspace(0,1.1,14)**1.15: add(B,one,float(t),.2,.001,.03)
add(B,imp,1.12,.2,.004,.4,1.6);add(B,nz(tk,-33),3.2,1,.01,.05,2.8)
for t in(3.1,4.5,5.9,9.1,11.7,13.1,14.4,16.0): add(B,wh,t,.11)
add(B,imp,17.8,.14,.004,.5,1.6)
v=rd('vr/v.mp3',1)[:,0];w=rd('vr/w.mp3',1)[:,0]
def mn(x,a,b): # أهدأ نقطة (إغلاق الكاف)
    h=int(.006*SR);r=[np.sqrt((x[i:i+h]**2).mean()) for i in range(int(a*SR),int(b*SR),h//2)];i=int(np.argmin(r));print('cut',round(a+i*h/2/SR,3),round(20*np.log10(r[i]+1e-9)));return int(a*SR)+i*h//2
c1,c2=mn(v,7.74,7.95),mn(v,9.40,9.54);x=int(.006*SR);r=np.linspace(0,1,x)
fat=np.concatenate([v[int(6.5*SR):c1-x],v[c1-x:c1]*(1-r)+v[c2-x:c2]*r,v[c2:int(10.06*SR)]])
S=[(v[0:int(3.12*SR)],.1,1.06),(v[int(3.18*SR):int(6.25*SR)],3.12,1.05),(fat,6.45,1),(v[int(8.73*SR):int(10.06*SR)],9.4,1),(v[int(31.72*SR):int(33.0*SR)],11.76,1),(v[int(14.18*SR):int(15.35*SR)],13.2,1),(w[int(1.36*SR):int(2.66*SR)],14.56,1),(w[int(2.98*SR):int(4.2*SR)],16.18,1),(v[int(19.88*SR):int(22.68*SR)],17.98,1)]
last=0
for s,at,tp in S:
    if tp!=1: s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=s.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32)
    s=s.copy();f=int(.015*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
    ac=np.abs(s)>.01;s*=10**(-17/20)/np.sqrt((s[ac]**2).mean());p=int(at*SR);V[p:p+len(s)]+=s;print(round(at,2),round(at+len(s)/SR,2),'OVERLAP' if at<last else '');last=at+len(s)/SR
act=(np.abs(V)>.01).astype(np.float32);e=np.convolve(act[::480],np.ones(80)/80,'same');e=np.clip(e*4,0,1);e=np.convolve(e,np.ones(40)/40,'same');E=np.interp(np.arange(N),np.arange(len(e))*480,e)
bg=A*(1-.72*E)[:,None]+B*(1-.35*E)[:,None]
sp=E>.95;print('voice-bg dB',round(20*np.log10(np.sqrt((V[act>0]**2).mean())/np.sqrt((bg[sp]**2).mean())),1))
y=bg+np.tanh(V)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i',f'rv_{NUM}f.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=2dB,alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',f'ramadan-{NUM}-mazen-v2.mp4'],input=y.astype(np.float32).tobytes(),check=True)

# صوت مازن فوق haramain-night: ملفات الأسطر vh/0..12.mp3
import subprocess,numpy as np
SR=48000;N=49*SR;V=np.zeros(N,np.float32)
rd=lambda f,ch:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
# سطر، بداية القص، نهايته، مكانه، سرعة
S=[(0,0,2.62,.3,1),(1,0,2.48,3.62,1.06),(1,2.74,3.6,6.0,1.06),(2,0,2.72,6.95,1.05),(3,0,1.32,9.65,1),(3,1.48,4.48,11.5,1.02),(4,0,1.7,14.65,1),(4,1.84,3.7,16.5,1),(5,0,2.2,18.7,1),(6,0,3.84,21.6,1),(7,0,2.64,26.0,1),(8,0,3.86,28.9,1.09),(9,0,1.94,32.75,1),(10,0,3.45,36.0,1),(11,0,3.55,39.95,1),(12,0,2.0,44.5,1.08),(12,2.13,4.76,46.42,1.08)]
last=0
for i,a,b,at,tp in S:
    s=rd(f'vh/{i}.mp3',1)[int(a*SR):int(b*SR),0]
    if tp!=1: s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=s.tobytes(),capture_output=True).stdout,np.float32)
    s=s.copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);ac=np.abs(s)>.01;s*=10**(-17/20)/np.sqrt((s[ac]**2).mean())
    p=int(at*SR);s=s[:N-p];V[p:p+len(s)]+=s;print(i,at,round(at+len(s)/SR,2),'OVERLAP' if at<last-.02 else '');last=at+len(s)/SR
def env(w,sm): # غلاف الكلام
    act=(np.abs(V)>.01).astype(np.float32);e=np.convolve(act[::480],np.ones(w)/w,'same');e=np.convolve(np.clip(e*4,0,1),np.ones(sm)/sm,'same');return np.interp(np.arange(N),np.arange(len(e))*480,e)
E,Q=env(80,40),env(16,10)
# 1) أجواء الحرم هادية دايماً تحت الصوت
def amb(i): x=rd(f'px/{i}.mp4',2);return x/np.sqrt((x**2).mean())
def loop(x,n):
    f=SR//2;y=x.copy()
    while len(y)<n: w=np.linspace(0,1,f)[:,None];y=np.concatenate([y[:-f],y[-f:]*(1-w)+x[:f]*w,x[f:]])
    return y[:n]
A=loop(np.concatenate([amb('20710425'),amb('3309006')]),N)*(10**(-31/20)*(1-E)+10**(-39/20)*E)[:,None];A[-SR:]*=np.linspace(1,0,SR)[:,None]
# 2) ضربات الموشن الأصلية، تنخفض قليلاً فقط وقت الكلام
fx=rd('../mj/har2/renders/final-nobed.mp4',2)[:N];fx=np.pad(fx,((0,N-len(fx)),(0,0)));z=int(.15*SR);fx[:z]=0;fx[z:z+1440]*=np.linspace(0,1,1440)[:,None] # ذيل مقطوع في أول الملف؛ السحبات الأصلية بعده تبقى
fx=fx*(.78*(1-Q)+.36*Q)[:,None]
# 3) طبقة حماس: لفة، عدّاد، ضربة وصول
L=np.zeros((N,2),np.float32);pk=lambda x:x/np.abs(x).max();wh,tk,im=[pk(rd(f'sfx/{i}.mp3',2)) for i in(1461,1059,788)]
one=tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)].copy();one*=np.linspace(1,0,len(one))[:,None];one=pk(one)
k=int(np.argmax(np.abs(im[:,0]))-.01*SR);hit=im[k:k+int(1.1*SR)].copy();hit*=(np.linspace(1,0,len(hit))**1.5)[:,None];hit=pk(hit)
def add(x,t,g,pan=0): p=max(0,int(t*SR));x=x[:N-p]*np.float32([1-max(0,pan),1+min(0,pan)]);L[p:p+len(x)]+=x*g
TT=[3.6,6.8,9.4,14.4,18.4,21.4,25.8,28.8,32.4,35.8]
for i,t in enumerate(TT): add(wh,t-.26,.42,.35*(-1)**i);add(hit,t+.2,.26)
k0=int(1.93*SR);op=im[k0:k0+int(3.2*SR)].copy();r=int(.05*SR);op[:r]*=(np.linspace(0,1,r)**2)[:,None];r=int(1.2*SR);op[-r:]*=(np.linspace(1,0,r)**2)[:,None];add(op,0,.42);add(wh,0,.5);add(wh,39.4,.4);add(hit,39.65,.34);add(hit,44.65,.26)
for t0,d,n in[(6.95,.9,15),(14.55,.9,13),(16.45,.9,13),(22.8,.9,12),(29.4,1.4,20),(32.55,.9,13),(34.25,.3,4),(36.5,.75,6),(37.6,.9,15)]: # عدّاد يبطئ ثم يضرب
    for q in np.linspace(0,1,n): add(one,t0+d*q**1.35,.21+.09*q,.3*(q-.5))
    if n>6: add(hit,t0+d+.02,.3)
L*=1.75*(1-.2*Q)[:,None]
bg=A+fx+L;sp=Q>.95;db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);act=np.abs(V)>.01
print('voice',round(db(V[act]),1),'amb',round(db(A[sp]),1),'fx',round(db(fx[sp]),1),'layer',round(db(L[sp]),1),'all',round(db(bg[sp]),1))
y=bg+np.tanh(V*1.12)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','haramain-night-v2.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=0.5dB,alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','haramain-night-mazen-v6.mp4'],input=y.astype(np.float32).tobytes(),check=True)

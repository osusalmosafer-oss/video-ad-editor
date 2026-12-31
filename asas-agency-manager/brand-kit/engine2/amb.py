# أجواء حقيقية من مقاطع المالك (أجزاء بلا كلام). room(key,n) يرجع ستيريو بطول n ومستوى ثابت
import json,subprocess,numpy as np,os
_S='/tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad/';_B=json.load(open(_S+'kit/bank.json'));SR=48000
def wind(n,db=-35):
    r=np.random.default_rng(3).normal(0,1,(n,2));k=np.fft.rfftfreq(n,1/SR);F=np.fft.rfft(r,axis=0)*((k>70)/(1+(k/330)**2))[:,None];w=np.fft.irfft(F,n,axis=0);t=np.arange(n)/SR;w*=(1+.35*np.sin(t*1.3)+.2*np.sin(t*2.9+1))[:,None];return (w/np.sqrt(np.mean(w**2))*10**(db/20)).astype(np.float32)
OUT={'dl_room','dj_corr','dj_room','cn_lobby','wind','haram','sq2','crowd','vo_street','vo_sign','vo_sign2','vo_bus','cn_street','cn_yard'} # هواء وشارع: إزعاج بأمر المالك، يُشال
def room(key,n):
    if key in OUT:return np.zeros((n,2),np.float32)
    if key=='wind':return wind(n)
    if key=='haram':return room('sq2',n)*.75+room('crowd',n)*.6
    if key=='-':return np.zeros((n,2),np.float32)
    f,a,b,db=_B[key];p=f'{_S}amb/w/{key}.f32'
    if not os.path.exists(p):subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',_S+f,'-vn','-ac','2','-ar','48000','-af','highpass=f=70,afftdn=nr=6:nf=-45,treble=g=-4:f=7000,acompressor=threshold=-24dB:ratio=3:attack=5:release=150,alimiter=limit=0.5','-f','f32le',p],check=True)
    x=np.fromfile(p,np.float32).reshape(-1,2);L=len(x);X=min(int(.5*SR),L//4);o=np.zeros((n+L,2),np.float32);pos=0;u=np.sin(np.linspace(0,np.pi/2,X))[:,None];first=1
    while pos<n:
        y=x.copy()
        if not first:y[:X]*=u
        y[-X:]*=u[::-1];o[pos:pos+L]+=y;pos+=L-X;first=0
    o=o[:n];return o/np.sqrt(np.mean(o**2)+1e-12)*10**(db/20)
def track(cuts,keys,N,x=.24):
    A=np.zeros((N,2),np.float32)
    for i,k in enumerate(keys):
        a=max(0,int((cuts[i]-x)*SR));b=min(N,int((cuts[i+1]+x)*SR));y=room(k,b-a);f=int(2*x*SR);w=np.sin(np.linspace(0,np.pi/2,f))[:,None]
        if i:y[:f]*=w
        if i<len(keys)-1:y[-f:]*=w[::-1]
        A[a:b]+=y
    return A

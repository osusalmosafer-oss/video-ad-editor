# vmix.py مجلد مخرج : يركّب صوت مازن (الدفعة 2) فوق snd.py الفيلم ويهدّي المؤثرات تحته
import sys,os,re,subprocess,numpy as np
S='/tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad/'
F,OUT=sys.argv[1],sys.argv[2]
END=lambda t:[(0,15.96,17.62,t,1),('book',2.13,4.78,t+1.75,1)]
P={'17':[(0,.03,.98,.08,1),(0,1.14,1.99,1.96,1),(0,2.16,3.27,3.66,1),(0,3.54,4.94,6.0,1),(0,5.08,7.26,8.08,1),(0,7.38,8.13,10.3,1),(0,8.13,8.9,11.9,1),(0,8.9,9.83,13.42,1),(0,9.92,11.67,15.58,1),(0,11.67,12.93,18.12,1),(0,12.93,14.86,23.55,1),(0,14.86,15.83,25.58,1)]+END(26.62),
'18':[(1,.06,1.3,.05,1),(1,1.55,3.36,1.55,1),(1,3.58,4.32,4.15,1),(1,4.48,5.66,6.45,1),(1,5.75,7.34,7.88,1),(1,7.59,10.19,10.7,1),(1,10.4,11.9,15.1,1)]+END(16.82),
'19':[(2,.05,1.41,.03,1),(2,1.66,2.2,1.82,1),(2,2.5,3.15,2.3,1),(2,3.23,3.83,2.93,1),(2,3.83,4.56,3.48,1),(2,4.73,5.37,4.68,1),(2,5.61,6.14,6.24,1),(2,6.14,6.83,6.82,1),(2,6.83,7.43,7.68,1),(2,7.43,8.05,8.27,1),(2,8.31,10.51,9.12,1),(2,10.73,11.52,13.02,1),(2,11.76,13.14,13.78,1),(1,10.4,11.9,15.95,1),(2,13.29,16.37,19.92,1.1),(2,16.56,17.54,22.8,1)]+END(24.55),
'20':[(3,1.62,2.16,.03,1.1),(3,2.36,3.16,.52,1.1),(3,3.25,4.03,1.24,1.1),(3,4.23,5.56,1.93,1.12),(3,5.93,6.42,3.38,1),(3,6.62,8.27,3.92,1),(3,8.51,9.32,6.72,1),(3,9.52,11.22,7.5,1),(3,11.43,12.76,10.12,1),(3,12.86,14.0,11.42,1.06),(3,14.0,15.33,12.5,1),(2,7.43,8.05,15.42,1),(3,15.53,16.75,18.75,1),(1,10.4,11.9,20.85,1)]+END(23.35),
'21':[(4,.05,.67,.1,1),(4,.86,1.71,.7,1),(4,2.05,2.73,2.98,1.12),(4,3.02,4.42,3.6,1.15),(4,4.42,6.21,4.82,1.17),(0,14.86,15.83,10.3,1),(4,6.54,7.67,14.78,1),(4,8.03,8.6,15.92,1),(4,8.89,9.83,17.35,1),(4,10.17,10.78,18.35,1)]+END(19.95)}[F]
SR=48000;_c={}
def src(i):
    if i not in _c:_c[i]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',S+('real/vr2/book.mp3' if i=='book' else f'vb2/{i}.mp3'),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    return _c[i]
def snap(x,t): # أهدى نقطة قريبة
    k=np.arange(int((t-.05)*SR),int((t+.05)*SR),96);k=k[(k>480)&(k<len(x)-480)]
    return t if len(k)==0 else k[int(np.argmin([np.square(x[q-240:q+240]).mean()*(1+abs(q/SR-t)*4) for q in k]))]/SR
def voice(N):
    V=np.zeros(N,np.float32);last=0
    for i,a,b,at,tp in P:
        x=src(i);a,b=snap(x,a) if a>.1 else a,snap(x,min(b,len(x)/SR));v=x[int(a*SR):int(b*SR)].copy()
        if tp!=1:v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={tp}:formant=preserved','-f','f32le','-'],input=v.tobytes(),capture_output=True).stdout,np.float32).copy()
        f=int(.012*SR);v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f);q=np.abs(v)>.01;v*=10**(-16/20)/np.sqrt((v[q]**2).mean());p=int(at*SR);v=v[:N-p];V[p:p+len(v)]+=v
        print(i,round(at,2),round(at+len(v)/SR,2),'OVERLAP' if at<last-.03 else '');last=at+len(v)/SR
    return V
def env(V,w,sm):
    e=np.convolve((np.abs(V)>.01)[::480].astype(float),np.ones(w)/w,'same');e=np.convolve(np.clip(e*4,0,1),np.ones(sm)/sm,'same');return np.interp(np.arange(len(V)),np.arange(len(e))*480,e)
if __name__=='__main__':
    s=open('snd.py').read();m='A=A*1.9+AMB*.5+W*.6;';assert m in s
    i=s.index(m);j=s.index('\n',i);line=s[i:j]
    new="import sys;sys.argv=['vmix.py',%r,'x'];sys.path.insert(0,%r);import vmix;V=vmix.voice(N);E,Q=vmix.env(V,80,40)[:,None],vmix.env(V,16,10)[:,None]\n"%(F,S[:-1])+line.replace(m,'A=A*1.9*(1-.45*Q)+(AMB*.5+W*.6)*(1-.55*E);')+';A=A+np.tanh(V)[:,None]*1.0'
    s=s[:i]+new+s[j:];s=re.sub(r"'[a-z0-9-]+\.mp4'\],input","'"+OUT+"'],input",s);exec(compile(s,'snd','exec'),{'__name__':'snd'})

import subprocess,numpy as np
SR=48000
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
x=rd('vb/3.mp3');S=lambda a,b:x[int(a*SR):int(b*SR)].copy()
def cutS(y,at,ms): # يقصر الصاد من وسطها بدمج ناعم
    c=int(at*SR);k=int(ms/1000*SR);f=int(.008*SR);w=np.linspace(0,1,f);a=y[:c];b=y[c+k:];return np.concatenate([a[:-f],a[-f:]*np.sqrt(1-w)+b[:f]*np.sqrt(w),b[f:]])
def wr(y,o):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-b:a','192k',o],input=y.astype(np.float32).tobytes(),check=True)
g=np.zeros(int(.1*SR),np.float32);p=lambda y:np.concatenate([g,y,g])
wr(p(S(.06,2.06)),'vb/n20.mp3');wr(p(S(2.56,3.42)),'vb/nw1.mp3');wr(p(S(3.72,4.62)),'vb/nw2.mp3')
A=S(4.93,8.1);B=S(8.34,11.34)
A2=cutS(A,5.58-4.93+.035,50);B2=cutS(B,8.93-8.34+.035,50)
wr(p(A2),'vb/nt1.mp3');wr(p(B2),'vb/nt2.mp3');print(len(A2)/SR,len(B2)/SR)
q=np.zeros(int(.7*SR),np.float32)
wr(np.concatenate([S(2.56,3.42),q,S(3.72,4.62),q,q,A2[:int(1.45*SR)],q,B2[:int(1.35*SR)]]),'choices.mp3')

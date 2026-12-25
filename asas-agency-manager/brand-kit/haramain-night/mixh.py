# صوت مازن فوق haramain-night: ملفات الأسطر vh/0..12.mp3
import subprocess,numpy as np
SR=48000;N=49*SR;V=np.zeros(N,np.float32)
rd=lambda f,ch:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
# سطر، بداية القص، نهايته، مكانه، سرعة
S=[(0,0,2.62,.12,1),(1,0,2.48,3.62,1.06),(1,2.74,3.6,6.0,1.06),(2,0,2.72,6.95,1.05),(3,0,1.32,9.65,1),(3,1.48,4.48,11.5,1.02),(4,0,1.7,14.65,1),(4,1.84,3.7,16.5,1),(5,0,2.52,18.65,1),(6,0,3.84,21.6,1),(7,0,2.64,26.0,1),(8,0,3.86,28.9,1.09),(9,0,1.94,32.75,1),(10,0,3.45,36.0,1),(11,0,3.55,39.95,1),(12,0,2.0,44.5,1.08),(12,2.13,4.76,46.42,1.08)]
last=0
for i,a,b,at,tp in S:
    s=rd(f'vh/{i}.mp3',1)[int(a*SR):int(b*SR),0]
    if tp!=1: s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=s.tobytes(),capture_output=True).stdout,np.float32)
    s=s.copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);ac=np.abs(s)>.01;s*=10**(-17/20)/np.sqrt((s[ac]**2).mean())
    p=int(at*SR);s=s[:N-p];V[p:p+len(s)]+=s;print(i,at,round(at+len(s)/SR,2),'OVERLAP' if at<last-.02 else '');last=at+len(s)/SR
act=(np.abs(V)>.01).astype(np.float32);e=np.convolve(act[::480],np.ones(80)/80,'same');e=np.convolve(np.clip(e*4,0,1),np.ones(40)/40,'same');E=np.interp(np.arange(N),np.arange(len(e))*480,e)
bg=rd('haramain-night-v2.mp4',2)[:N];bg=np.pad(bg,((0,N-len(bg)),(0,0)))
sp=E>.95;v=np.sqrt((V[act>0]**2).mean());r=np.sqrt((bg[sp]**2).mean());g=min(1,v*10**(-19/20)/r);bg=bg*(.55*(1-E)+g*E)[:,None]
print('duck gain',round(float(g),3),'voice-bg dB',round(20*np.log10(v/np.sqrt((bg[sp]**2).mean())),1))
y=bg+np.tanh(V)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','haramain-night-v2.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','volume=2dB,alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','haramain-night-mazen.mp4'],input=y.astype(np.float32).tobytes(),check=True)

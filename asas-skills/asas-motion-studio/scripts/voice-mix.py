# usage: voice-mix.py video.mp4 voice.mp3 cues.json out.mp4
# cues: [[start,dur,at,tempo],...]  البداية والنهاية تُضبطان تلقائياً على أقرب سكوت حقيقي (توقيت الأداة قد يقطع الكلام)
import subprocess,sys,json,numpy as np
V,A,C,O=sys.argv[1:5];T=json.load(open(C));SR=48000
D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V]))
rd=lambda f,ch:np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ac',str(ch),'-ar',str(SR),'-f','f32le','-']),np.float32).reshape(-1,ch).copy()
x=rd(A,1)[:,0];h=SR//100;n=len(x)//h;e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9);sil=e<-45
runs=[];i=0
while i<n:
    j=i
    while j<n and sil[j]: j+=1
    if j-i>=8: runs.append((i/100,j/100))
    i=max(j,i+1)
if not runs or runs[0][0]>.05: runs.insert(0,(0,0))
runs.append((n/100,n/100))
def snap(t): r=min(runs,key=lambda r:0 if r[0]<=t<=r[1] else min(abs(r[0]-t),abs(r[1]-t))); return r
N=int(D*SR);v=np.zeros(N+SR*3,np.float32);last=0
for s,d,at,r in T:
    a=max(0,snap(s)[1]-.06); b=min(n/100,snap(s+d)[0]+.10); seg=x[int(a*SR):int(b*SR)].copy()
    if abs(r-1)>.005:
        seg=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={r}','-f','f32le','-'],input=seg.tobytes(),capture_output=True).stdout,np.float32).copy()
    f=int(.02*SR);seg[:f]*=np.linspace(0,1,f);seg[-f:]*=np.linspace(1,0,f);p=int(at*SR);v[p:p+len(seg)]+=seg
    print(f'{a:.2f}-{b:.2f} -> {at:.2f}..{at+len(seg)/SR:.2f}','OVERLAP' if at<last-.01 else '');last=at+len(seg)/SR
v=v[:N];act=np.abs(v)>.01;v*=10**(-17/20)/np.sqrt((v[act]**2).mean())
v=np.tanh(v*1.0)   # تنعيم الذروات فقط
m=rd(V,2)[:N]; m=np.pad(m,((0,N-len(m)),(0,0)))
# خفض ثابت وناعم للمؤثرات أثناء الجملة كاملة، بلا نبض
env=np.convolve(act.astype(np.float32)[::480],np.ones(60)/60,'same');env=np.clip(env*3,0,1);env=np.convolve(env,np.ones(25)/25,'same');g=1-.3*np.interp(np.arange(N),np.arange(len(env))*480,env)
y=m*g[:,None]*.9+v[:,None]
p=subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=0.8:level=0:attack=3:release=80','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',O],input=y.astype(np.float32).tobytes(),check=True)

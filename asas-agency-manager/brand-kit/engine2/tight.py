# tight.py in out.wav [gap .16] : يقص الوقفات بين الجمل إلى حد أقصى، ويكتب خريطة الزمن out.json [[قديم,جديد],...]
import sys,subprocess,numpy as np,json
f,o=sys.argv[1:3];G=float(sys.argv[3]) if len(sys.argv)>3 else .16;SR=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
h=SR//100;r=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));db=20*np.log10(r+1e-9);pk=np.percentile(db,90)
v=db>pk-26;v=np.convolve(v.astype(float),np.ones(3),'same')>=2 # كلام
i=np.flatnonzero(v);S=[];a=i[0];p=i[0]
for k in i[1:]:
    if k-p>int((G+.06)*100):S.append((a,p+1));a=k
    p=k
S.append((a,p+1));out=[];M=[];t=0
for n,(a,b) in enumerate(S):
    A=max(0,a/100-G*.4);B=min(len(x)/SR,b/100+G*.6);y=x[int(A*SR):int(B*SR)].copy();k=int(.012*SR);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k)
    M+=[[round(A,3),round(t,3)],[round(B,3),round(t+len(y)/SR,3)]];out.append(y);t+=len(y)/SR
y=np.concatenate(out);json.dump(M,open(o.rsplit('.',1)[0]+'.json','w'))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',o],input=y.tobytes());print('من',round(len(x)/SR,2),'إلى',round(t,2),'مقاطع',len(S),[(a/100,b/100) for a,b in S])

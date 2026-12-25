import subprocess,numpy as np
SR=48000;L=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
X={i:L(f'vb2/{i}.mp3') for i in(1,2,3,4)};X['g']=L('/home/user/video-ad-editor/asas-agency-manager/brand-kit/gates-243/voice/3.mp3')
s=lambda i,a,b:X[i][int(a*SR):int(b*SR)].copy();rm=lambda x:np.sqrt((x**2).mean())
W=lambda x,o:subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',o],input=x.astype(np.float32).tobytes())
def pitch(x,r):
    p=np.zeros(SR//5,np.float32);y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=pitch={r}:formant=preserved:transients=smooth','-f','f32le','-'],input=np.concatenate([p,x,p]).tobytes(),capture_output=True).stdout,np.float32);return y
def al(x,y,n): # محاذاة الموجة قبل الدمج
    k=max(range(int(.009*SR)),key=lambda k:float((x[-n:]*y[k:k+n]).sum()/(np.linalg.norm(y[k:k+n])+1e-6)));return y[k:]
def xf(x,y,d,align=True):
    n=int(d*SR);y=al(x,y,n) if align else y;k=np.linspace(0,1,n);return np.concatenate([x[:-n],x[-n:]*np.cos(k*np.pi/2)+y[:n]*np.sin(k*np.pi/2),y[n:]])
rest=s(3,9.69,11.24)
def sab(i,a,b,r):
    pad=.2;y=pitch(s(i,a,b),r) if r!=1 else np.concatenate([np.zeros(SR//5,np.float32),s(i,a,b),np.zeros(SR//5,np.float32)]);n0=SR//5;return y[n0:n0+int((b-a)*SR)]
O={}
for nm,i,a,b,r in(('A',2,7.452,7.722,.84),('B',2,7.452,7.722,.9)):
    x=sab(i,a,b,r);v=x[int(.14*SR):int(.21*SR)];x=x*(rm(s(3,9.755,9.80))/rm(v))*.95;O[nm]=xf(x,rest,.018)
wl=s(3,3.268,3.56);gh=s(1,6.525,7.34);gh*=rm(wl[int(.1*SR):])/rm(gh[int(.1*SR):int(.5*SR)]);Wg=xf(wl,gh,.028)
fd=lambda x:(lambda y,n:(y.__setitem__(slice(0,n),y[:n]*np.linspace(0,1,n)),y.__setitem__(slice(-n*3,None),y[-n*3:]*np.linspace(1,0,n*3)),y)[2])(x.copy(),int(.006*SR))
if __name__=='__main__':
    from faster_whisper import WhisperModel
    m=WhisperModel('small',device='cpu',compute_type='int8');z=lambda d:np.zeros(int(d*SR),np.float32);g=lambda x:x/rm(x)*.12
    for k in O:
        W(g(fd(O[k])),f'as/seven{k}.wav');W(g(fd(Wg)),'as/wala.wav')
        W(np.concatenate([z(.2),g(fd(O[k])),z(.07),g(fd(Wg)),z(.3)]),f'as/full{k}.wav')
        for f in(f'as/seven{k}.wav',f'as/full{k}.wav'):print(f,[q.text for q in m.transcribe(f,language='ar',beam_size=5)[0]])
    print('orig',[q.text for q in m.transcribe('vb2/3.mp3',language='ar',beam_size=5)[0]],len(O['A'])/SR,len(Wg)/SR)
    import ana;ana.draw([('A','as/fullA.wav',0,1.3),('A2','as/fullA.wav',1.2,2.5),('A3','as/fullA.wav',1.9,3.1),('B','as/fullB.wav',0,1.3)],'an.png')

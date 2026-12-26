# ختام باسم الفندق من كلام المالك نفسه: وللحجز + (في فندق كذا) + بأفضل الأسعار، الرابط في البايو
import subprocess,numpy as np,wave,sys,json
SR=48000
def rd(f,a,b,g=None):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-vn','-ac','1','-ar','48000','-af','highpass=f=90','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    if g:x*=g/np.sqrt(np.mean(x[np.abs(x)>.01]**2))
    n=int(.012*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x
H='hc/raw/01.mp4'
def mk(name,parts):
    ref=rd(H,12.78,15.42);g=np.sqrt(np.mean(ref[np.abs(ref)>.01]**2));o=[];
    for p in parts:o.append(np.zeros(int(p*SR),np.float32) if isinstance(p,float) else rd(*p,g))
    x=np.concatenate(o);w=wave.open(f'bk/{name}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close();print(name,round(len(x)/SR,2),flush=True)
A=(H,10.87,11.49);Z=(H,12.78,15.42)
mk('cn',[A,.02,('n4/raw/06.mp4',10.49,11.62),.10,Z])
mk('dl',[A,.02,('dl/raw/18.mp4',3.42,5.22),.10,Z])
mk('dj',[A,.02,('dl/raw/18.mp4',3.42,3.585),('n9/raw/08.mp4',14.07,14.99),.10,('n9/raw/08.mp4',15.60,16.29),.10,Z]) # فندق دبل تري في جبل عمر، بنفس واحد

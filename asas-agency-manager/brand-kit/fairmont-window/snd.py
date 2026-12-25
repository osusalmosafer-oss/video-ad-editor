import subprocess,numpy as np
SR=48000;D=29.45;N=int(D*SR);A=np.zeros((N,2),np.float32);R='../real/'
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
pk=lambda x:x/np.abs(x).max()
def add(x,t,g,pan=0):
    p=int(t*SR)
    if p<0:x=x[-p:];p=0
    x=x[:N-p]*np.float32([1-max(0,pan),1+min(0,pan)]);A[p:p+len(x)]+=x*g
def fade(x,a,b):
    x=x.copy();a,b=int(a*SR),int(b*SR);x[:a]*=np.linspace(0,1,a)[:,None]**2;x[-b:]*=np.linspace(1,0,b)[:,None]**2;return x
im,wh,tk=[pk(rd(R+f'sfx/{i}.mp3')) for i in(788,1461,1059)]
full=lambda a,b,fo:fade(im[int(a*SR):int(b*SR)],.05,fo)
nz=lambda x,db:x*10**(db/20)/np.sqrt((x**2).mean())
h1,h2=nz(rd(R+'px/20710425.mp4'),-25),nz(rd(R+'px/3309006.mp4'),-25)
# أجواء الحرم: حاضرة مع الإطلالة، وتختفي داخل الغرف
add(fade(h1[:int(4.9*SR)],.05,1.2),0,1);add(fade(h2[:int(6*SR)],1.4,.8),18.7,1);add(fade(h1[:int(5*SR)],.8,1.5),24.4,.6)
add(full(1.93,4.6,1.2),0,.42);add(wh,0,.45)
add(fade(im[int(1.1*SR):int(2.3*SR)],.3,.1),1.25,.55) # صعود قبل الابتعاد
add(full(2.02,5,1.5),2.42,.5);add(wh,4.05,.4,.3) # الستارة
add(fade(im[int(1.3*SR):int(2.3*SR)],.3,.08),4.72,.4);add(full(2.02,5.2,1.6),5.75,.6);add(wh,5.6,.5)
for k,t in enumerate((8.35,10.35,12.05,14.05,15.55)): add(wh,t-.17,.62,.35*(-1)**k);add(full(2.05,3.3,.8),t+.1,.34)
add(wh,16.7,.35)
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
for q in np.linspace(0,1,9):add(one,17.4+1.7*q**.8,.12+.12*q)
add(fade(im[int(.9*SR):int(2.3*SR)],.4,.08),17.95,.5);add(full(2.02,6,2),19.35,.62)
add(wh,22.18,.62);add(full(2.05,4,1),22.45,.4);add(wh,24.8,.45);add(full(2.02,5.4,1.8),25.05,.45)
for t in(25.35,25.75,26.1):add(one,t,.22)
A[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-2:LRA=11,aresample=48000','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','fairmont.mp4'],input=A.astype(np.float32).tobytes(),check=True)

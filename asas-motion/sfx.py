import numpy as np, wave
SR=48000;D=18;x=np.zeros(SR*D)
rng=np.random.default_rng(1)
def add(t,s,g=1):
    i=int(t*SR);x[i:i+len(s)]+=s[:len(x)-i]*g
def whoosh(d=.7):
    n=int(d*SR);t=np.linspace(0,1,n);nz=rng.standard_normal(n)
    k=np.cumsum(nz);k-=np.convolve(k,np.ones(400)/400,'same')  # low-ish
    env=np.sin(np.pi*t)**2
    return k/np.abs(k).max()*env*.5
def pop(f=520,d=.18):
    n=int(d*SR);t=np.arange(n)/SR
    return np.sin(2*np.pi*(f+f*1.5*np.exp(-t*40))*t)*np.exp(-t*22)*.5
def ting(f=1320,d=.5):
    n=int(d*SR);t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*8)*.25
for a in [2.8,6.2,9.6,13.6,16.4]: add(a-.1,whoosh())
for t,f in [(.15,440),(.65,520),(3.15,560),(6.5,560),(10.0,560),(16.6,480)]: add(t,pop(f))
for t in [3.3,7.6,10.6,11.2,11.8,12.4]: add(t,ting(1100+int(t*37)%300))
for t in [14.1,14.6,15.1]: add(t,pop(620)); 
add(17.6,ting(1760,.8),1.2)
x=np.clip(x/np.abs(x).max()*.8,-1,1)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())

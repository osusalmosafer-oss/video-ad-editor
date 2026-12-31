# mksx.py : يولّد مكتبة المؤثرات محلياً (بديل kit/sx الضائعة، 31 ديسمبر 2026). يُشغَّل من مجلد فيه conf.json
import sys,os,wave
src=open('../kit/snd4.py').read();exec(src[:src.index('_SX={}')])
E=lambda n,dec:np.exp(-np.arange(n)/SR*dec)
def pad(x,at):return np.pad(x,(int(at*SR),0))
def mix(*L):
    n=max(len(a) for a,_ in L);o=np.zeros(n,np.float32)
    for a,g in L:o[:len(a)]+=a*g
    return norm(o)
def wh(d,pkt,f0,fp,f1,w=.8):return norm(sweep(d,f0,fp,f1,w,pkt/d,2.4))
def metal(d,fs,dec):
    t=np.arange(int(d*SR))/SR;return norm(sum(np.sin(2*np.pi*f*t+i)*np.exp(-t*dec*(1+.35*i))/(1+.5*i) for i,f in enumerate(fs))).astype(np.float32)
air=lambda d,f:norm(sweep(d,f,f*.7,f*.2,1.3,.03,1.2))
X=dict(tap=mix((click(2600,.03),1),(thud(210,60),.35)),tick=mix((click(4200,.025),1),(click(1900,.02),.4)),blip=metal(.18,[880,1320],22),
 tog=mix((click(1500,.05),.8),(thud(120,34),.8),(pad(click(3200,.03),.03),.5)),hit=mix((impact(0),1),(click(1800,.06),.35)),shut=norm(shutter()),
 heart=mix((sub(.34,82,46,15),1),(pad(sub(.26,72,40,19),.23),.62)),
 whlow=wh(.5,.16,110,650,140),whhigh=wh(.42,.145,900,5600,1500,.6),whmid=wh(.58,.22,280,2200,380),whdark=wh(.85,.325,80,480,70,.9),whlong=wh(1.05,.385,190,1700,230),whairy=wh(.68,.241,520,3400,700,.7),
 sw2=wh(.2,.055,1200,5200,2200,.55),swup=wh(.26,.065,500,3000,5200,.6),sll=wh(.3,.09,700,2600,900,.5),slr=wh(.3,.1,800,3000,1000,.5),
 ris1=norm(sweep(.98,170,1300,6200,.75,.94,2.6)),ris2=norm(sweep(1.9,110,1000,6400,.8,.96,2.8)),
 sub15=pad(sub(1.3,70,36,3.2),.36),sub1=pad(sub(.9,78,42,5),.2),
 boombig=mix((sub(1.7,140,36,2.4),1),(air(.5,3200),.35),(click(2200,.07),.3),(pad(sub(1.2,60,34,3),.04),.5)),
 boomdark=mix((sub(2.0,95,30,1.9),1),(air(.7,900),.3),(thud(70,18),.5)),
 boomcin=mix((sub(2.1,150,34,1.9),1),(air(.9,4200),.42),(metal(1.6,[164,247,331,494],3.2),.16),(click(2600,.06),.3)),
 boomtight=mix((sub(.6,170,48,7.5),1),(air(.18,3600),.5),(click(2400,.05),.45)),
 boommetal=mix((sub(1.2,130,42,3.6),.9),(metal(1.5,[212,337,523,781,1130],3.4),.42),(click(3000,.05),.4)))
rng=np.random.default_rng(5)
for nm,n,dt in(('run1',9,.052),('run2',14,.036),('keys',7,.085)):X[nm]=mix(*[(pad(click(2200+rng.uniform(-300,900),.028),i*dt*(1+rng.uniform(-.12,.12))),.6+.4*rng.random()) for i in range(n)])
for k,x in X.items():
    x=np.asarray(x,np.float32);k2=int(.012*SR);x[-k2:]*=np.linspace(1,0,k2);w=wave.open(f'../kit/sx/{k}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*.9*32767).astype(np.int16).tobytes());w.close()
print(len(X))

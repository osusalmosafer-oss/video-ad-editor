# tight.py فيلم مخرج : يقصّر كل سكتة. خريطة زمن واحدة للصورة والصوت والمؤثرات، والكلام نفسه بلا تسريع
import sys,re,json,subprocess,numpy as np,cv2
S='/tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad/'
F,OUT=sys.argv[1],sys.argv[2];_a=sys.argv;sys.argv=['x',F,'x'];sys.path.insert(0,S);import vmix;sys.argv=_a;SR=48000
cut={'17':(19.6,22.6),'18':(1e3,1e3),'19':(17.9,19.8),'20':(1e3,1e3),'21':(8.6,14.1)}[F];SH=cut[1]-cut[0] if cut[0]<900 else 0
P=[]
for i,a,b,at,tp in vmix.P:
    if cut[0]<=at<cut[1]:continue
    P.append((i,a,b,at-SH if at>=cut[1] else at,tp))
if F=='20':P=[p for p in P if p[3]!=18.75]+[(3,1.62,2.16,17.22,1.12),(3,2.36,3.16,17.7,1.12),(5,.03,1.2,18.4,1.12),(3,15.53,16.75,19.42,1.1)]
if F=='21':P+=[(2,.05,.6,6.42,1),(2,7.43,8.02,6.99,1),('asirra',0,.48,7.54,1),(4,4.42,4.77,7.98,1),(1,6.47,7.34,8.32,1.05)]
P.sort(key=lambda p:p[3]);vmix.P=P
D=json.load(open('conf.json'))['D'];V=vmix.voice(int((D+1)*SR))
# مقاطع الكلام الفعلية
n=480;e=np.array([np.sqrt((V[k:k+n]**2).mean()) for k in range(0,len(V)-n,n)]);on=20*np.log10(e+1e-7)>-44;R=[];st=None;la=0
for k,v in enumerate(on):
    if v:
        if st is None:st=k
        la=k
    elif st is not None and k-la>24:R.append([st/100-.02,(la+1)/100+.04]);st=None
if st is not None:R.append([st/100-.02,(la+1)/100+.04])
R[0][0]=max(0,R[0][0])
X=[0.,R[0][0]];Y=[0.,R[0][0]]
for i,(a,b) in enumerate(R):
    if i:g=a-R[i-1][1];ng=min(g,.1+.1*g);X.append(a);Y.append(Y[-1]+ng)
    X.append(b);Y.append(Y[-1]+b-a)
end=min(D,R[-1][1]+.45);X.append(end);Y.append(Y[-1]+end-R[-1][1]);D2=round(Y[-1]*60)/60
FW=lambda t:float(np.interp(t,X,Y)) if t<=X[-1] else 1e4
INV=lambda t:np.interp(t,Y,X)
print('كان',round(D,1),'صار',round(D2,1),'أطول سكتة',round(max(Y[2*i+1]-Y[2*i] for i in range(1,len(R))),2))
if '--dry' in sys.argv:sys.exit()
N=int(D2*SR);V2=np.zeros(N,np.float32)
for a,b in R:
    x=V[int(a*SR):int(b*SR)];p=int(FW(a+1e-4)*SR);x=x[:N-p];V2[p:p+len(x)]+=x
# الصورة: إطار من الخط القديم لكل إطار جديد
RG={'17':[('t0.mp4',460,646),('t1.mp4',1180,1217)],'18':[],'19':[('t0.mp4',1080,1114),('t1.mp4',1218,1374)],'20':[('t0.mp4',1026,1254)],'21':[('t1.mp4',366,520),('t0.mp4',520,564)]}[F]
class Rd:
    def __init__(s,f):s.c=cv2.VideoCapture(f);s.n=-1;s.g=None
    def at(s,n):
        if n>s.n+90:s.c.set(1,n);s.n=n-1
        while s.n<n:
            ok,g=s.c.read();s.n+=1
            if ok:s.g=g
            else:break
        return s.g
C={}
def fr(n):
    for f,a,b in RG:
        if a<=n<b:return C.setdefault(f,Rd(f)).at(n-a)
    m=n+round(SH*60) if SH and n>=cut[0]*60 else n
    k='v2' if m!=n else 'v1';return C.setdefault(k,Rd('v_src.mp4')).at(m)
pr=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709:out_range=tv v.mp4'.split(),stdin=subprocess.PIPE)
pv=-1
for i in range(round(D2*60)):
    o=float(INV(i/60))*60;q=min(int(D*60)-1,int(round(o)));g=fr(q)
    if q-pv>=3 and pv>=0:g=cv2.addWeighted(g,.65,last,.35,0)
    last=fr(q);pv=q;pr.stdin.write(g.tobytes())
pr.stdin.close();pr.wait()
# الصوت
pm=lambda t:-1e3 if cut[0]<=t<cut[1] else FW(t-SH if t>=cut[1] else t)
ti=lambda t:(lambda o:np.where(o>=cut[0],o+SH,o))(INV(t))
s=open('snd.py').read().replace("open('conf.json')","open('conf_snd.json')");m='A=A*1.9+AMB*.5+W*.6;';assert m in s
s=s.replace("N=int(D*SR);","N=N2;",1).replace("t=np.arange(N)/SR","t=TI(np.arange(N)/SR);M=PM",1)
i=s.index(m);j=s.index('\n',i);s=s[:i]+"E,Q=vmix.env(V,80,40)[:,None],vmix.env(V,16,10)[:,None]\n"+s[i:j].replace(m,'A=A*1.9*(1-.45*Q)+(AMB*.5+W*.6)*(1-.55*E);')+';A=A+np.tanh(V)[:,None]'+s[j:]
s=re.sub(r"'[a-z0-9-]+\.mp4'\],input","'"+OUT+"'],input",s);exec(compile(s,'snd','exec'),{'__name__':'snd','N2':N,'V':V2,'vmix':vmix,'TI':ti,'PM':pm})

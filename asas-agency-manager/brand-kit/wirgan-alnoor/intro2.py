# لقطة وحدة: الواجهة ← شباك ← الغرفة ← شاشة التلفزيون ← اللوبي ← اللوحة ← المطعم ← الشباك ← الحرم
import sys;_a=sys.argv;sys.argv=['x','none','0','0']
src=open('intro.py').read();exec(src[:src.index("if __name__")]);sys.argv=_a
frame1=frame
RA,RB=9.5,10.6;LA,LB=13.3,14.3;GA,GB=18.0,19.1;TE=23.6;N=int((TE+.6)*60)
LO=cv2.imread('hi/lobby.png');DN=cv2.imread('ph/h_Dining.jpg');ML,MD=mip(LO),mip(DN)
Q=np.float32
TV=Q([[321,1636],[1212,1785],[1212,2296],[324,2441]]);PN=Q([[252,298],[552,329],[553,814],[253,820]])
def sc(x,y):return[4400+x/.6,900+y/.6]
WQ=Q([sc(67,385),sc(257,385),sc(257,722),sc(67,722)]);WP=Q([sc(256,388),sc(257,722),sc(177,722),sc(177,640),sc(214,545),sc(240,455)])
rect=lambda x0,y0,x1,y1:Q([[x0,y0],[x1,y0],[x1,y1],[x0,y1]])
def A(cx,cy,h):s=H/h;return np.float64([[s,0,540-cx*s],[0,s,960-cy*s],[0,0,1]])
ap=lambda M,p:cv2.perspectiveTransform(Q(p)[None],M)[0]
def wp(M,Hm,q): # يختار دقة مناسبة لمقياس منطقة العبور
    p=ap(Hm,q);s=np.linalg.norm(p[2]-p[0])/np.linalg.norm(q[2]-q[0]);i=min(len(M)-1,max(0,int(np.floor(np.log2(1/s)+.35)))) if s<1 else 0
    f=M[0].shape[1]/M[i].shape[1];return cv2.warpPerspective(M[i],Hm@np.diag([f,f,1.]),(W,H),flags=cv2.INTER_LINEAR if s*f<2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
E5=lambda k:io5(k)*.55+.45*k**1.9
def roomc(t):
    u=(t-DB)/(RA-DB);k=io5((u-.38)/.62);return R0[0]+(1330-R0[0])*k,R0[1],RH*(1-.05*io(u))
def lobc(t):u=(t-RB)/(LA-RB);k=io(u);return 1180-740*k,750-6*k,1500*(1-.05*u)
def dinc(t):u=(t-LB)/(GA-LB);k=io5(u*1.04);return 1151+3010*k,2046,RH*(1-.03*u)
# كل عبور: كاميرا المصدر، رباعي العبور، مستطيل المحتوى، كاميرا المحتوى
def portal(t,a,b,Ms,cs,q,Mc,crec,cc,poly=None):
    k=(t-a)/(b-a);S0=ap(A(*cs(a)),q);S1=ap(A(*cc(b)),crec) if crec is not None else rect(0,0,W,H);r=np.log(np.linalg.norm(S1[2]-S1[0])/np.linalg.norm(S0[2]-S0[0]))
    def cor(k):e=E5(min(1,max(0,k)));w=(np.exp(r*e)-1)/(np.exp(r)-1);return S0+(S1-S0)*w
    P=cor(k);g=wp(Ms,cv2.getPerspectiveTransform(q,Q(P)),q)
    if crec is None:c=cv2.warpPerspective(Mc,cv2.getPerspectiveTransform(rect(0,0,W,H),Q(P)),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    else:c=wp(Mc,cv2.getPerspectiveTransform(crec,Q(P)),crec)
    pp=P if poly is None else ap(cv2.getPerspectiveTransform(q,Q(P)),poly)
    m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.round(np.clip(pp,-9e3,9e3)*8).astype(np.int32)],1,cv2.LINE_AA,3)
    if poly is not None:m=cv2.GaussianBlur(m,(0,0),1.2);m=np.maximum(m,io((k-.62)/.3))
    m=(m*io(k/.22))[:,:,None];g=g*(1-m)+c*m
    v=abs(np.log(np.linalg.norm(cor(k+1/60/(b-a))[2]-cor(k+1/60/(b-a))[0])/np.linalg.norm(P[2]-P[0])))
    return rad(g,min(.26,v*1.5))
def fr(t):return cv2.imread(f'frm/{min(len_f,max(1,round((t-GB)*60)+1)):05d}.jpg')
import os;len_f=len(os.listdir('frm'))
LR=rect(0,0,2000,1500);DR=rect(0,0,2302,4093)
def frame(f):
    t=f/60
    if t<DB:return frame1(f)
    if t<RA:return gr(view(MR,*roomc(t)))
    if t<RB:return gr(portal(t,RA,RB,MR,roomc,TV,ML,LR,lobc))
    if t<LA:return gr(view(ML,*lobc(t)))
    if t<LB:return gr(portal(t,LA,LB,ML,lobc,PN,MD,DR,dinc))
    if t<GA:return gr(view(MD,*dinc(t)))
    if t<GB:return gr(portal(t,GA,GB,MD,dinc,WQ,fr(GB),None,None,WP))
    return gr(fr(t).astype(np.float32))
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        for f in map(int,sys.argv[2:]):cv2.imwrite(f'st/i{f:05d}.png',np.clip(frame(f),0,255))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);pr=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 11 -preset veryfast -pix_fmt yuv420p {sys.argv[4]}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):pr.stdin.write(np.clip(frame(f),0,255).astype(np.uint8).tobytes())
        pr.stdin.close();pr.wait()

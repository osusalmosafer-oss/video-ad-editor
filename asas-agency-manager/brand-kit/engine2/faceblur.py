# faceblur.py in.mp4 out.mp4 [thr] : يغبش الوجوه فقط (بيضاوي بحجم الوجه) وباقي المشهد كما هو
import sys,cv2,numpy as np,subprocess,os
S='/tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad/face/y.onnx'
inp,out=sys.argv[1:3];thr=float(sys.argv[3]) if len(sys.argv)>3 else .5
c=cv2.VideoCapture(inp);fps=c.get(5);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
H,W=F[0].shape[:2];cv2.setNumThreads(4);TW,TH=W//2+80,H//3+80;up=1.6
D=cv2.FaceDetectorYN.create(S,'',(int(TW*up),int(TH*up)),thr,.3,500);step=4 if fps>45 else 2
def det(f):
    B=[]
    for ty in range(3):
        for tx in range(2):
            x0=min(tx*(W//2),W-TW) if tx else 0;y0=min(ty*(H//3),H-TH);t=cv2.resize(f[y0:y0+TH,x0:x0+TW],(int(TW*up),int(TH*up)),interpolation=cv2.INTER_CUBIC);r=D.detect(t)[1]
            if r is not None:B+=[[x0+q[0]/up,y0+q[1]/up,q[2]/up,q[3]/up,q[14]] for q in r]
    k=cv2.dnn.NMSBoxes([b[:4] for b in B],[float(b[4]) for b in B],.1,.3) if B else []
    return [B[i] for i in np.array(k).flatten()]
SC={};K=list(range(0,len(F),step));K+=[len(F)-1] if K[-1]!=len(F)-1 else [];T=[] # مسارات: {إطار: صندوق}
for i in K:
    for b in det(F[i]):
        cx,cy=b[0]+b[2]/2,b[1]+b[3]/2;best=None;bd=1e9
        for t in T:
            j=max(t);q=t[j]
            if i-j<=step*8 and j<i:
                d=np.hypot(cx-q[0]-q[2]/2,cy-q[1]-q[3]/2)
                if d<max(50,1.6*max(b[3],q[3])) and .45<b[3]/q[3]<2.2 and d<bd:bd,best=d,t
        if best is None:best={};T.append(best)
        best[i]=np.array(b[:4]);SC[id(best)]=max(SC.get(id(best),0),float(b[4]))
T=[t for t in T if len(t)>=3 and SC[id(t)]>=.62 and not (np.median([b[3] for b in t.values()])>H*.04 and SC[id(t)]<.86)];print(os.path.basename(inp),len(F),'faces',len(T),[len(t) for t in T],flush=True)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {fps} -i - -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
pad=step*3
for i,f in enumerate(F):
    for t in T:
        k=sorted(t);
        if not k[0]-pad<=i<=k[-1]+pad:continue
        x,y,w,h=[np.interp(i,k,[t[j][q] for j in k]) for q in range(4)];cx,cy=x+w/2,y+h/2;rx,ry=max(6,w*.62),max(7,h*.62);X0,Y0,X1,Y1=[int(v) for v in(max(0,cx-rx*1.5),max(0,cy-ry*1.5),min(W,cx+rx*1.5),min(H,cy+ry*1.5))]
        if X1-X0<6 or Y1-Y0<6:continue
        a=f[Y0:Y1,X0:X1].astype(np.float32);b=cv2.GaussianBlur(a,(0,0),max(2.5,h*.2));yy,xx=np.mgrid[Y0:Y1,X0:X1];m=np.clip((1.12-np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2))/.24,0,1)[:,:,None];f[Y0:Y1,X0:X1]=a*(1-m)+b*m
    p.stdin.write(f.tobytes())
p.stdin.close();p.wait()

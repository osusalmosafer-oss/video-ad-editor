# preh.py NN… : معاينة أفلام صوت المالك (اللقطة الأصلية مع الكتابة) قبل القص
import sys,json,subprocess,cv2,numpy as np
A=[]
for f in sys.argv[1:]:
    T=json.load(open(f'f{f}/conf.json'))['cuts'];S=json.load(open(f'f{f}/sync.json'));fr=[];src=[];M=len(S)
    for s in S:
        c=s['c'];L=T[c+1]-T[c]
        for u in((.6,) if len(S)>5 else (.25,.7) if len(S)>3 else (.2,.5,.85)):
            t=u*L-.06;o=0
            for p,q in s['P']:
                if t<o+q-p:break
                o+=q-p
            fr.append(int((T[c]+u*L)*60));src.append((s['file'],p+t-o))
    subprocess.run(['node','ov.js','still']+[str(x) for x in fr],cwd=f'f{f}',capture_output=True);R=[]
    for x,(p,t) in zip(fr,src):
        r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',p,'-frames:v','1','-vf','scale=216:384:force_original_aspect_ratio=increase,crop=216:384','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
        m=np.frombuffer(r,np.uint8).reshape(384,216,3).astype(float) if len(r)==384*216*3 else np.full((384,216,3),90.);o=cv2.resize(cv2.imread(f'f{f}/ov/{x:05d}.png',-1),(216,384),interpolation=3).astype(float);a=o[...,3:]/255;R.append((m*(1-a)+o[...,:3]*a).astype(np.uint8))
    while len(R)<17:R.append(np.zeros((384,216,3),np.uint8))
    s=np.hstack(R[:17]);cv2.putText(s,f,(4,24),0,.8,(0,255,255),2);A.append(s)
cv2.imwrite('kit/PH.png',np.vstack(A))

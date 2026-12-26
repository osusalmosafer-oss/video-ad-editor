# preov.py NN… : معاينة كتابة كل مشهد فوق لقطته قبل الإخراج
import sys,json,subprocess,cv2,numpy as np,concurrent.futures as cf
def one(f):
    T=json.load(open(f'f{f}/conf.json'))['cuts'];n=len(T)-2;fr=[]
    for i in range(n):fr+=[int((T[i]+(T[i+1]-T[i])*.45)*60),int((T[i+1]-.25)*60)]
    subprocess.run(['node','ov.js','still']+[str(x) for x in fr],cwd=f'f{f}',capture_output=True);C=[l.split() for l in open(f'f{f}/cuts.txt')];R=[]
    for q,x in enumerate(fr):
        l=C[q//2];import os;c=cv2.VideoCapture('x' if os.path.islink(l[1]) else l[1]);c.set(0,1000*(float(l[2])+float(l[3])*(.45 if q%2==0 else .9)));ok,m=c.read()
        if not ok:m=np.full((1280,720,3),90,np.uint8)
        h,w=m.shape[:2];k=max(216/w,384/h);m=cv2.resize(m,None,fx=k,fy=k);m=m[(m.shape[0]-384)//2:][:384,(m.shape[1]-216)//2:][:,:216].astype(float)
        o=cv2.imread(f'f{f}/ov/{x:05d}.png',-1);o=cv2.resize(o,(216,384),interpolation=3).astype(float);a=o[...,3:]/255;m=m*(1-a)+o[...,:3]*a;R.append(m.astype(np.uint8))
    while len(R)<10:R.append(np.zeros((384,216,3),np.uint8))
    s=np.hstack(R[:10]);cv2.putText(s,f,(4,24),0,.8,(0,255,255),2);return s
with cf.ThreadPoolExecutor(3) as e:cv2.imwrite('kit/POV.png',np.vstack(list(e.map(one,sys.argv[1:]))))

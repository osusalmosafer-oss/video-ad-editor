import json,subprocess,cv2,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor as TP
def one(f):
    T=json.load(open(f'f{f}/conf.json'))['cuts'];C=[l.split() for l in open(f'f{f}/cuts.txt')];n=len(C);fr=[int((T[i+1]-.3)*60) for i in range(n)]+[int((T[-1]-.3)*60)];r=subprocess.run(['node','ov.js','still']+[str(x) for x in fr],cwd=f'f{f}',capture_output=True,text=True);print(f,r.stdout[-200:],r.stderr[-200:]);R=[]
    for i,x in enumerate(fr):
        m=np.full((1920,1080,3),60,np.uint8)
        if i<n:
            l=C[i];c=cv2.VideoCapture(l[1]);c.set(0,1000*(float(l[2])+float(l[3])*.8));ok,q=c.read()
            if ok:
                h,w=q.shape[:2];k=max(1080/w,1920/h);q=cv2.resize(q,None,fx=k,fy=k);m=q[(q.shape[0]-1920)//2:][:1920,(q.shape[1]-1080)//2:][:,:1080]
        o=cv2.imread(f'f{f}/ov/{x:05d}.png',-1).astype(float);k=o[...,3:]/255;R.append(cv2.resize((m*(1-k)+o[...,:3]*k).astype(np.uint8),(180,320),interpolation=3))
    while len(R)<13:R.append(R[0]*0)
    return np.hstack(R)
with TP(3) as e:cv2.imwrite('fb/m.png',np.vstack(list(e.map(one,sys.argv[1:]))))

# st4.py film t1 t2 … : لقطات نهائية مركبة قبل الإخراج (قص + كتابة + انتقالات) -> fb/t<film>.png
import sys,subprocess,cv2,numpy as np,os,json
f=sys.argv[1];ts=[round(float(x)*60) for x in sys.argv[2:]];d=f'f{f}'
L=[l.split() for l in open(d+'/cuts.txt')];C=json.load(open(d+'/conf.json'))
from concurrent.futures import ThreadPoolExecutor as P
def cut(l):
    if not os.path.exists(f'{d}/cl/{l[5]}.mp4'):subprocess.run(['bash','kit/cut.sh']+l,capture_output=True)
with P(4) as e:list(e.map(cut,L))
subprocess.run(['ffmpeg','-v','error','-y','-ss','0.5','-i',d+'/cl/c0.mp4','-frames:v','1',d+'/cl/end.png']);n=len(C['cuts'])-1
def pre(i):subprocess.run(['python3','r.py','pre',str(i)],cwd=d)
with P(3) as e:list(e.map(pre,range(n)))
ch=[ts[i::3] for i in range(3) if ts[i::3]]
def go(c):
    a=[str(x) for x in c];r=subprocess.run(['node','ov.js','still']+a,cwd=d,capture_output=True,text=True)
    if r.stdout.strip():print(r.stdout[-300:])
    r=subprocess.run(['python3','r.py','still']+a,cwd=d,capture_output=True,text=True)
    if r.stderr.strip():print(r.stderr[-600:])
with P(3) as e:list(e.map(go,ch))
I=[cv2.resize(cv2.imread(f'{d}/st/{x:05d}.png'),(200,356),interpolation=cv2.INTER_AREA) for x in ts]
while len(I)%10:I.append(I[0]*0)
cv2.imwrite(f'fb/t{f}.png',np.vstack([np.hstack(I[i:i+10]) for i in range(0,len(I),10)]))

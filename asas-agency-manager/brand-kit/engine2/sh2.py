# sh2.py out files... : ورقة سريعة، 6 لقطات لكل ملف بالتوازي
import sys,subprocess,glob,os,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as P
def g(a):
    f,t=a;b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf','scale=170:302:force_original_aspect_ratio=decrease,pad=170:302','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    m=np.frombuffer(b[:154020],np.uint8).reshape(302,170,3).copy() if len(b)>=154020 else np.zeros((302,170,3),np.uint8);cv2.putText(m,os.path.basename(f)[-7:-4]+f' {t:.1f}',(3,20),0,.6,(0,255,255),2);return m
J=[]
for f in sys.argv[2:]:
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout);J+=[(f,d*(i+.3)/6) for i in range(6)]
with P(4) as e:M=list(e.map(g,J))
R=[np.hstack(M[i:i+6]) for i in range(0,len(M),6)]
if len(R)%2:R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))

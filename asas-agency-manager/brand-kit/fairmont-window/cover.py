import cv2,numpy as np,subprocess
def grab(c,t):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'src/{c}.mp4','-frames:v','8','cv/f_%d.png'],check=True)
    F=[cv2.imread(f'cv/f_{i}.png') for i in range(1,9)];s=[cv2.Laplacian(cv2.cvtColor(f,6),cv2.CV_64F).var() for f in F];return F[int(np.argmax(s))]
def out(g,z,cx,cy,ty,n,hi):
    h,w=g.shape[:2];s=1080/w*z;M=np.float32([[s,0,540-cx*w*s],[0,s,ty-cy*h*s]]);g=cv2.warpAffine(g,M,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if hi: # استرجاع تفاصيل الإضاءة العالية
        L=g.mean(2,keepdims=True)/255;b=cv2.GaussianBlur(L[:,:,0],(0,0),45)[:,:,None];g=g*np.clip(1-.42*np.clip((b-.45)/.4,0,1),0,1);d=g-cv2.GaussianBlur(g,(0,0),14);yy=np.clip((np.arange(1920)-330)/120,0,1)[:,None,None];g=g+d*(.15+.4*yy)
    m=g.mean(2,keepdims=True);g=m+(g-m)*1.28;g=(g-10)*1.16;sky=np.clip((330-np.arange(1920))/120,0,1)[:,None,None]*np.clip((m-110)/50,0,1)*float(hi);g=g*(1-sky)+(g*np.float32([1.22,1.06,.88])*1.12)*sky;g=g+(g-cv2.GaussianBlur(g,(0,0),1.6))*.15
    cv2.imwrite(n,np.clip(g*np.float32([.97,1,1.03]),0,255).astype(np.uint8))
out(grab('02',6.12),1.24,.55,.60,790,'cv/A.png',1)

import math,subprocess,concurrent.futures as c,cv2,numpy as np,sys
def tl(la,lo,z):n=2**z;return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def go(la,lo,z,r,o):
    xa,ya=tl(la,lo,z);X,Y=int(xa)-r,int(ya)-r;n=2*r+1;im=np.zeros((n*256,n*256,3),np.uint8)
    def g(a):
        x,y=a;f=f'sat/{z}_{x}_{y}.jpg';subprocess.run(['curl','-sS','-m','20','-o',f,f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}']);return a,cv2.imread(f)
    with c.ThreadPoolExecutor(8) as e:
        for (x,y),t in e.map(g,[(X+i,Y+j) for i in range(n) for j in range(n)]):
            if t is not None:im[(y-Y)*256:(y-Y+1)*256,(x-X)*256:(x-X+1)*256]=t
    p=(int((xa-X)*256),int((ya-Y)*256));cv2.circle(im,p,14,(0,255,255),3);cv2.imwrite(o,im);return X,Y
print(go(21.4012,39.8724,19,2,'b19.png'),go(21.3970221,39.87033,19,2,'o19.png'))

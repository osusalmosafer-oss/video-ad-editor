# صورة جوية كاملة للحرم وما حوله (Esri) بدقة عالية
import cv2,numpy as np,subprocess as sp,math,concurrent.futures as cf,sys
Z=int(sys.argv[1]);LA,LO=21.4213,39.8243;n=2**Z
X=(LO+180)/360*n;Y=(1-math.asinh(math.tan(math.radians(LA)))/math.pi)/2*n
mpp=156543.034*math.cos(math.radians(LA))/n;R=int(1000/mpp/256)+1
x0,y0=int(X)-R,int(Y)-R
def g(a):
    i,j=a;f=f'aer/t/{Z}_{i}_{j}.jpg';import os
    if not os.path.exists(f):sp.run(['curl','-sS','-m','20','-o',f,f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{y0+j}/{x0+i}'])
    return i,j,cv2.imread(f)
W=2*R+1;im=np.zeros((W*256,W*256,3),np.uint8)
with cf.ThreadPoolExecutor(16) as e:
    for i,j,t in e.map(g,[(i,j) for i in range(W) for j in range(W)]):
        if t is not None:im[j*256:j*256+256,i*256:i*256+256]=t
cv2.imwrite(f'aer/e{Z}.png',im);print(Z,im.shape,mpp,'origin',x0,y0)
cv2.imwrite(f'aer/e{Z}s.jpg',cv2.resize(im,(1600,1600),interpolation=cv2.INTER_AREA))

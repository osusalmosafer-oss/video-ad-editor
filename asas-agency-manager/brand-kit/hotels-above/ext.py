# تمديد صورة z19 للشمال بصورة حقيقية (4 صفوف) حتى لا يتكرر الطرف
import cv2,numpy as np,subprocess as sp,concurrent.futures as cf,os
im=cv2.imread('aer/e19.png');assert im.shape[0]==7936;x0,y0=320127,230178;K=4
def g(a):
    i,j=a;f=f'aer/t/n19_{i}_{j}.jpg'
    if not os.path.exists(f):sp.run(['curl','-sS','-m','20','-o',f,f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/19/{y0-K+j}/{x0+i}'])
    return i,j,cv2.imread(f)
t=np.zeros((K*256,7936,3),np.uint8);bad=0
with cf.ThreadPoolExecutor(16) as e:
    for i,j,q in e.map(g,[(i,j) for i in range(31) for j in range(K)]):
        if q is None:bad+=1
        else:t[j*256:j*256+256,i*256:i*256+256]=q
cv2.imwrite('aer/e19n.png',np.vstack([t,im]));print('ناقص',bad)

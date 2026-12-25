# هرم صور القمر الصناعي من 1600 كم إلى 2 كم
import math,subprocess,concurrent.futures as c,cv2,numpy as np,os,json
def tl(la,lo,z):n=2**z;return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
K=(21.4225,39.8262);Hh=(21.40075,39.872796)
def get(a):
    z,x,y=a;f=f'sat/sat{z}_{x}_{y}.jpg'
    if not os.path.exists(f) or os.path.getsize(f)<500:
        for _ in range(3):
            subprocess.run(['curl','-sS','-m','25','-o',f,f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'],stderr=subprocess.DEVNULL)
            if os.path.exists(f) and os.path.getsize(f)>500:break
    return a,cv2.imread(f)
M={};J=[]
for z in range(6,18):
    a=tl(*K,z);b=tl(*Hh,z);x0=int(min(a[0],b[0])-3.6) if z<15 else int(b[0]-4.5);x1=int(max(a[0],b[0])+3.6) if z<15 else int(b[0]+4.5);y0=int(min(a[1],b[1])-5.4) if z<15 else int(b[1]-6.5);y1=int(max(a[1],b[1])+5.4) if z<15 else int(b[1]+6.5)
    M[z]=[x0,y0,x1-x0+1,y1-y0+1];J+=[(z,x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
print(len(J));im={z:np.zeros((m[3]*256,m[2]*256,3),np.uint8) for z,m in M.items()};bad=0
with c.ThreadPoolExecutor(24) as e:
    for (z,x,y),t in e.map(get,J):
        if t is None:bad+=1;continue
        X,Y=x-M[z][0],y-M[z][1];im[z][Y*256:Y*256+256,X*256:X*256+256]=t
for z in im:cv2.imwrite(f'pyr{z}.jpg',im[z],[1,93])
json.dump(M,open('pyr.json','w'));print('bad',bad)
# خريطة الأرض للكرة
W=8192;z=5;J=[(5,x,y) for x in range(32) for y in range(32)];g=np.zeros((8192,8192,3),np.uint8)
with c.ThreadPoolExecutor(24) as e:
    for (_,x,y),t in e.map(get,J):
        if t is not None:g[y*256:y*256+256,x*256:x*256+256]=t
la=np.radians(np.linspace(90,-90,4096));my=(1-np.arcsinh(np.tan(np.clip(la,-1.483,1.483)))/np.pi)/2*8192
mx,myy=np.meshgrid(np.arange(8192,dtype=np.float32),my.astype(np.float32));cv2.imwrite('earth.jpg',cv2.remap(g,mx,myy,cv2.INTER_LINEAR),[1,92]);

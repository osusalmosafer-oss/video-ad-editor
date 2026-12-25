import math,subprocess,concurrent.futures as c,cv2,numpy as np,json,os
R=6378137;LA0,LO0=21.440,39.845;K=math.cos(math.radians(LA0))
loc=lambda lo,la:((lo-LO0)*math.pi/180*R*K,(la-LA0)*math.pi/180*R)
def tl(la,lo,z):n=2**z;return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def ll(x,y,z):n=2**z;return math.degrees(math.atan(math.sinh(math.pi*(1-2*y/n)))),x/n*360-180
def get(a):
    u,f=a
    if not os.path.exists(f) or os.path.getsize(f)<500:
        for _ in range(3):
            subprocess.run(['curl','-sS','-m','25','-o',f,u]);
            if os.path.exists(f) and os.path.getsize(f)>500:break
    return cv2.imread(f)
def mos(w,s,e,n,z,src,out=None):
    x0,y0=map(int,tl(n,w,z));x1,y1=map(int,tl(s,e,z));W,H=x1-x0+1,y1-y0+1;im=np.zeros((H*256,W*256,3),np.uint8)
    J=[(i,j) for j in range(H) for i in range(W)]
    U=[(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y0+j}/{x0+i}' if src=='sat' else f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x0+i}/{y0+j}.png',f'sat/{src}{z}_{x0+i}_{y0+j}'+('.jpg' if src=='sat' else '.png')) for i,j in J]
    with c.ThreadPoolExecutor(16) as ex:
        for (i,j),t in zip(J,ex.map(get,U)):
            if t is not None:im[j*256:j*256+256,i*256:i*256+256]=t
    N,Wl=ll(x0,y0,z);S,El=ll(x1+1,y1+1,z);a=loc(Wl,N);b=loc(El,S)
    if out:cv2.imwrite(out,im,[1,90]);print(out,im.shape,len(J))
    return im,[a[0],b[0],a[1],b[1]] # x0,x1,yN,yS
M={}
M['far']=mos(39.74,21.32,39.96,21.50,14,'sat','t_far.jpg')[1]
M['mid']=mos(39.813,21.414,39.877,21.467,17,'sat','t_mid.jpg')[1]
M['hot']=mos(39.8478,21.4385,39.856,21.4463,19,'sat','t_hot.jpg')[1]
M['har']=mos(39.8205,21.4165,39.8315,21.4275,18,'sat','t_har.jpg')[1]
d,b=mos(39.74,21.32,39.96,21.50,13,'dem');d=d.astype(np.float32);h=d[:,:,2]*256+d[:,:,1]+d[:,:,0]/256-32768;h=cv2.GaussianBlur(h,(0,0),1.1);h.astype('<f4').tofile('dem.bin');M['dem']=b+[h.shape[1],h.shape[0]];print(h.min(),h.max())
def H(x,y):
    x0,x1,yn,ys,w,hh=M['dem'];u=(x-x0)/(x1-x0)*w-.5;v=(y-yn)/(ys-yn)*hh-.5;return float(cv2.getRectSubPix(h,(1,1),(u,v))[0,0])
B=[];rng=np.random.default_rng(3);cnt=0
HX,HY=loc(39.85187,21.44215)
for fn in('ovt.geojson',):
    for f in json.load(open(fn))['features']:
        p=f['properties'];g=f['geometry']
        if p.get('is_underground') or p.get('has_parts'):continue
        for q in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
            r=[loc(*z) for z in q[0][:-1]];
            if len(r)<3:continue
            A=np.array(r);ar=abs(np.dot(A[:,0],np.roll(A[:,1],1))-np.dot(A[:,1],np.roll(A[:,0],1)))/2;cx,cy=A.mean(0)
            if ar<25:continue
            hh=p.get('height') or (p.get('num_floors') or 0)*3.4
            if hh:cnt+=1
            else:hh=(rng.uniform(7,12) if ar<140 else rng.uniform(13,21) if ar<600 else rng.uniform(16,27) if ar<2500 else 14)
            if math.hypot(cx-HX,cy-HY)<16:print('HOTEL',ar,hh)
            B.append([round(hh,1),round(p.get('min_height') or 0,1),round(H(cx,cy),1),[round(k,1) for z in r for k in z],p.get('class') or ''])
json.dump(B,open('b.json','w'));M['hotel']=[HX,HY,H(HX,HY)];kx,ky=loc(39.8262,21.4225);M['kaaba']=[kx,ky,H(kx,ky)]
json.dump(M,open('m.json','w'));print(len(B),cnt,M)
print(sorted([(b[0],b[4]) for b in B if b[0]>90],reverse=True)[:12])

d=json.load(open('rt.json'))['routes'][0];json.dump([loc(*c) for c in d['geometry']['coordinates']],open('route.json','w'))
# خط الأفق من الدور 15 للفندق باتجاه جبل النور
JX,JY=loc(39.8597322,21.4577836);az0=math.degrees(math.atan2(JX-HX,JY-HY));print('bearing',az0,'dist',math.hypot(JX-HX,JY-HY),'peak',H(JX,JY),'hotel',H(HX,HY))
eye=H(HX,HY)+55;P=[]
for a in np.arange(az0-24,az0+24,.15):
    r=math.radians(a);m=-90
    for q in np.arange(250,9000,18):
        x,y=HX+q*math.sin(r),HY+q*math.cos(r);m=max(m,math.degrees(math.atan2(H(x,y)-eye,q)))
    P.append(m)
P=np.array(P);im=np.full((420,960,3),255,np.uint8)
for i,v in enumerate(P):cv2.line(im,(i*3,420),(i*3,int(380-v*20)),(110,120,130),3)
cv2.line(im,(480,0),(480,60),(0,0,255),2);cv2.imwrite('sky.png',im)

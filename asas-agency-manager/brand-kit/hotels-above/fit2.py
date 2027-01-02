import sys;sys.path.insert(0,'aer')
import numpy as np,json
from scipy.optimize import least_squares
from pins import px,P
M=.278; K0=px(21.4225,39.8262)
_o=lambda la,lo,a,b:(px(la,lo)[0]+a,px(la,lo)[1]+b)
P=dict(P);P.update(rotana=_o(21.4199,39.8213,-15,-85),sofitel=_o(21.4199,39.8213,-35,490),sheraton=_o(21.4251,39.8197,-50,-105),kinda=_o(21.4187,39.8242,37,31))
w=lambda p,z:((p[0]-K0[0])*M,-(p[1]-K0[1])*M,z)
z1=lambda u,v:(600+u/1.2258,1150+v/1.2258); z2=lambda u,v:(2050+u/1.652,1100+v/1.652); F=4527/1900; im=lambda u,v:(u*F,v*F)
A=[((4172,3939),38,z1(1571,870)),((4128,3885),38,z1(1632,864)),((4094,3826),38,z1(1693,860)),
((5047,3961),89,z1(1290,893)),((3851,4035),89,z1(1617,640)),((3929,4145),89,z1(1521,648)),
((4995,2495),40,im(1220,873)),((3414,4189),75,z1(1612,530)),(P['fairmont'],601,im(370,168)),(K0,13,z1(1770,1100)),(P['qibla'],235,(755,1365)),(P['hajar'],245,(890,1345)),(P['marwa'],215,(1147,1420)),(P['raffles'],240,(1310,1375))]
def proj(q,X):
    c=np.array(q[:3]);yaw,pit,rol,f=q[3:7];d=np.array(X)-c
    r=np.array([np.cos(yaw),-np.sin(yaw),0]);h=np.array([np.sin(yaw),np.cos(yaw),0]);u=np.array([0,0,1.])
    fw=h*np.cos(pit)+u*np.sin(pit);up=-h*np.sin(pit)+u*np.cos(pit)
    a,b,z=d@r,d@up,d@fw;x,y=f*a/z,-f*b/z
    return 2263+x*np.cos(rol)-y*np.sin(rol),1426+x*np.sin(rol)+y*np.cos(rol)
L=lambda q,X:(X[0]-q[7]*X[2],X[1]-q[8]*X[2],X[2])
H=dict(raffles=240,marwa=215,pullman=240,hajar=245,maqam=250,qibla=235,fairmont=480,safwah=110,mtowers=90,kinda=100,address=160)
def res(q):return np.concatenate([np.subtract(proj(q,L(q,w(p,z))),t) for p,z,t in A]+[[(1426+q[6]*np.tan(q[4])-925)*.5,q[5]*2000,(q[2]-400)*.1,q[7]*30,q[8]*30]])
if __name__=='__main__':
    best=None
    for d in(800,1200,2000):
        for yaw in(215,235,255):
            a=np.radians(yaw-180);q=[d*np.sin(a),d*np.cos(a),400,np.radians(yaw),-.15,0,3500,0,0]
            r=least_squares(res,q,x_scale=[500,500,200,.3,.1,.05,1000,.1,.1],loss='soft_l1',f_scale=15)
            if best is None or r.cost<best.cost:best=r
    q=best.x;print(best.cost,np.round(q,3),'yaw',np.degrees(q[3]));print(np.round(res(q)[:-5].reshape(-1,2)))
    json.dump(list(q),open('ph/cam2.json','w'))
    import cv2
    i=cv2.imread('ph/k1.jpg')
    for k,p in P.items():
        h=H.get(k,90);g=L(q,w(p,h));a=proj(q,(g[0],g[1],0));b=proj(q,g);a=tuple(map(int,a));b=tuple(map(int,b))
        cv2.line(i,a,b,(0,0,255),4);cv2.putText(i,k,(b[0]-40,b[1]-10),0,1.3,(0,0,0),8);cv2.putText(i,k,(b[0]-40,b[1]-10),0,1.3,(0,255,255),3);print(k,a,b)
    cv2.imwrite('ph/g1.jpg',cv2.resize(i[1000:2200,500:2400],None,fx=1,fy=1));cv2.imwrite('ph/g2.jpg',i[1000:2000,2000:4000])

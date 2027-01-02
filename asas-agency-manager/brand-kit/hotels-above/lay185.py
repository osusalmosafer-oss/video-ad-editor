# توزيع أسماء الفنادق على الصورة الثابتة بلا تراكب ولا تقاطع
import math,random,json,sys
S=.4337;X0=665;Y0=600
# المفتاح: عربي، إنجليزي، نقطة المبنى في الصورة الأصلية، العرض، خلف مبنى آخر
H={'fairmont':('فيرمونت','Fairmont',885,480,170,0),'qibla':('سويس أوتيل مكة','Swissôtel Makkah',770,1560,262,0),'hajar':('موفنبيك هاجر','Mövenpick Hajar',925,1560,226,0),
'pullman':('بولمان زمزم','Pullman ZamZam',1085,1290,212,0),'maqam':('سويس أوتيل المقام','Swissôtel Al Maqam',1247,1302,300,0),'marwa':('المروة ريحان','Al Marwa Rayhaan',1150,1425,218,0),'raffles':('رافلز','Raffles',1310,1378,232,1),
'safwah':('أبراج الصفوة','Al Safwah Towers',1160,1850,216,0),'mtowers':('أبراج مكة','Makkah Towers',1540,1675,180,0),'jumeirah':('جميرا','Jumeirah',1525,1480,122,0),
'conrad':('كونراد','Conrad',1700,1460,222,1),'hyatt':('حياة ريجنسي','Hyatt Regency',1888,1460,214,1),'hsuites':('هيلتون الأجنحة','Hilton Suites',2035,1450,240,0),'tawhid':('دار التوحيد','Dar Al Tawhid',1962,1592,196,0),'address':('العنوان','Address',2338,1215,140,0),'hconv':('هيلتون المؤتمرات','Hilton Convention',2520,1415,266,0),
'dtree':('دبل تري','DoubleTree',2610,1290,142,0),'marriott':('ماريوت','Marriott',2680,1420,140,0),'anjum':('أنجم','Anjum',2877,1430,112,0),'sheraton':('شيراتون','Sheraton',3105,1446,158,0),'tilal':('تلال','Tilal',3025,1450,100,0)}
SM={'maqam':32,'qibla':32,'hconv':32,'hsuites':34,'raffles':33,'conrad':34,'hyatt':34,'marwa':34,'pullman':34}
_w=json.load(open('aer/w185.json'));H={k:v[:4]+(round((_w[k]-26)*SM.get(k,36)/36)+26,v[5]) for k,v in H.items()}
K=list(H);PH=78;HT={k:PH+(74 if H[k][5] else 0) for k in H};D={k:((H[k][2]-X0)*S,Y0+H[k][3]*S) for k in K}
UP=[r for r in range(356,1170,86)];LOW=[1462,1546,1630]
BOT={'qibla','hajar','safwah','mtowers'}
def seg(a,b,c,d):
    o=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return o(a,b,c)*o(a,b,d)<0 and o(c,d,a)*o(c,d,b)<0
def anchor(k,p):
    if k=='tawhid':return (p[0]-H[k][4]/2+3,p[1])
    w=H[k][4]/2-26;x=min(max(D[k][0],p[0]-w),p[0]+w);return (x,p[1]+(HT[k]/2-3 if D[k][1]>p[1] else -HT[k]/2+3))
def hitbox(a,b,x0,y0,x1,y1):
    for i in range(0,41):
        u=i/40;x=a[0]+(b[0]-a[0])*u;y=a[1]+(b[1]-a[1])*u
        if x0<x<x1 and y0<y<y1:return 1
    return 0
TW=(62,840,166,1200)
def pair(i,j,P):
    a,b=P[i],P[j];c=0
    ox=(H[i][4]+H[j][4])/2+16-abs(a[0]-b[0]);oy=(HT[i]+HT[j])/2+5-abs(a[1]-b[1])
    if ox>0 and oy>0:c+=400+ox*oy*.05
    A,B=anchor(i,a),anchor(j,b)
    if seg(A,D[i],B,D[j]):c+=300
    for k,q,e in((i,A,b),(j,B,a)):
        o=j if k==i else i
        if hitbox(q,D[k],e[0]-H[o][4]/2-4,e[1]-HT[o]/2-6,e[0]+H[o][4]/2+4,e[1]+HT[o]/2+6):c+=300
    # خطوط متلاصقة
    if abs(A[0]-B[0])<14 and abs(D[i][0]-D[j][0])<14:c+=25
    return c
def one(k,P):
    if k=='tawhid':return 0
    p=P[k];A=anchor(k,p);c=(600 if abs(p[1]-D[k][1])<HT[k]/2+20 else 0)+math.hypot(A[0]-D[k][0],A[1]-D[k][1])*.12+abs(A[0]-D[k][0])*.12
    x0,x1=p[0]-H[k][4]/2,p[0]+H[k][4]/2
    if x0<24 or x1>1056:c+=900
    if x0<TW[2]+10 and p[1]+PH/2>TW[1]-35:c+=500 if k not in BOT else 0
    if k=='fairmont':c+=abs(p[1]-734)*2
    if k!='fairmont' and hitbox(A,D[k],*TW):c+=400
    if k in BOT and x1>505:c+=500
    for o in K:
        if abs(p[0]-D[o][0])<H[k][4]/2+14 and abs(p[1]-D[o][1])<HT[k]/2+14:c+=300
        if o!=k and abs(A[0]-D[o][0])<400 and hitbox(A,D[k],D[o][0]-15,D[o][1]-15,D[o][0]+15,D[o][1]+15):c+=150
    return c
def solve(seed,n=48000):
    R=random.Random(seed);rows=lambda k:LOW if k in BOT else ([r+43 for r in UP[:-1]] if H[k][5] else UP)
    def rp(k):return (714,1292) if k=='tawhid' else (min(max(D[k][0]+R.gauss(0,130),24+H[k][4]/2),1056-H[k][4]/2),R.choice(rows(k)))
    P={k:rp(k) for k in K};O={k:one(k,P) for k in K};Q={(i,j):pair(K[i],K[j],P) for i in range(len(K)) for j in range(i+1,len(K))}
    cost=sum(O.values())+sum(Q.values());best=(cost,dict(P))
    for it in range(n):
        T=120*(1-it/n)**2+.3;ks=[R.choice(K)];old={}
        if R.random()<.25:ks.append(R.choice(K))
        for k in set(ks):old[k]=P[k]
        if len(old)==2 and 'tawhid' not in old and H[ks[0]][5]==H[ks[1]][5] and (ks[0] in BOT)==(ks[1] in BOT):
            a,b=ks;P[a],P[b]=(P[a][0],P[b][1]),(P[b][0],P[a][1])
        else:
            for k in old:P[k]=rp(k) if R.random()<.35 else P[k] if k=='tawhid' else (min(max(P[k][0]+R.gauss(0,30),24+H[k][4]/2),1056-H[k][4]/2),R.choice(rows(k)) if R.random()<.3 else P[k][1])
        I={K.index(k) for k in old};nO={k:one(k,P) for k in old};nQ={q:pair(K[q[0]],K[q[1]],P) for q in Q if q[0] in I or q[1] in I}
        d=sum(nO[k]-O[k] for k in nO)+sum(nQ[q]-Q[q] for q in nQ)
        if d<0 or R.random()<math.exp(-d/T):
            O.update(nO);Q.update(nQ);cost+=d
            if cost<best[0]:best=(cost,dict(P))
        else:P.update(old)
    return best
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:r=sorted(p.map(solve,[int(x) for x in sys.argv[1:5]]),key=lambda z:z[0])
    print([round(z[0]) for z in r]);P=r[0][1];bad=[(a,b) for i,a in enumerate(K) for b in K[i+1:] if pair(a,b,P)>=100];print('bad',bad);print({k:round(one(k,P)) for k in K if one(k,P)>130})
    json.dump({k:(round(P[k][0]),P[k][1]) for k in K},open('aer/lay185.json','w'))

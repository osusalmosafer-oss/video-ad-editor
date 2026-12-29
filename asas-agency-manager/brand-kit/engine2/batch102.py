import sys;sys.path.insert(0,'kit')
# 102 أمانات الحرم بصوت المالك وتصويره الخام (29 ديسمبر 2026). 3 مراكز بترتيب كلامه. صوت الشارع الأصلي (nat). الختام في مركز 3 من تسجيله الثاني («رضي الله عنه» كاملة)
import re,json,subprocess
src=open('kit/batchZ.py').read().split("G('133'")[0];exec(src)
W={'rj/raw/l2.mp4':"جاي@.03-.24 تعتمر@.24-.72 ومعك@.72-1.04 شنطتك@1.04-1.56 فهذه@1.62-1.96 3@1.96-2.44 أماكن@2.44-2.84 لحفظ@2.84-3.18 الأمتعة@3.18-3.54 المجانية@3.54-4.1 في@4.1-4.2 المسجد@4.2-4.52 الحرام@4.52-4.88 مركز@5.15-5.5 حفظ@5.5-5.74 الأمتعة@5.74-6.12 رقم@6.12-6.42 1@6.42-6.8 بجوار@7.42-7.96 فندق@7.96-8.42 الصفوة@8.42-8.82 وكذلك@8.95-9.32 دورة@9.32-9.82 مياه@9.82-10.16 رقم@10.16-10.42 2@10.42-10.78",
'rj/raw/l3.mp4':"مركز@.02-.3 حفظ@.3-.56 الأمتعة@.56-1 الثاني@1-1.64 بجوار@2-2.44 دورة@2.44-2.86 مياه@2.86-3.22 رقم@3.22-3.44 6@3.44-3.78 أكرمكم@3.78-4.18 الله@4.18-4.48 ودار@4.48-5.04 التوحيد@5.04-5.6 وكذلك@6.1-6.64 أبراج@6.64-7.08 مكة@7.08-7.44 ودورة@7.44-7.86 مياه@7.86-8.2 رقم@8.2-8.54 7@8.9-9.42",
'rj/raw/l1.mp4':"مركز@.02-.26 حفظ@.26-.52 الأمتعة@.52-.9 الثالث@.9-1.52 في@1.52-1.66 الغزة@1.66-2.16 بجانب@2.75-3.22 مكتبة@3.22-3.8 مكة@3.8-4.18 المكرمة@4.18-4.76 وكذلك@5.25-5.68 باصات@5.68-6.6 باب@6.6-7.04 علي@7.04-7.3 رضي@7.3-7.72 الله@7.72-7.9 عنه@7.9-8.25"}
def ws_(t):return [[a.split('@')[0],*map(float,a.split('@')[1].split('-'))] for a in t.split()]
for k,t in W.items():
    w=ws_(t);gen.VX[k]=[dict(a=w[0][1],b=w[-1][2],t=' '.join(x[0] for x in w),w=w)]
CAPST={(k,ws_(t)[0][1]) for k,t in W.items()}
E_={'rj/raw/l2.mp4':10.85,'rj/raw/l3.mp4':9.46,'rj/raw/l1.mp4':8.26}
for k,b in E_.items():CAPEND[(k,b)]=b
G('102',[(VV(k,[(ws_(W[k])[0][1],E_[k])],'','cn_street',tr,'none'),[]) for k,tr in(('rj/raw/l2.mp4','h'),('rj/raw/l3.mp4','f'),('rj/raw/l1.mp4','f'))]+[(X(BOOK()),[])],('احفظها','*لعمرتك'),(1,1.75,'معك شنطة؟','3 أماكن مجانية بالحرم',185,108,1180),blur=())
C=json.load(open('f102/conf.json'));C['nat']=1;json.dump(C,open('f102/conf.json','w'),ensure_ascii=False)
O={v[0]:round(v[3]-v[1],3) for v in C['vo']};cu=C['cuts'];print(O,cu,C['vo'])
# كابشن بعباراته: (الملف، أول كلمة، آخر كلمة، الإنجليزي)
PH=[('l2',0,3,'Coming for Umrah with your bag?'),('l2',4,6,'Here are 3 places'),('l2',7,9,'With free luggage storage'),('l2',10,12,'At Al-Masjid Al-Haram'),('l2',13,17,'Luggage storage center 1'),('l2',18,20,'Next to Al Safwah Hotel'),('l2',21,25,'And near restrooms 2'),
('l3',0,3,'Luggage storage center 2'),('l3',4,8,'Next to restrooms 6'),('l3',9,10,None),('l3',11,12,'And Dar Al Tawhid Hotel'),('l3',13,15,'And also Makkah Towers'),('l3',16,19,'And restrooms 7'),
('l1',0,5,'The third center, in Al Ghazzah'),('l1',6,9,'Next to Makkah Library'),('l1',10,13,'And also the Bab Ali buses'),('l1',14,16,'May Allah be pleased with him')]
cap=[];EN=[]
for i,(f,a,b,en) in enumerate(PH):
    k=f'rj/raw/{f}.mp4';w=ws_(W[k]);o=O[k];nx=PH[i+1] if i+1<len(PH) else None
    e=o+(ws_(W[k])[nx[1]][1] if nx and nx[0]==f else E_[k]+.1);e=min(e,o+w[b][2]+.5)
    cap.append(f"cap({json.dumps([[x[0],round(o+x[1],2)] for x in w[a:b+1]],ensure_ascii=False)},{e:.2f},112,1440);")
    if en:EN.append([en,round(o+w[a][1]+.03,2),round(e,2)])
p='f102/ov.html';h=open(p).read();L=re.findall(r'cap\(\[\[.*?\]\],[\d.]+,112,1440\);',h);n=[i for i,l in enumerate(L) if float(re.search(r'",\s*([\d.]+)\]',l)[1])<cu[3]-.1]
x=h.index(L[0]);y=h.index(L[n[-1]])+len(L[n[-1]]);h=h[:x]+'\n'.join(cap)+h[y:];open(p,'w').write(h)
r=[re.findall(r'"([^"]+)",\s*([\d.]+)',l) for l in L[n[-1]+1:]];print(r)
D=C['D'];t0=cu[3];EN+=[['To book hotels in Makkah',round(t0+.15,2),round(float(r[-1][0][1])-.05,2)],['Link in bio',round(float(r[-1][0][1]),2),D-.1]]
o2=O['rj/raw/l2.mp4']+5.1
NM_=[['Luggage center 1',round(o2,2),cu[1]-.05,628,'مركز 1'],['Luggage center 2',cu[1]+.15,cu[2]-.05,628,'مركز 2'],['Luggage center 3',cu[2]+.15,cu[3]-.05,628,'مركز 3']]
json.dump(dict(lines=EN,names=NM_),open('kit/en_102.json','w'),ensure_ascii=False,indent=0);subprocess.run(['python3','kit/en.py','102'],check=True)

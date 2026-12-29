import sys;sys.path.insert(0,'kit')
# 42 وين تتغدى في جبل عمر؟ محرك v4 (28 ديسمبر، المالك: «أبغاه يشد أكثر وارفع الجودة»، «عبارة بدون صوت»، بلا جو مول، بلا صمت). كل كلمة على الشاشة منطوقة
_w=open('kit/batchW.py').read();exec(_w.split('# 125 أفشل طريقة')[0])
Q42=[];FX_=[]
def SC(d,src,l1,l2=None,wt=(),tx='slam',mv='push',tr='w',z1=150,z2=140,js='',fx=(),vo=()):
    i=len(Q42);t=sum(s['d'] for s in Q42)
    s=X(P(d,src,l1,l2,z1=z1,z2=z2,room='cn_street',tr=tr,js=js,wt=list(wt) or None),tx,mv=mv) if l1 else X(S(d,(*src,round(d+.53,2)),js=js,room='cn_street',tr=tr,z=(1,1.0)),mv=mv)
    Q42.append(s)
    for c in fx:FX_.append([c[0],round(t+c[1],2)]+list(c[2:]))
    for f,a,b,l in vo:MZ_.append((f,a,b,i,l))
MZ_=[];V='mz/42.wav';N4='mz3/m4.wav'
HK42=f"{{const w=el(FX,'t','inset:0');const g=el(w,'t','left:0;top:800px;width:1080px;height:1120px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.6) 45%,rgba(10,18,48,.75))');wordsK(w,1130,185,[['وين',.12],['تتغدى',.46]],{{k:'slam'}});wordsK(w,1375,165,[['في',.94],['جبل',1.05,B],['عمر؟',1.3,B]],{{k:'slam'}});an.push(t=>{{w.style.opacity=1-cl((t-1.72)/.1)}})}}"
NUM=lambda n,nm,z:f"bigN(s,210,'{n}',R(.08),99,360,B);"+DK(900)+WK(1290,z,nm,.2,'side',.32)
SC(.95,('w2/m42a.mp4',0),None,js=HK42,tr='h',mv='push',fx=[('boomcin',.1,.7),('hit',.46,.5)],vo=[(V,.03,1.58,.14)])
SC(.45,('w2/m42b.mp4',0),None,tr='x',mv='punch',fx=[('shut',.02,.45)])
SC(.45,('rom/1.mp4',6.6),None,tr='x',mv='punch',fx=[('shut',.02,.45)])
SC(2.12,('w2/m42c.mp4',0),'لِطابق *المطاعم','*مدخلين',(.12,.55,1.2),tx='box',tr='u',z1=128,z2=230,fx=[('tog',.12,.4),('hit',1.2,.6)],vo=[(N4,.02,2.0,.05)])
SC(1.42,('rm/hy.mp4',0),None,js=NUM(1,'حياة *ريجنسي',160),tr='w',mv='none',fx=[('hit',.08,.5)],vo=[(V,3.6,4.7,.16)])
SC(1.42,('rm/hs.mp4',0),None,js=NUM(2,'وأجنحة *هيلتون',150),tr='w',mv='none',fx=[('hit',.08,.5)],vo=[(V,4.81,5.88,.18)])
SC(1.5,('w2/m42d.mp4',0),'*اطلع','*الدور *الرابع',(.12,.55,.85),tx='rise',tr='u',mv='push',z1=230,z2=165,fx=[('swup',.1,.4),('tap',.85,.5)],vo=[(V,6.18,7.4,.12)])
SC(1.05,('w2/m42e.mp4',0),'خذ *البيك',None,(.14,.42),tr='w',mv='punch',z1=200,fx=[('hit',.42,.6)],vo=[(V,7.48,8.22,.12)])
SC(1.2,('w2/m42f.mp4',0),'أو *الطازج',None,(.12,.4),tr='w',mv='punch',z1=190,fx=[('hit',.4,.6)],vo=[(V,8.22,9.14,.12)])
SC(2.6,('w2/m42g.mp4',0),'دوّر لك على *طاولة','عند *الشباك',(.12,.6,.82,1.02,1.52,1.72),tx='side',tr='g',mv='dl',z1=112,z2=185,fx=[('tog',.12,.4),('tap',1.02,.4)],vo=[(N4,2.06,4.42,.12)])
SC(2.0,('w2/m42h.mp4',0),'ومن هنا','تشوف *الحرم',(.14,.42,.75,1.25),tx='slam',tr='i',mv='push',z1=150,z2=175,fx=[('ris1',.6,.3),('boomcin',1.25,.7)],vo=[(V,10.84,12.62,.1)])
SC(2.45,('rm/g4.mp4',0),'ومن *مدخل *كونراد','بوابة *3',(.14,.5,.85,1.35,1.85),tx='box',tr='d',mv='none',z1=125,z2=200,fx=[('tog',.14,.4),('hit',1.85,.6)],vo=[(V,12.8,15.04,.1)])
SC(1.5,('rom/1.mp4',4.2),'تطلع','*للرومانسية',(.14,.62),tr='u',mv='push',z1=150,z2=175,fx=[('hit',.62,.6)],vo=[(V,15.2,16.47,.12)])
SC(2.05,('rom/3.mp4',5.2),'*الدور *الثالث','كله له',(.14,.5,1.05,1.3),tx='flip',tr='w',mv='none',z1=160,z2=170,fx=[('tap',.5,.4),('hit',1.05,.5)],vo=[(V,16.65,18.46,.12)])
# عربي + إنجليزي (29 ديسمبر): الإنجليزي تحت العربي، والختام بنطق «فندقك» المعتمد (mz/bk.wav)
_m=open('kit/batchMZ2.py').read();exec("T0=.12;BK=(2.18,4.73);import json;Y0=1180\n"+_m[_m.index('def FIT2'):_m.index('R_=lambda')]+_m[_m.index('def ENDEN'):_m.index('def SH(')])
EN_=['Where to eat in Jabal Omar',None,None,'Two entrances to the restaurants floor','Hyatt Regency','And Hilton Suites','Go up to the 4th floor','Get AlBaik','Or Al Tazaj','Find a table by the window','From here you can see the Haram','From the Conrad entrance, Gate 3','Go up to Al Romansiah','It has the whole 3rd floor']
EL=[];t_=0
for s_,x_ in zip(Q42,EN_):
    y_=FIT2(s_)
    if x_:
        e_=1.82 if t_==0 else t_+s_['d']-.02
        EL.append([x_,round(t_+.12,2),round(e_,2),1625 if t_==0 else (y_ or 1535),min(54,round(54*37/len(x_)))])
    t_+=s_['d']
n=len(Q42);MZ_+=[(V,18.74,19.95,n,.14),('mz/bk.wav',2.18,4.73,n,1.42)]
film('42',Q42,('احفظها','*لعمرتك'),cover=(10,1.3,'وين تتغدى','في جبل عمر؟',180,150,1120),blur=(13,),endd=4.35,endw=(.18,.75),mz=MZ_,v4=dict(open='none',txs=['none'],beats=[],fx=[[c[0],c[1],round(c[2]*.8,2)]+c[3:] for c in FX_]))
C=json.load(open('f42/conf.json'));C['rooms']=['cn_street']*len(C['rooms']);json.dump(C,open('f42/conf.json','w'),ensure_ascii=False)
ENDEN('42',EL,t_,C['D'],'Save it for your Umrah')
e=0
for v in sorted(C['vo'],key=lambda v:v[3]):
    if v[3]-e>.45 or v[3]<e-.02:print('⚠ فراغ/تداخل',round(v[3]-e,2),'عند',v[3])
    e=v[3]+v[2]-v[1]

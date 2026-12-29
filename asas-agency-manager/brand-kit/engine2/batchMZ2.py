import sys;sys.path.insert(0,'kit')
# نسخ مازن الثنائية (29 ديسمبر 2026): 125 128 147 بالنطق المصحح (mz4) وختام «ولحجز فندقكْ» الجديد، عربي وإنجليزي (en_NN.json). الصوت متصل كما سُجّل، وكل مشهد يبدأ مع جملته، وكل كلمة مع نطقها. ثم ختام البنك
_w=open('kit/batchW.py').read();exec(_w.split('# 125 أفشل طريقة')[0])
exec(_w[_w.index('# 128 نفس الغرفة'):_w.index('def NR(')])
T0=.12;BK=(2.18,4.73);import json;Y0=1180
def FIT2(s):
    'العربي أعلى قليلاً ليتسع للإنجليزي تحته. يرجع موضع الإنجليزي'
    if not s.get('l1'):return None
    if s.get('l2'):
        s['z1']=min(s['z1'],150);s['z2']=min(s['z2'],160);s['y']=Y0;return round(Y0+s['z1']*1.43+s['z2']*1.44)+(16 if s.get('tx')=='box' else 0)
    s['z1']=min(s['z1'],190);s['y']=1290;return round(1290+s['z1']*1.48)
R_=lambda n:f'rj/loc/{int(n):02d}.mp4'
def VZ(n,k,sc,end,ew,te,cover,blur=(),en=(),ende='',names=()):
    "sc: (بداية الجملة، دالة تأخذ المدة ووقت البداية). ew أوقات كلمات الختام، te نهاية كلام مازن"
    st=[0]+[round(s[0]+T0-.1,2) for s in sc[1:]];st.append(round(ew[0]+T0-.12,2));t=0;o=[];L=[]
    for i,(p,f) in enumerate(sc):
        d=round(st[i+1]-st[i],2);A=lambda *w,b=st[i]:tuple(round(x+T0-b,2) for x in w);s,q=f(d,A);s['d']=d;L.append(s)
        if s.get('src'):s['src']=(s['src'][0],s['src'][1],round(d+.53,2))
        o+=[[c[0],round(st[i]+c[1],2)]+list(c[2:]) for c in q]
    EN=[]
    for i,(x,s) in enumerate(zip(en,L)):
        y=FIT2(s);tx_,y=(x if isinstance(x,tuple) else (x,y));EN.append([tx_,round(st[i]+.12,2),round(st[i+1]-.02,2),y,min(54,round(54*37/max(1,max(map(len,tx_.split('<br>'))))))])
    e=st[-1];lag=round(te+T0-e+.35,2)
    film(n,L,end,cover=cover,blur=blur,endd=round(lag+BK[1]-BK[0]+.4,2),endw=[round(x+T0-e,2) for x in ew],mz=[(f'mz4/{n}.wav',0,te+.1,0,T0),('mz/bk.wav',*BK,len(L),lag)],v4=dict(open='none',txs=['none'],beats=[],fx=[[c[0],c[1],round((c[2] if len(c)>2 else .5)*.6,2)]+c[3:] for c in o]))
    ENDEN(n,EN,e,json.load(open(f'f{n}/conf.json'))['D'],ende,names)
def ENDEN(n,EN,e,D,ende,names=()):
    EN+=[[ende,round(e+.3,2),round(D-.05,2),985,46],['Message us to book your Makkah hotel',round(e+1.5,2),round(D-.05,2),1150,40],['Link in bio',round(e+2.5,2),round(D-.05,2),1492,38]]
    json.dump(dict(lines=EN,names=list(names),end=1),open(f'kit/en_{n}.json','w'),ensure_ascii=False,indent=0)
def SH(src,l1,l2,ts,tx,mv,tr,room,z1,z2=0,q=(),js=None,**k):
    def f(d,A):
        w=A(*ts);j=js(A) if js else ''
        return X(P(d,src,l1,l2,z1=z1,z2=z2 or 120,room=room,wt=list(w),tr=tr,js=j,**k),tx,mv=mv),[[a,w[i],v] for a,i,v in q]
    return f
CHP=lambda t,x,w:lambda A:f"chip(s,1066,'{t}',R({A(x)[0]}),99,{{w:{w},h:96,z:54,blue:1}});"
# 125
VZ('125',3,[
 (0,SH(('n7/raw/07.mp4',.6),'*أفشل *طريقة','تحجز فيها فندق مكة',(.0,.46,.94,1.46,1.72,2.06),'slam','punch','h','haram',150,108,[('hit',0,.7)])),
 (2.62,SH(('cn/raw/09.mp4',1),'تكلم الفندق','*مباشرة',(2.72,3.14,3.6),'side','push','p','cn_lobby',150,160,[('tog',0,.5),('hit',2,.6)])),
 (4.26,lambda d,A:(X(S(d,('n4/raw/19.mp4',.6,d+.53),js=DK()+WK(1210,280,'*ليش؟',A(4.4)[0]),room='dj_corr',tr='x',z=(1,1.0)),mv='pull'),[['boomdark',A(4.4)[0],.7]])),
 (5.1,SH(('n3/raw/03.mp4',.8),'يعرض لك','غرفه *هو *بس',(5.2,5.62,5.8,6.2,6.34),'box','push','u','dj_corr',150,150,[('tog',0,.5),('hit',3,.5)],js=CHP('وسعره غالي',6.75,560))),
 (7.85,SH(('n3/raw/12.mp4',.6),'وإذا *فل؟','ترجع من الصفر',(7.93,8.33,8.78,9.23,9.35),'drop','pull','p','dj_corr',150,135,[('boomtight',1,.7),('tap',4,.5)])),
 (9.81,SH((TW,3),'*ومواقع','*الحجز؟',(9.93,10.57),'slam','tilt','d','cn_street',150,160,[('hit',1,.6)])),
 (11.05,SH(('n9/raw/14.mp4',1.6),'سعرها','*غالي *بعد',(11.15,11.67,12.05),'box','push','w','dj_room',150,160,[('boomdark',1,.7)])),
 (12.31,SH((SU,1.2),'*والأفضل؟',None,(12.58,),'blur','push','i','haram',190,0,[('ris1',0,.35)])),
 (13.21,SH(('n9/raw/12.mp4',.6),'تحجز عن','*طريقنا',(13.31,13.81,13.93),'slam','dl','u','dj_room',150,160,[('hit',2,.7)])),
 (14.43,SH(('n4/raw/11.mp4',1),'أسعار *خاصة','من الفنادق',(14.53,15.13,15.59,15.73),'flip','push','w','cn_room',150,155,[('hit',1,.6)])),
 (16.33,SH((SK,7),'إحنا *أقل','من الفندق',(16.43,16.85,17.17,17.29),'slam','punch','x','cn_street',150,160,[('boombig',1,.8)])),
 (17.83,SH((TW,9),'وأقل من مواقع','الحجز *العالمية',(17.93,18.41,18.53,18.97,19.29),'slam','pull','x','cn_street',142,142,[('boomtight',0,.7),('hit',4,.7)]))],
 ('احجز معنا','*بسعر أقل'),(19.93,20.49,20.88,21.47),21.9,(0,1.8,'أفشل طريقة','تحجز فيها فندق مكة',175,104,1130),
 en=['The worst way to book a Makkah hotel','Calling the hotel directly',('Why?',1640),'You only get its own rooms, at a high price','Fully booked? You start all over','And the booking sites?','Also expensive','The best way?','Book through us','Special rates from the hotels','We cost less than the hotel','And less than global booking sites'],ende='Book with us for less')
# 128
def PR_(d,A):
    a,b,c=A(2.2,2.68,3.5)
    j=DK(620)+WK(960,130,'والسعر',a,'drop')+WK(1125,200,'*مختلف!',b,'slam')+WK(1395,170,'ليش؟',c,'slam')
    return X(S(d,('hc/raw/16.mp4',0,d+.53),js=j,room='hc_lobby',tr='u',z=(1,1.0)),mv='none'),[['hit',b,.7],['boomdark',c,.7]]
VZ('128',2,[
 (0,SH(('dl/raw/15.mp4',5),'نفس','*الغرفة',(0,.4),'side','push','h','dl_room',150,160,[('hit',1,.7)])),
 (1.06,SH(('n9/raw/12.mp4',3),'نفس','*الليلة',(1.12,1.52),'side','push','w','dj_room',150,160,[('hit',1,.7)])),
 (2.12,PR_),
 (4.02,SH(('cn/raw/09.mp4',2.5),'الفندق سعره','*غالي',(4.12,4.72,5.1),'box','push','x','cn_lobby',150,160,[('boomtight',2,.7)])),
 (5.72,SH(('n3/raw/03.mp4',4),'وإحنا عندنا أسعار *خاصة','من الفنادق',(5.78,6.06,6.38,6.78,7.16,7.3),'box','pull','w','dj_corr',96,150,[('hit',3,.6)])),
 (7.93,SH(('n9/raw/14.mp4',3),'عشان كذا','سعرنا *أوفر',(8.0,8.32,8.66,9.34),'slam','push','d','dj_room',150,160,[('boombig',3,.8)])),
 (9.98,SH(('n7/raw/07.mp4',1.6),'لا تدفع','قبل ما *تكلمنا',(10.05,10.26,10.7,10.97,11.08),'slam','push','f','haram',150,140,[('hit',1,.6)]))],
 ('احجز معنا','*بسعر أوفر'),(12.0,12.36,12.72,13.44),13.95,(1,.6,'نفس الغرفة','وسعر أوفر',180,180,1130),
 en=['The same room','The same night',('At a different price. Why?',1650),'The hotel charges more','We have special rates from the hotels','So our price is better','Talk to us before you pay'],ende='Book with us at a better price')
# 147
VZ('147',0,[
 (0,SH((R_(34),3.4),'مصلى *كبير','داخل الفندق',(0,.48,.94,1.4),'blur','push','h','dl_room',150,150,[('sub15',1,.5)])),
 (1.98,SH((R_(31),.3),'مصلى','*للرجال',(2.08,2.6),'rise','push','f','dl_room',150,160,[('tap',1,.5)])),
 (3.26,SH((R_(27),.3),'ومصلى','*للنساء',(3.36,3.96),'rise','pull','f','dl_room',150,160,[('tap',1,.5)])),
 (4.66,SH((R_(32),.4),'وجلسات','*واسعة',(4.76,5.54),'drop','push','i','dl_room',150,160,[('whlow',0,.4)])),
 (6.22,SH((R_(41),1.0),'فندق ريان *الجوار','13 دقيقة مشي للساحات',(6.32,6.86,7.24,7.8,8.32,9.28,9.66),'box','push','d','cn_street',112,100,[('boomcin',2,.6),('tap',3,.5)]))],
 ('أرسل لنا','*تاريخك'),(10.5,11.04,11.24),11.9,(0,1.2,'مصلى كبير','داخل الفندق',180,145,1130),blur=(1,2),
 en=['A large prayer room inside the hotel','For men','And for women','With spacious seating','Rayan Al Jiwar Hotel<br>13-minute walk to the Haram courtyards'],ende='Send us your dates',names=[['Rayan Al Jiwar Hotel',.2,10.3,628,'ريان الجوار']])

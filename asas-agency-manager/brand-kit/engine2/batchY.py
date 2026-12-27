import sys;sys.path.insert(0,'kit')
# 129 إلى 132: بصوت المالك من لقطاته المتفرقة، كل فيلم سؤال واحد وعدة فنادق. بلا ترتيب «الأفضل» وبلا سعر (27 ديسمبر 2026)
exec(open('kit/batchV.py').read().split('HK="""')[0]);import gen;gen.VX=json.load(open('voice/all.json'))
FIX={'ساعة':'سعة','ساحة':'سعة','مبارك':'بارك','مبارك،':'بارك،','كينك':'كينغ','ورقية':'ورقيّه','فوقه':'فوكو','دبلترية':'دبل تري','سرّة':'أسرّة','أسرسة':'أسرّة','القراند':'القراند','مؤتمرات':'المؤتمرات','مؤتمرات،':'المؤتمرات،','وإطلالت':'وإطلالات','شوف':'شوفوا'}
import subprocess as _sp,functools as _ft,numpy as _np
@_ft.lru_cache(None)
def _rms(k):
    x=_np.frombuffer(_sp.run(['ffmpeg','-v','error','-i',B+k,'-vn','-ac','1','-ar','16000','-af','highpass=f=120','-f','f32le','-'],capture_output=True).stdout,_np.float32);n=len(x)//160;return _np.sqrt((x[:n*160].reshape(n,160)**2).mean(1))
def soft(k,ps,room=.32):
    "نهاية طبيعية: تكمل ذيل الكلمة وصمتاً قصيراً بعدها ما لم يبدأ كلام جديد، وبداية تسبق الكلام قليلاً"
    if not os.path.exists(B+k):return ps
    r=_rms(k)
    if len(r)<20:return ps
    a,b=ps[0][0],ps[-1][1]
    th=max(_np.percentile(r[int(a*100):int(b*100)],80)*.16,_np.percentile(r,8)*1.6);i=int(b*100);m=min(len(r)-8,i+int(room*100)+12);j=i
    while j<m and r[j]>th:j+=1
    if j>=i+20:j=i # الكلام مستمر: لا تمديد
    e=j
    while e<m and e-j<int(room*100) and r[e]<=th*1.3:e+=1
    s=int(a*100);q=s
    while q>1 and s-q<14 and r[q-1]<=th:q-=1
    P=[list(p) for p in ps];P[0][0]=round(q/100,2);P[-1][1]=round(max(b,e/100-.02),2);return [tuple(p) for p in P]
LABEL=1 # 1: اسم المكان فقط إذا ما انذكر في الكلام
def VV(k,ps,name,room,tr,mv,num=None,js='',yy=1235,keep=''):
    "كلام متزامن: ps مقاطع الكلام المأخوذة، name اسم المكان على الشاشة"
    ps=soft(k,ps);vo=(k,ps[0][0],ps[-1][1]);PCS[vo]=ps
    j=f"chip(s,{yy},'{name}',R(.18),99,{{w:{max(420,len(name)*37+110)},h:108,z:60,blue:1}});"+js
    j=(f"chip(s,{yy},'{name}',R(.18),99,{{w:{max(420,len(name)*37+110)},h:108,z:60,blue:1}});" if LABEL else '')+keep
    return X(V_(vo,room=room,tr=tr,js=j),mv=mv)
def D(s):return s['d'] or tight(s['vo'])[1]+s['gap']
def G(n,sc,end,cover,blur=(),beats=()):
    "صوت المالك يبدأ الفيلم (ملاحظته 27 ديسمبر): لا مؤثر في أول 1.2 ثانية، وباقي المؤثرات أهدى"
    t=0;o=[];L=[]
    for s,q in sc:
        o+=[[c[0],round(t+c[1],2)]+list(c[2:]) for c in q];L.append(s);t+=D(s) if not s.get('_in') else s['d']
    if L[0]['vo']:o=[[c[0],c[1]]+([round(c[2]*.55,2)] if len(c)>2 else [.35])+c[3:] for c in o if c[1]>1.2]
    film(n,L,end,cover=cover,blur=blur,fix=FIX,v4=dict(open='none',txs=['none'],beats=list(beats),fx=o))
WK=lambda y,z,ws,k='slam':f"wordsK(s,{y},{z},{json.dumps(ws,ensure_ascii=False)}.map(w=>[w[0],R(w[1]),w[2]?B:undefined]),{{k:'{k}'}});"
DK=lambda a=850:f"{{const d=el(s,'t','left:0;top:{a}px;width:1080px;height:{1920-a}px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.72) 38%,rgba(10,18,48,.86))');s.prepend(d)}}"
def HKV(vo,shots,js,room,trs):
    "هوك: كلامه على عدة لقطات سريعة"
    PCS[vo]=[(vo[1],vo[2])];d=round((vo[2]-vo[1]+.06)/len(shots),2);o=[]
    for i,(f,a) in enumerate(shots):
        s=S(d,(f,a,round(d+.53,2)),room=room,tr=trs[i],js='',z=(1,1.0),vo=vo if i==0 else None)
        o.append(X(s,mv='push'))
    return o
FXT=lambda t,k:f"{{const w=el(FX,'t','inset:0');{k};an.push(t=>{{w.style.opacity=1-cl((t-{t})/.12)}})}}"
GR="const d=el(w,'t','left:0;top:900px;width:1080px;height:1020px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.74) 45%,rgba(10,18,48,.88))')"
# 129 أصغر غرفة
h=('n3/raw/15.mp4',1.02,4.2)
H=HKV(h,[('n3/raw/12.mp4',5),('hc/raw/05.mp4',2),('na/raw/10.mp4',9)],FXT(3.1,GR+";wordsK(w,1230,175,[['أصغر',.08,B],['غرفة',.35,B]],{k:'slam'});wordsK(w,1455,118,[['في',1.85],['3',2.0],['فنادق؟',2.15]],{k:'side'})"),'cn_room',['h','w','w'])
q=[[['sub15',.05,.4],['hit',.1,.8],['hit',.37,.6]],[['tap',.8,.5]],[]]
G('129',list(zip(H,q))+[
 (VV('n3/raw/15.mp4',[(5.5,8.5),(9.5,12.74)],'كونراد جبل عمر','cn_room','x','push',1),[['boomtight',.1,.7],['tog',.2,.5]]),
 (VV('hc/raw/03.mp4',[(8.0,11.3),(11.95,17.3)],'هيلتون المؤتمرات','hc_room','d','push',2),[['boomtight',.1,.7],['tog',.2,.5]]),
 (VV('na/raw/11.mp4',[(.34,4.12),(5.62,8.02),(9.65,12.62)],'دبل تري جبل عمر','dj_room','p','push',3),[['boomtight',.1,.7],['tog',.2,.5]]),
 (X(BOOK()),[])],('أي وحدة','*تختار؟'),(1,.6,'أصغر غرفة','في 3 فنادق بجبل عمر',185,104,1180))
# 130 أكبر وحدة
h=('hc/raw/09.mp4',.37,3.12)
H=HKV(h,[('n4/raw/12.mp4',26),('na/raw/13.mp4',13)],FXT(2.68,GR+";wordsK(w,1230,190,[['أكبر',.08,B],['جناح',.35,B]],{k:'blur'});wordsK(w,1465,140,[['عندهم؟',1.3]],{k:'drop'})"),'hc_suite',['h','i'])
G('130',[(H[0],[['boomcin',.12,.75]]),(H[1],[['whairy',0,.3]]),
 (VV('hc/raw/09.mp4',[(3.1,6.34),(7.68,11.32),(17.1,20.9)],'هيلتون المؤتمرات','hc_suite','x','push'),[['boommetal',.08,.7]]),
 (VV('n4/raw/06.mp4',[(8.68,11.75),(32.3,35.62),(67.2,70.0),(79.8,83.15)],'كونراد جبل عمر','cn_suite','i','pull'),[['boommetal',.12,.7]]),
 (VV('na/raw/17.mp4',[(.02,3.94),(5.3,6.42),(7.18,8.15),(10.9,13.12)],'دبل تري جبل عمر','dj_room','d','push'),[['boommetal',.12,.7]]),
 (X(BOOK()),[])],('كم *أنتم؟','نرشح لك الجناح'),(0,.9,'أكبر جناح','في 3 فنادق بجبل عمر',190,104,1180))
# 131 كم أنتم؟ رقم كبير لكل غرفة
Hx="{const w=el(FX,'t','inset:0');"+GR+";wordsK(w,1180,250,[['كم',.02],['أنتم؟',.22,B]],{k:'slam'});an.push(t=>{w.style.opacity=1-cl((t-1.0)/.12)})}"
def NM(k,ps,n,u,name,room,tr,mv,js=''):
    return (VV(k,ps,name,room,tr,mv,n,js=js+f"hd(s,560,84,[['{u}',R(.45)]],99);"),[['swup',0,.4],['hit',.12,.9],['keys',.5,.35]])
G('131',[
 NM('vo/raw/29.mp4',[(1.88,5.93),(13.55,15.6)],2,'شخصين','فوكو مكة','vo_room','u','push'),
 NM('dl/raw/27.mp4',[(3.88,7.28)],3,'أشخاص','دبل تري العزيزية','dl_room','u','push'),
 NM('dl/raw/24.mp4',[(2.2,5.7)],4,'أشخاص','دبل تري العزيزية','dl_room','u','pull'),
 NM('vo/raw/27.mp4',[(1.8,7.65),(9.95,15.02),(17.4,20.85)],7,'أشخاص','فوكو مكة','vo_room','u','push'),
 (X(BOOK()),[])],('أرسل لنا','*كم *شخص'),(3,2.5,'كم أنتم؟','غرفة لشخصين إلى 7',200,108,1180))
# 132 أي إطلالة؟
Hy="{const w=el(FX,'t','inset:0');"+GR.replace('900px','1000px')+";wordsK(w,1290,170,[['أي',.05],['إطلالة',.25,B]],{k:'rise'});wordsK(w,1510,150,[['تعجبك؟',.6]],{k:'rise'});an.push(t=>{w.style.opacity=1-cl((t-1.35)/.12)})}"
SH=lambda t0=.05:[['shut',t0,.6],['tog',.2,.4]]
G('132',[
 (VV('hc/raw/06.mp4',[(1.15,5.95)],'غرفة في هيلتون المؤتمرات','hc_room','k','push',1),SH()),
 (VV('n4/raw/16.mp4',[(.08,6.3)],'غرفة في كونراد','cn_room','w','pull',2),SH()),
 (VV('n8/raw/12.mp4',[(.18,6.8)],'دبل تري جبل عمر','dj_room','w','push',3),SH()),
 (VV('n9/raw/05.mp4',[(.95,5.5)],'ممرات دبل تري','dj_corr','g','push',4),SH()),
 (VV('n6/raw/08.mp4',[(3.2,6.92),(10.35,15.35)],'مطاعم سوق الخليل','mall2','w','push',5),SH()),
 (X(BOOK()),[])],('اكتب لنا','*رقمها'),(2,1.5,'أي إطلالة','تعجبك؟',195,190,1180))

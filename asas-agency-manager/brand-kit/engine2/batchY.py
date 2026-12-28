import sys;sys.path.insert(0,'kit')
# 129 إلى 132: بصوت المالك من لقطاته المتفرقة، كل فيلم سؤال واحد وعدة فنادق. بلا ترتيب «الأفضل» وبلا سعر (27 ديسمبر 2026)
exec(open('kit/batchV.py').read().split('HK="""')[0]);import gen;gen.VX=json.load(open('voice/all.json'))
FIX={'ماشاء':'ما شاء','ساعة':'سعة','ساحة':'سعة','مبارك':'بارك','مبارك،':'بارك،','كينك':'كينغ','ورقية':'ورقيّه','فوقه':'فوكو','دبلترية':'دبل تري','سرّة':'أسرّة','أسرسة':'أسرّة','القراند':'القراند','مؤتمرات':'المؤتمرات','مؤتمرات،':'المؤتمرات،','وإطلالت':'وإطلالات','شوف':'شوفوا'}
import subprocess as _sp,functools as _ft,numpy as _np
@_ft.lru_cache(None)
def _rms(k):
    x=_np.frombuffer(_sp.run(['ffmpeg','-v','error','-i',B+k,'-vn','-ac','1','-ar','16000','-af','highpass=f=120','-f','f32le','-'],capture_output=True).stdout,_np.float32);n=len(x)//160;return _np.sqrt((x[:n*160].reshape(n,160)**2).mean(1))
CAPEND={('hc/raw/09.mp4',12.55):12.6} # نهايات لا تُمدَّد لأن كلاماً جديداً يبدأ بعدها
def soft(k,ps,room=.32):
    "نهاية طبيعية: تكمل ذيل الكلمة وصمتاً قصيراً بعدها ما لم يبدأ كلام جديد، وبداية تسبق الكلام قليلاً"
    if not os.path.exists(B+k):return ps
    r=_rms(k)
    if len(r)<20:return ps
    if (k,ps[-1][1]) in CAPEND:return ps
    a,b=ps[0][0],ps[-1][1]
    th=max(_np.percentile(r[int(a*100):int(b*100)],80)*.16,_np.percentile(r,8)*1.6);i=int(b*100);m=min(len(r)-8,i+int(room*100)+12);j=i
    while j<m and r[j]>th:j+=1
    if j>=i+20:j=i # الكلام مستمر: لا تمديد
    e=j
    while e<m and e-j<int(room*100) and r[e]<=th*1.3:e+=1
    s=int(a*100);q=s
    if (k,a) in globals().get('CAPST',()):q=0;s=0 if False else s
    if q==0:q=s;th=-1
    while q>1 and s-q<14 and r[q-1]<=th:q-=1
    P=[list(p) for p in ps];P[0][0]=round(q/100,2);P[-1][1]=round(max(b,e/100-.02),2);return [tuple(p) for p in P]
LABEL=1 # 1: اسم المكان فقط إذا ما انذكر في الكلام
_LN=[None]
def NAMEP(name,num,yy):
    "اسم الفندق فوق بجانب الشعار (المالك، 28 ديسمبر: تحت كان يغطي الأسرّة). يدخل بحركة عند كل فندق جديد فقط"
    if num:w=max(420,len(name)*37+110);return f"chip(s,{yy},'{name}',R(.18),99,{{w:{w},h:108,z:60,blue:1}});"
    w=max(420,len(name)*35+110);a='.18' if _LN[0]!=name else '-1';_LN[0]=name
    return f"chip(s,196,'{name}',R({a}),99,{{w:{w},h:108,z:60,blue:1,dx:{round(298-w/2)}}});"
def VV(k,ps,name,room,tr,mv,num=None,js='',yy=1235,keep=''):
    "كلام متزامن: ps مقاطع الكلام المأخوذة، name اسم المكان على الشاشة"
    ps=soft(k,ps);vo=(k,ps[0][0],ps[-1][1]);PCS[vo]=ps
    j=(NAMEP(name,num,yy) if LABEL else '')+keep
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
gen.VX['n3/raw/15.mp4'][0]['w'][0]=['تخيل',1.56,2.1];CAPST={('n3/raw/15.mp4',1.56)} # يبدأ من كلمة «تخيل» نفسها: قبلها تكة ونفخة وواو منفصلة (المالك، 28 ديسمبر)
# 129 أصغر غرفة: كل فندق لقطة واحدة متصلة بجملته كاملة
def ONE(k,a,b,name,room,tr='f'):return (VV(k,[(a,b)],name,room,tr,'none'),[])
G('129',[ONE('n3/raw/15.mp4',1.56,14.1,'كونراد جبل عمر','cn_room','h'),ONE('hc/raw/03.mp4',8.0,17.3,'هيلتون المؤتمرات','hc_room'),ONE('na/raw/11.mp4',.34,9.55,'دبل تري جبل عمر','dj_room'),
 (X(BOOK()),[])],('أي وحدة','*تختار؟'),(0,3.75,'أصغر غرفة','في 3 فنادق بجبل عمر',185,104,1180))
# 130 أكبر جناح (المالك، 28 ديسمبر: «خلي الجناح كامل: الصالة والغرفة ودورة المياه والإطلالة»). جولة كاملة بكلامه وعلى لقطاته المتصلة، واسم الفندق فوق، والإنجليزي من en.py
def _w(k,old,new,a0=0):
    for q in gen.VX[k]:
        for w in q['w']:
            if w[0].strip('،.')==old and w[1]>=a0:w[0]=new;return
gen.VX['hc/raw/09.mp4'][0]['w'][0]=['تخيل',.99,1.26];CAPST|={('hc/raw/09.mp4',.99)}
_w('hc/raw/09.mp4','الحمام','الحرام',36);_w('hc/raw/09.mp4','اطلال','إطلالة',34);_w('hc/raw/09.mp4','مباشر','مباشرة',34);_w('hc/raw/09.mp4','واناقته','وأناقته،',28);_w('na/raw/16.mp4','وانتقل','ننتقل',15);_w('n4/raw/06.mp4','الله','الله،',54.8)
_w('n4/raw/06.mp4','الحرام','الحرم',20);_w('n4/raw/06.mp4','هنا','هنا',17)
for q in gen.VX['n4/raw/06.mp4']:
    for w in q['w']:
        if w[0]=='هنا' and w[1]==17.0:w[1]=18.05
        if w[0]=='على' and w[1]==55.18:w[1]=56.14
        if w[0]=='على' and w[1]==21.66:w[1]=22.0
gen.VX['na/raw/16.mp4'][0]['w']=[[w[0],5.33,w[2]] if w[1]==4.62 else w for w in gen.VX['na/raw/16.mp4'][0]['w']]
CAPEND[('n4/raw/06.mp4',69.95)]=69.95
for k_,t0,t1,nw in(('hc/raw/09.mp4',22.35,22.8,None),('n4/raw/06.mp4',67.19,67.45,None),('hc/raw/09.mp4',23.77,23.77,'الثانية،'),('n4/raw/06.mp4',31.1,31.3,None),('n4/raw/06.mp4',52.08,52.62,None),('n4/raw/06.mp4',53.56,53.56,'للغرفة،')):
    for q in gen.VX[k_]:
        for w in q['w']:
            if w[1]==t0:w[1]=t1;w[0]=nw or w[0]
H,C,DT='هيلتون المؤتمرات','كونراد جبل عمر','دبل تري جبل عمر'
def DUB(k,a,b,vf,vs,d,name,room,tr='f'): # صوت المالك من موضع على لقطة ثانية لنفس المكان (أجازه المالك 28 ديسمبر لتسلسل المكان)
    s=VV(k,[(a,b)],name,room,tr,'none');s['vis']=(vf,vs);s['d']=d;return (s,[])
CR='n4/raw/06.mp4'
# التسلسل كأن العميل يمشي: الصالة وركنها، طاولة الأكل والمطبخ، الشباك، نطلع من باب الصالة، دورة المياه، غرفة النوم. لا رجوع للصالة من بابها
G('130',[ONE('hc/raw/09.mp4',.99,20.9,H,'hc_suite','h'),ONE('hc/raw/09.mp4',22.75,31.4,H,'hc_suite'),ONE('hc/raw/09.mp4',33.75,39.2,H,'hc_suite'),
 ONE(CR,8.68,13.5,C,'cn_suite'),DUB(CR,67.4,69.95,CR,88.3,2.67,C,'cn_suite'),ONE(CR,78.9,86.75,C,'cn_suite'),ONE(CR,17.95,21.62,C,'cn_suite'),
 DUB(CR,29.15,31.1,CR,27.0,4.45,C,'cn_suite'),ONE(CR,45.4,48.5,C,'cn_suite'),ONE(CR,52.6,57.5,C,'cn_suite'),
 (X(S(2.3,(CR,60.0,2.83),js=NAMEP(C,None,0),room='cn_suite',tr='f',z=(1,1.0)),mv='none'),[]),
 ONE('na/raw/16.mp4',5.33,22.1,DT,'dj_room'),
 (X(BOOK()),[])],('كم *أنتم؟','نرشح لك الجناح'),(4,1.9,'أكبر جناح','في 3 فنادق بجبل عمر',190,104,1130))
# 131 كم أنتم؟ رقم كبير لكل غرفة
Hx="{const w=el(FX,'t','inset:0');"+GR+";wordsK(w,1180,250,[['كم',.02],['أنتم؟',.22,B]],{k:'slam'});an.push(t=>{w.style.opacity=1-cl((t-1.0)/.12)})}"
def NM(k,ps,n,u,name,room,tr,mv,js=''):
    return (VV(k,ps,name,room,tr,mv,n,js=js+f"hd(s,560,84,[['{u}',R(.45)]],99);"),[['swup',0,.4],['hit',.12,.9],['keys',.5,.35]])
G('131',[
 NM('vo/raw/29.mp4',[(1.88,5.93),(13.55,15.6)],2,'شخصين','فوكو مكة','vo_room','u','push'),
 NM('dl/raw/27.mp4',[(3.88,7.28)],3,'أشخاص','دبل تري العزيزية','dl_room','u','push'),
 NM('dl/raw/24.mp4',[(2.2,5.7)],4,'أشخاص','دبل تري العزيزية','dl_room','u','pull'),
 NM('vo/raw/27.mp4',[(1.8,20.85)],7,'أشخاص','فوكو مكة','vo_room','u','push'),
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

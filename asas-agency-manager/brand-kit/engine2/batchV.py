import sys;sys.path.insert(0,'kit');from gen import *;import json
# v4: كل فيلم بشخصية مختلفة (هوك صوتي، انتقالات، دخول كتابة، إيقاع). أصلها: دفعة الليل (26 ديسمبر 2026): تعليمات وباصات وفنادق. مسودات بلا صوت، تُوقَّت على مازن بعد «ولّد». المصادر في STATUS.md
N_=lambda n:"topS(s,R(-.2),99);bigN(s,170,'%s',R(.12),99,300,B)"%n
def P(d,src,l1,l2=None,n=None,wt=None,js='',**k):
    k.setdefault('at',.15);k.setdefault('tr','v' if n else 'h')
    if n:js=N_(n)+';'+js;k.setdefault('hits',[.12])
    a,b=k.get('z1',150),k.get('z2',128)
    if l2 and a+b>325:r=325/(a+b);k['z1']=round(a*r);k['z2']=round(b*r)
    s=S(d,(src[0],src[1],round(d+.53,2)),l1,l2,js=js,**k)
    if wt:s['wt']=wt
    return s
SRC=lambda t,a=.9:f"chip(s,1205,'{t}',R({a}),99,{{w:{max(420,len(t)*27+90)},h:88,z:46}})"
SR2=lambda t:f"el(s,'t','left:0;top:1560px;width:1080px;text-align:center;font-size:44px;font-weight:700;color:#CFE0FF','{t}')"
CH=lambda t,a=1.0,w=620,y=1215:f"chip(s,{y},'{t}',R({a}),99,{{w:{w},h:104,z:58,blue:1}})"
def X(s,tx=None,mv=None,y=None,**k):
    s['tx']=tx;s['mv']=mv
    if y:s['y']=y
    s.update(k);return s
def BIG(to,unit,note,lbl,t0=.3,d=1.0,z=None):
    e=t0+d;return f"""{{const d=el(s,'t','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(10,18,48,.15),rgba(10,18,48,.72) 45%,rgba(10,18,48,.8))');s.prepend(d)}}chip(s,640,'{lbl}',R(.1),99,{{w:{max(300,len(lbl)*42+90)},h:112,z:62,blue:1}});
{{const n=el(s,'t','left:0;top:790px;width:1080px;text-align:center;font-size:{z or (230 if to>9999 else 330)}px;font-weight:900;line-height:1.1;color:#fff;direction:ltr;text-shadow:0 10px 40px rgba(5,10,35,.7)','0');an.push(t=>{{const u=cl((t-R({t0}))/{d}),e=1-Math.pow(1-u,3);n.textContent=Math.round({to}*e).toLocaleString('en-US');n.style.opacity=t<R({t0})?0:1;n.style.transform='scale('+(t>R({e})?1+.22*Math.exp(-(t-R({e}))*8):1)+')'}})}}
wordsK(s,1190,130,[['{unit}',R({e}),B]],{{k:'slam'}});wordsK(s,1390,80,{json.dumps([[w,0] for w in note.split()],ensure_ascii=False)}.map((w,i)=>[w[0],R({e+.35})+i*.12]),{{k:'blur'}})"""
# مسار مزار: طريق متعرج تمشي عليه الكاميرا، نقطة لكل معلم
ST=[('برج الساعة',0),('متحف السيرة',0),('بئر طوى',0),('مسجد الجن',0),('الجمرات',0),('منى',0),('مزدلفة',0),('جبل الرحمة',1),('مسجد نمرة',0),('مسجد البيعة',1),('حي حراء الثقافي',1)]
def ROAD(D):
    n=len(ST);gap=520;X=lambda i:330 if i%2 else 750
    pts=[(X(i),i*gap) for i in range(n)];path='M%d -900'%pts[0][0]+''.join(' C%d %d %d %d %d %d'%((pts[i-1][0] if i else pts[0][0]),(pts[i-1][1] if i else -900)+gap//2,x,y-gap//2,x,y) for i,(x,y) in enumerate(pts))+' L%d %d'%(pts[-1][0],pts[-1][1]+900)
    H=n*gap+900
    pins=''.join(f'<div style="position:absolute;left:{x-(62 if k else 46)}px;top:{y-(62 if k else 46)}px;width:{124 if k else 92}px;height:{124 if k else 92}px;border-radius:50%;background:{"#2884FF" if k else "#fff"};border:12px solid {"#fff" if k else "#6FD0FF"};box-sizing:border-box"></div>' for (x,y),(_,k) in zip(pts,ST))
    lab=''.join(f'<div style="position:absolute;top:{y-(170 if k else 160)}px;{"left:430px" if x<540 else "right:430px"};width:590px;text-align:{"right" if x<540 else "left"};direction:rtl;font-size:{88 if len(nm)<12 else 70}px;font-weight:900;color:#fff;white-space:nowrap;line-height:1.25;text-shadow:0 6px 24px rgba(5,10,35,.8)">{nm}<br><span style="display:inline-block;margin-top:28px;line-height:1.3;font-size:52px;font-weight:800;color:{"#fff" if k else "#6FD0FF"};background:{"#2884FF" if k else "transparent"};border-radius:26px;padding:{"4px 30px 14px" if k else "0"}">{"ينزلك هنا" if k else "تمر عليه"}</span></div>' for (x,y),(nm,k) in zip(pts,ST))
    return f"""{{const d=el(s,'t','left:0;top:0;width:1080px;height:1920px;background:rgba(16,22,56,.84)');s.prepend(d);const o=el(s,'t','left:0;top:0;width:1080px;height:1920px;overflow:hidden;-webkit-mask-image:linear-gradient(transparent 350px,#000 500px)','<div style="position:absolute;left:0;top:0;width:1080px;height:{H}px"><svg width="1080" height="{H}" style="position:absolute;left:0;top:0;overflow:visible"><path d="{path}" fill="none" stroke="#33407F" stroke-width="66" stroke-linecap="round"/><path d="{path}" fill="none" stroke="#6FD0FF" stroke-width="8" stroke-dasharray="34 30"/></svg>{pins}{lab}</div>'),g=o.firstElementChild;an.push(t=>{{const u=cl((t-R(.1))/{D-.9}),e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2;const v=.25*e+.75*u;g.style.transform='translateY('+(960-{(n-1)*gap}*v)+'px)'}})}}"""
KB='real/px/40124009.mp4';TW='real/px/35189268.mp4';NT='nc/raw/50.mp4';SU='lib/px36503838.mp4'
HK="""hide(words(s,1250,180,[['كم',R(.1)],['غرفة',R(.32),B]]),R(1.42));hide(words(s,1470,140,[['في',R(.55)],['هالفندق؟',R(.72)]]),R(1.42));
{const n=el(s,'t','left:0;top:1190px;width:1080px;text-align:center;font-size:290px;font-weight:900;line-height:1.05;color:#6FD0FF;direction:ltr;text-shadow:0 10px 40px rgba(5,10,35,.7)','0');an.push(t=>{const u=cl((t-R(1.5))/1.35),e=1-Math.pow(1-u,3);n.textContent=Math.round(1386*e).toLocaleString('en-US');n.style.opacity=t<R(1.5)?0:1;const p=t>R(2.85)?1+.07*Math.exp(-(t-R(2.85))*9):1;n.style.transform='scale('+p+')'})}
chip(s,1690,'ورقان النور',R(2.0),99,{w:520,h:112,z:64,blue:1});words(s,1510,96,[['غرفة',R(1.7)],['وجناح',R(1.85)]]);{const d=el(s,'t','left:0;top:1000px;width:1080px;height:920px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.8) 40%,rgba(10,18,48,.92))');s.prepend(d)}"""
A0,A1=2.18,4.73
def T_(s,*wt):s['wt']=wt;return s
# 97 ورقان: صوت عدّاد مع الأرقام، بابان ينفتحان، سحبات خاطفة
film('97',[X(S(3.55,('wg/f/cl/intro.mp4',0,5.5),js=HK.replace('.07*Math.exp','.24*Math.exp'),hits=[],room='cn_street',z=(1,1.0)),mv='push'),
 X(T_(S(1.75,('w2/door.mp4',0,2.28),'اختر','*وحدة',z1=200,z2=220,room='dj_corr',tr='p',z=(1,1.0)),.1,.35),'slam'),
 X(T_(S(2.2,('w2/beds.mp4',0,2.73),'غرف لحد','*4 *أشخاص',z1=170,z2=190,room='dj_room',tr='x',z=(1,1.0)),.42,.7,.98,1.2),'box',mv='pull'),
 X(T_(S(2.2,('w2/suite.mp4',0,2.73),'وللعوائل','*غرفتين *نوم',z1=170,z2=175,room='dj_room',tr='w',z=(1,1.0)),.12,.75,1.3),'side',mv='dl'),
 X(T_(S(1.65,('w2/lobby.mp4',0,2.18),'*أكبر فندق','تابيستري',z1=170,z2=160,room='mall2',tr='d',z=(1,1.0)),.15,.45,.9),'drop'),
 X(T_(S(1.7,('w2/cafe.mp4',0,2.23),'من هيلتون','في *العالم',z1=170,z2=190,room='mall2',tr='f',z=(1,1.0)),.05,.15,.42,.6),'blur',mv='push'),
 X(T_(S(1.2,('w2/rest.mp4',0,1.73),'*مطعم ومقهى',z1=165,room='mall2',tr='u',z=(1,1.0)),.05,.2),'flip'),
 X(T_(S(1.3,('w2/kids.mp4',0,1.83),'ونادي *أطفال',z1=165,room='mall2',tr='u',z=(1,1.0)),.05,.2),'drop'),
 X(T_(S(1.95,('n7/raw/07.mp4',.3,2.48),'وباص *مجاني','إلى *الحرم',z1=165,z2=180,js="chip(s,1215,'المواعيد من استقبال الفندق',R(1.0),99,{w:640,h:84,z:44})",room='haram',tr='d'),.15,.55,.95,1.1),'box',mv='tilt')],
 ('أرسل لنا','*تاريخ وصولك'),cover=(0,.5,'ورقان النور','كم غرفة في هالفندق؟',180,124,1180),endd=5.0,endw=(.15,.4,.65,1.0),
 v4=dict(open='none',txs=['none'],fx=[['sub1',.1,.5],['ris2',1.5,.28],['count',1.5,1.35,.62,40],['boomcin',2.85,.75],['hit',2.86,.5],['keys',3.62,.4],['tap',11.9,.5],['whairy',17.55,.3],['tap',19.4,.5]],beats=[2.85]),
 mz=[('mz/18.wav',.0,1.31,0,.08),('mz/18.wav',1.53,3.37,0,1.48),('mz/18.wav',4.18,4.94,1,.15),('mz/18.wav',6.45,7.68,2,.4),('mz/18.wav',7.87,9.53,3,.12),('mz/18.wav',10.7,13.38,4,.12),('mz/18.wav',15.12,16.66,8,.12),('mz/18.wav',16.82,18.44,9,.12),('mz/18.wav',18.55,21.16,9,1.85)])
# 120 ثوب الكعبة: نبض قلب مع لقطات قريبة، ثم الميزان
film('120',[X(S(3.0,('w2/hk120.mp4',0,3.53),js="sc2(s,-1,99,1250);wordsK(s,1250,190,[['ثوب',R(.12)]],{k:'blur'});wordsK(s,1250,190,[['ثوب',-9,'transparent'],['الكعبة',R(.97),B]],{k:'blur'});wordsK(s,1500,190,[['كم',R(1.82)],['يزن؟',R(2.02),B]],{k:'slam'})".replace("wordsK(s,1250,190,[['ثوب',R(.12)]],{k:'blur'});wordsK(s,1250,190,[['ثوب',-9,'transparent'],['الكعبة',R(.97),B]],{k:'blur'})","wordsK(s,1250,180,[['ثوب',R(.12)],['الكعبة',R(.97),B]],{k:'blur'})"),room='haram',z=(1,1.0)),mv='push'),
 X(S(4.4,('real/px/35170561.mp4',.3,4.93),js=BIG(1410,'كيلو','كسوة هذي السنة 1448','الوزن',.35,1.7),room='haram',tr='f',z=(1,1.0)),mv='push'),
 X(P(2.6,('real/px/41070641.mp4',.2),'*47 *قطعة','من الحرير الأسود',z1=200,z2=125,room='haram'),'box',mv='tilt',tr='x'),
 X(P(2.9,('real/px/41070641.mp4',6.4),'*150 *صانع','اشتغلوا *11 *شهر',z1=180,z2=140,room='haram'),'slam',mv='pull',tr='w'),
 X(P(3.4,(KB,1),'وتتبدّل كل سنة','أول يوم من محرم',z1=130,z2=120,room='haram'),'blur',mv='push',tr='i')],
 ('كنت تدري؟','*أرسلها لأهلك'),cover=(0,.7,'ثوب الكعبة','كم يزن؟',190,190,1180),blur=(2,3),endd=3.4,
 v4=dict(open='none',txs=['none'],beats=[.1,.95,1.8,5.05,10.2],fx=[['heart',.1,1.],['heart',.95,1.],['heart',1.8,1.],['sub15',2.02,.5],['ris2',5.05,.3],['count',3.35,1.7,.6,36],['boommetal',5.05,.85],['hit',7.6,.5],['hit',10.2,.7],['boomtight',11.0,.4],['whairy',16.5,.3]]))
# 103 صلاة وحدة: لقطة مغبشة تنكشف، ثم آلة حاسبة
film('103',[X(P(2.7,(KB,.3),'صلاة *وحدة','بكم سنة؟',z1=185,z2=175,room='haram'),'slam',mv='none',wt=(.95,1.1,1.75,1.9)),
 X(S(4.2,('lib/px36503837.mp4',11.2,4.73),js=BIG(100000,'صلاة','وصلاتك فيه أفضل منها','المسجد الحرام',.35,1.4)+';'+SR2('رواه أحمد وابن ماجه'),room='haram',tr='u',z=(1,1.0)),mv='push'),
 X(P(2.0,('real/px/35170561.mp4',2),'÷ 5 صلوات','كل *يوم',z1=170,z2=190,room='haram'),'drop',tr='x',mv='pull'),
 X(S(4.6,('real/px/34683762.mp4',2,5.13),js=BIG(55,'سنة تقريباً','من صلواتك كلها','يعني',.3,2.2,330),room='haram',tr='d',z=(1,1.0)),mv='push'),
 X(P(3.4,(NT,6),'لا *تفوّت','ولا فرض',z1=175,z2=165,room='haram'),'blur',tr='f',mv='push')],
 ('أرسلها للي','*بيصلي في الحرم'),cover=(0,1.4,'صلاة وحدة','بـ55 سنة',200,190,1180),blur=(0,4),endd=3.2,
 v4=dict(open='none',txs=['none'],focus={'0':.9},beats=[.92,1.75,4.45,7.05,11.4],fx=[['ris1',.92,.5],['boomdark',.95,.85],['hit',1.75,.7],['count',3.05,1.4,.55,44],['boomcin',4.45,.7],['hit',7.05,.8],['clock',9.2,.5],['clock',9.6,.5,1],['clock',10.0,.5],['clock',10.5,.55,1],['ris2',11.4,.35],['boombig',11.4,.95]]))
# 100 مزار: ثلاث سحبات سريعة وباص يمر، والمحطات تدق وقت المرور
from road2 import ROAD2,ST2,times
RT,D_=times();A_=2.95
film('100',[X(S(.75,(SU,.4,1.28),js="{const w=el(FX,'t','inset:0');const d=el(w,'t','left:0;top:1080px;width:1080px;height:840px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.74) 45%,rgba(10,18,48,.88))');wordsK(w,1290,160,[['معالم',.1],['مكة',.3,B]],{k:'side'});wordsK(w,1510,160,[['بباص',.95],['واحد؟',1.7,B]],{k:'side'});an.push(t=>{w.style.opacity=1-cl((t-2.75)/.12)})}",room='haram'),mv='push'),
 X(S(.75,('lib/px35170537.mp4',9,1.28),room='cn_street',tr='w'),mv='push'),X(S(.7,(TW,1,1.23),room='cn_street',tr='w'),mv='push'),X(S(.75,('lib/px35189261.mp4',2,1.28),room='cn_street',tr='w'),mv='push'),
 X(S(D_,('w2/mzbg60.mp4',0,round(D_+.53,2)),js=ROAD2(),room='cn_street',tr='d',z=(1,1.0)),mv='none'),
 X(P(2.4,('lib/px35170537.mp4',12),'الجولة','*5 *ساعات',z1=170,z2=190,room='haram'),'flip',tr='u',mv='push'),
 X(P(3.0,('lib/px35189261.mp4',4),'*45 *ريال','للشخص',z1=210,z2=115,js=CH('أقل من 12 سنة مجاناً',1.3,740),room='haram'),'slam',tr='x',mv='pull'),
 X(P(2.8,(TW,9),'الحجز من','*تطبيق *مزار',z1=150,z2=170,room='cn_street'),'box',tr='w',mv='dr')],
 ('أرسلها للي','*أول مرة يزور مكة'),cover=(0,.5,'معالم مكة','بباص واحد',210,170,1180),endd=3.3,
 v4=dict(open='none',txs=['none'],beats=[0.02]+[round(A_+t,2) for t,x in zip(RT,ST2) if x[1]]+[round(A_+D_+2.55,2)],fx=[['boomtight',.03,.7],['bus',2.1,.75]]+[c for t,x in zip(RT,ST2) for c in ([['shut',round(A_+t,2),.75],['boomtight' if x[1] else 'hit',round(A_+t,2),.8 if x[1] else .7]])]+[['whlow',round(A_+t-.2,2),.32] for t in RT[1:]]+[['bus',round(A_+n-.8,2),.6 if x[1] else .5] for n,x in zip(RT[1:],ST2)]+[['bus',round(A_+D_+q,2),.3] for q in (.2,2.6)]+[['boomcin',round(A_+D_+2.55,2),.7],['tap',round(A_+D_+3.7,2),.6],['tap',round(A_+D_+6.6,2),.6]]))
# 123 آخر الممر: لقطة وحدة تتسارع، خطوات، سكتة، ثم الكشف
film('123',[X(S(6.4,('w2/hk123.mp4',0,6.93),js="sc2(s,-1,R(3.2),1290);{const q=[wordsK(s,1290,175,[['وش',R(.15)],['في',R(.4)],['آخر',R(.65),B]],{k:'blur'}),wordsK(s,1530,190,[['هالممر؟',R(1.05)]],{k:'slam'})];q.forEach(d=>an.push(t=>{d.style.opacity=1-cl((t-R(3.0))/.25)}));const z=wordsK(s,1430,170,[['قرّبنا..',R(4.7)]],{k:'blur'});an.push(t=>{z.style.opacity=1-cl((t-R(5.85))/.12)})}",room='dj_corr'),mv='none'),
 X(S(3.6,('n8/raw/10.mp4',45.6,4.13),js="sc2(s,R(.8),99,1430);wordsK(s,1430,260,[['شوف',R(1.1),B]],{k:'blur'})",room='dj_corr',tr='x'),mv='pull'),
 X(P(3.2,('n8/raw/10.mp4',56),'دبل تري *جبل *عمر','الممر لكل النزلاء',z1=125,z2=120,room='dj_corr'),'box',tr='f',mv='push')],
 ('أرسلها للي','*يحب الإطلالات'),cover=(0,1.4,'وش في آخر','هالممر؟',200,220,1180),endd=3.2,
 v4=dict(open='none',txs=['none'],beats=[6.4],fx=[['whairy',.3,.3]]+[['step',round(t,2),.62,1 if i%2 else -1] for i,t in enumerate(__import__('itertools').accumulate([.35]+[max(.17,.56-.022*j) for j in range(17)])) if t<5.75]+[['ris2',5.95,.55],['boombig',6.42,1.],['whlong',6.5,.4],['whairy',13.3,.3]]))

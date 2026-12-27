import sys;sys.path.insert(0,'kit')
# 125 إلى 128: فكرة «أفشل طريقة لحجز فنادق مكة» (طلب المالك 27 ديسمبر 2026). كل فيلم يبرر ليش بسبب عام صحيح، بلا سعر وبلا اسم منافس
exec(open('kit/batchV.py').read().split('HK="""')[0])
SK='real/px/35019531.mp4';C1='#CFE0FF'
def F(n,sc,end,cover,fx=(),beats=(),endd=3.3,blur=()):
    "sc: (مشهد، مؤثرات بتوقيت المشهد)"
    t=0;o=list(fx);L=[]
    for s,q in sc:
        o+=[[c[0],round(t+c[1],2)]+list(c[2:]) for c in q];L.append(s);t+=s['d']
    film(n,L,end,cover=cover,blur=blur,endd=endd,v4=dict(open='none',txs=['none'],beats=[round(sum(x[0]['d'] for x in sc[:i])+b,2) for i,b in beats],fx=o))
DK=lambda a=850:f"{{const d=el(s,'t','left:0;top:{a}px;width:1080px;height:{1920-a}px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.72) 38%,rgba(10,18,48,.86))');s.prepend(d)}}"
def ws(t,a,st=.14):return '['+','.join(f"['{w.strip('*')}',R({a+i*st:.2f}){',B' if w[0]=='*' else ''}]" for i,w in enumerate(t.split()))+']'
WK=lambda y,z,t,a,k='slam',st=.14:f"wordsK(s,{y},{z},{ws(t,a,st)},{{k:'{k}'}});"
# 125 أفشل طريقة: كلام مباشر على ساحة الحرم، ضربات معدن وأبواب
F('125',[(X(P(3.3,('n7/raw/07.mp4',.6),'*أفشل *طريقة','تحجز فيها فندق مكة',z1=195,z2=108,room='haram',wt=(.1,.38,1.0,1.2,1.4,1.6)),'slam',mv='punch'),[['boommetal',.12,.9],['hit',.4,.75],['tap',1.05,.4],['tap',1.42,.4]]),
 (X(P(2.3,('cn/raw/09.mp4',1),'تكلم الفندق','*مباشرة',z1=150,z2=200,room='cn_lobby',wt=(.15,.35,.9)),'side',tr='p',mv='push'),[['keys',.2,.45],['hit',.92,.7]]),
 (X(S(1.5,('n4/raw/19.mp4',.6,2.03),js=DK()+WK(1330,330,'*ليش؟',.18),room='dj_corr',tr='x',z=(1,1.0)),mv='pull'),[['boomdark',.2,.8]]),
 (X(P(3.2,('n3/raw/03.mp4',.8),'يعرض لك','غرفه *هو *بس',z1=165,z2=165,room='dj_corr',js=CH('ما بيقارن لك مع غيره',1.5,760)),'box',tr='u',mv='push'),[['tog',.25,.5],['hit',1.0,.55],['tap',1.52,.5]]),
 (X(P(3.0,('n3/raw/12.mp4',.6),'وإذا *فل؟','ترجع من الصفر',z1=190,z2=135,room='dj_corr',wt=(.12,.4,1.35,1.55,1.75)),'drop',tr='p',mv='pull'),[['boomtight',.42,.8],['sw2',1.4,.5],['tap',1.78,.5]]),
 (X(P(3.3,(SK,2),'وما بيقول لك','اللي جنبه *أنسب *لك',z1=145,z2=112,room='cn_street',wt=(.15,.4,.6,1.4,1.6,1.8,2.0)),'blur',tr='f',mv='push'),[['whairy',.1,.35],['hit',1.82,.55]]),
 (X(P(1.8,(TW,3),'*ومواقع','*الحجز؟',z1=190,z2=200,room='cn_street',wt=(.1,.38)),'slam',tr='d',mv='tilt'),[['boomtight',.12,.75],['hit',.4,.6]]),
 (X(P(3.3,('n9/raw/14.mp4',1.6),'تعطيك صور','وتختار *لحالك',z1=160,z2=150,room='dj_room',js=CH('وما تدري وش يناسبك',1.7,740)),'side',tr='w',mv='push'),[['shut',.2,.6],['shut',.42,.5],['tap',1.72,.5]]),
 (X(P(1.5,(SU,1.2),'*والصح؟',z1=250,room='haram',wt=(.15,)),'blur',tr='i',mv='push'),[['ris1',.15,.4],['boomcin',.18,.7]]),
 (X(P(3.3,('n9/raw/12.mp4',.6),'قول لنا وضعك','*ونقارن *لك',z1=140,z2=180,room='dj_room',js=CH('ميزانيتك، ومين معك، وكم ليلة',1.5,880)),'flip',tr='u',mv='dl'),[['tap',.2,.5],['tap',.5,.5],['hit',1.0,.6]])],
 ('أرسلها للي','*بيحجز هالأيام'),(0,1.8,'أفشل طريقة','تحجز فيها فندق مكة',180,108,1180),fx=[['whlow', 14.7, 0.5], ['whairy', 15.9, 0.4]],beats=[(0,.12),(2,.2),(4,.42),(8,.2)])
# 126 الأسئلة اللي ما سألك عنها موقع الحجز: سؤال ثم ليش
def Q(i,d,src,q,why,w2='',tr='w',mv='push',room='dj_room',z=132,**k):
    j=DK(700)+f"chip(s,930,'سؤال {i}',R(.08),99,{{w:330,h:100,z:58,blue:1}});"+WK(1075,z,q,.25,'side')+f"chip(s,1330,'ليش يهم؟',R(1.45),99,{{w:350,h:84,z:48}});"+WK(1435,84,why,1.7,'rise',.1)+(WK(1550,84,w2,2.2,'rise',.1) if w2 else '')
    return (X(S(d,(src[0],src[1],round(d+.53,2)),js=j,room=room,tr=tr,z=(1,1.0),**k),mv=mv),[['blip',.08,.4],['hit',.28,.55],['tog',1.47,.6],['tick',1.75,.4],['tick',1.95,.4],['tick',2.25,.4]])
F('126',[(X(P(3.0,('n3/raw/12.mp4',4.6),'موقع الحجز','ما سألك *هالأسئلة',z1=165,z2=122,room='dj_room',wt=(.1,.35,1.0,1.15,1.4)),'box',mv='push'),[['tick',.1,.6],['tick',.35,.6],['sub1',1.02,.5],['boomtight',1.42,.7]]),
 Q(1,4.3,('n7/raw/19.mp4',.6),'معك *كبير *سن؟','فيه فندق قريب','وطريقه *طلعة',room='haram',tr='w',mv='push'),
 Q(2,4.3,('dl/raw/15.mp4',.8),'معك *أطفال؟','فيه غرفتين','*بمدخل *واحد',tr='u',mv='pull'),
 Q(3,4.5,('lib/px35170537.mp4',8.2),'بتمشي ولا *باص؟','المسافة المكتوبة','مو دايم *مسافة *المشي',tr='g',mv='dr',room='cn_street',z=120),
 Q(4,4.3,('hc/raw/09.mp4',35),'تبغى *إطلالة؟','اسأل: *كاملة','ولا *جزئية؟',tr='i',mv='none'),
 (X(P(2.9,('hc/raw/16.mp4',.05),'إحنا *نسألك','وبعدها نرشح لك',z1=170,z2=122,room='hc_lobby',wt=(.12,.4,1.1,1.35,1.55)),'drop',tr='d',mv='push'),[['hit',.42,.7],['tap',1.12,.5],['tap',1.56,.5]]),
 (X(P(2.5,('na/raw/05.mp4',6.5),'والقرار','في الأخير *لك',z1=170,z2=150,room='dj_room'),'blur',tr='f',mv='pull'),[['whairy',.1,.3],['boomcin',1.1,.6]])],
 ('جاوبنا عليها','*ونرشح لك'),(0,1.9,'موقع الحجز','ما سألك هالأسئلة',165,120,1180),fx=[['whairy', 6.75, 0.4], ['whlow', 12.8, 0.45], ['bus', 14.2, 0.5], ['whairy', 15.4, 0.35]],beats=[(0,1.42),(1,.28),(2,.28),(3,.28),(4,.28),(5,.42)])
# 127 ثلاث طرق: صح وغلط لكل طريقة. الفندق شخص بلا مقارنة، والموقع مقارنة بلا شخص، والوكالة الاثنين
IC={1:'<path d="M20 45L38 63L70 27" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',0:'<path d="M27 27L63 63M63 27L27 63" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/>'}
def RW(y,t,ok,a):
    return f"""{{const d=el(s,'t','left:90px;top:{y}px;width:900px;height:150px;display:flex;direction:rtl;align-items:center;gap:30px;box-sizing:border-box;padding:0 26px;border-radius:44px;background:#fff;box-shadow:0 18px 50px rgba(5,10,35,.45)','<svg width="100" height="100" viewBox="0 0 90 90" style="flex:none"><circle cx="45" cy="45" r="44" fill="{'#2884FF' if ok else '#1F2449'}"/>{IC[ok]}</svg><span style="font-size:66px;font-weight:900;color:#1F2449;line-height:1.3;white-space:nowrap;padding-bottom:10px">{t}</span>');an.push(t=>{{const u=t-R({a}),m=cl(u/.2);d.style.opacity=u<0?0:cl(u/.07);d.style.transform='translateX('+(u<0?300:300*Math.pow(1-m,3))+'px) scale('+(1+(u>.2?.05*Math.exp(-(u-.2)*10)*Math.cos((u-.2)*40):0))+')'}})}}"""
def WY(i,d,src,t,z,r1,r2,tr,mv,room):
    j=DK(620)+f"chip(s,880,'الطريقة {i}',R(.05),99,{{w:420,h:104,z:60,blue:1}});"+WK(1020,z,t,.25,'flip')+RW(1270,r1[0],r1[1],1.15)+RW(1450,r2[0],r2[1],2.15)
    f=lambda ok,a:['tap',a,.7] if ok else ['boomtight',a,.7]
    return (X(S(d,(src[0],src[1],round(d+.53,2)),js=j,room=room,tr=tr,z=(1,1.0)),mv=mv),[['swup',.1,.4],['hit',.3,.5],['sw2',1.1,.5],f(r1[1],1.3),['sw2',2.1,.5],f(r2[1],2.3)])
F('127',[(X(P(3.1,(SK,8),'*3 *طرق','تحجز فيها فندق مكة',z1=230,z2=108,room='cn_street',wt=(.1,.35,1.0,1.2,1.4,1.6)),'slam',mv='punch'),[['sub15',.1,.6],['hit',.12,.8],['hit',.37,.8],['tap',1.0,.4],['tap',1.6,.4]]),
 WY(1,4.4,('n4/raw/11.mp4',.6),'الفندق *مباشرة',132,('فيه شخص تكلمه',1),('ما يعرض إلا غرفه',0),'v','push','cn_room'),
 WY(2,4.4,('dl/raw/15.mp4',5),'موقع *الحجز',150,('فنادق كثيرة',1),('ما يعرف وضعك',0),'v','pull','dj_room'),
 WY(3,4.6,('na/raw/13.mp4',11.5),'*وكالة تعرف مكة',122,('شخص تكلمه',1),('ويقارن لك الفنادق',1),'x','push','dj_room'),
 (X(P(3.0,('n8/raw/11.mp4',.3),'الاثنين','*مع *بعض',z1=190,z2=210,room='dj_corr',wt=(.12,.8,1.05)),'box',tr='d',mv='pull'),[['boomcin',.82,.8],['tap',1.07,.5]]),
 (X(P(3.0,('n7/raw/07.mp4',1.8),'*اسألنا','قبل ما تدفع',z1=220,z2=150,room='haram',wt=(.12,.8,1.0,1.2)),'drop',tr='u',mv='push'),[['hit',.14,.8],['tick',.8,.5],['tick',1.0,.5],['tick',1.2,.5]])],
 ('إنت كيف تحجز؟','*اكتب لنا'),(0,1.9,'3 طرق','تحجز فيها فندق مكة',230,108,1150),fx=[['whairy', 2.45, 0.4]],beats=[(0,.12),(1,1.3),(2,1.3),(3,1.3),(3,2.3),(4,.82)])
# 128 نفس الغرفة والسعر مختلف: عدّاد يلف ثم علامة استفهام
RL=DK(620)+WK(990,150,'والسعر؟',.1,'drop')+"""{const n=el(s,'t','left:0;top:1200px;width:1080px;text-align:center;font-size:300px;font-weight:900;line-height:1.1;color:#fff;direction:ltr;text-shadow:0 10px 40px rgba(5,10,35,.7)','');an.push(t=>{const u=t-R(.55);if(u<0){n.style.opacity=0;return}n.style.opacity=1;const e=u>1.45,k=Math.floor(u*22);n.innerHTML=e?'<span style="color:#6FD0FF">? ? ?</span>':[0,1,2].map(i=>'<span style="display:inline-block;width:.62em">'+((k*(3+i*2)+i*4)%10)+'</span>').join('');n.style.transform='scale('+(e?1+.25*Math.exp(-(u-1.45)*9):1)+') translateY('+(e?0:(u*22%1-.5)*26)+'px)'})};"""+WK(1550,120,'*مختلف',2.05,'slam')
def NR(i,d,src,l1,l2,z1,z2,**k):return P(d,src,l1,l2,n=i,z1=z1,z2=z2,**k)
F('128',[(X(P(1.35,('dl/raw/15.mp4',5),'نفس','*الغرفة',z1=190,z2=230,room='dl_room',wt=(.05,.25)),'side',mv='push'),[['slr',.06,.7],['hit',.26,.7]]),
 (X(P(1.35,('n9/raw/12.mp4',3),'نفس','*الليلة',z1=190,z2=230,room='dj_room',wt=(.05,.25)),'side',tr='w',mv='push'),[['hit',.26,.7]]),
 (X(S(3.0,('hc/raw/16.mp4',0,3.53),js=RL,room='hc_lobby',tr='u',z=(1,1.0)),mv='none'),[['count',.55,1.45,.6,40],['boomdark',2.02,.85]]),
 (X(S(1.4,('n8/raw/11.mp4',.4,1.93),js=DK()+WK(1330,330,'*ليش؟',.15),room='dj_corr',tr='x',z=(1,1.0)),mv='pull'),[['ris1',.1,.4],['boomtight',.17,.8]]),
 (X(NR(1,3.1,('cn/raw/09.mp4',2.5),'الفندق له سعر','*معلن للكل',145,155,room='cn_lobby',tr='s'),'box',mv='push'),[['tog',.12,.6],['hit',1.1,.5]]),
 (X(NR(2,3.5,('n3/raw/03.mp4',4),'وبعض الوكالات','لها سعر *خاص',140,150,room='dj_corr',tr='s',js=CH('باتفاق مع الفندق',1.8,620)),'box',mv='pull'),[['tog',.12,.6],['hit',1.35,.6],['keys',1.85,.4]]),
 (X(NR(3,3.0,(TW,5),'والسعر *يتغير','حسب الموسم',150,150,room='cn_street',tr='s'),'box',mv='tilt'),[['tog',.12,.6],['whlow',.8,.4]]),
 (X(P(3.3,('n9/raw/14.mp4',3),'مو دايم أرخص','بس دايم *قارن',z1=135,z2=160,room='dj_room',wt=(.12,.3,.5,1.35,1.55,1.8)),'blur',tr='f',mv='push'),[['whairy',.1,.3],['boomcin',1.82,.7]]),
 (X(P(3.4,('n7/raw/07.mp4',1.6),'*صوّر *السعر','اللي طلع لك',z1=165,z2=150,room='haram',js=CH('وأرسله لنا نقارن لك',1.7,760)),'slam',tr='k',mv='none'),[['shut',.3,.9],['shut',.62,.5],['tap',1.72,.6]])],
 ('أرسل لنا','*السعر اللي عندك'),(1,.7,'نفس الغرفة','وسعر مختلف؟',185,160,1180),fx=[['whairy', 15.4, 0.45], ['whlow', 16.0, 0.4]],beats=[(0,.26),(1,.26),(2,2.02),(3,.17),(7,1.82)])

import sys;sys.path.insert(0,'kit');from gen import *;import json
# دفعة الليل (26 ديسمبر 2026): تعليمات وباصات وفنادق. مسودات بلا صوت، تُوقَّت على مازن بعد «ولّد». المصادر في STATUS.md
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
# رقم كبير يعدّ، تحته سطر
def BIG(to,unit,note,lbl):
    return f"""{{const d=el(s,'t','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(10,18,48,.15),rgba(10,18,48,.72) 45%,rgba(10,18,48,.8))');s.prepend(d)}}chip(s,640,'{lbl}',R(.1),99,{{w:680,h:112,z:62,blue:1}});
{{const n=el(s,'t','left:0;top:790px;width:1080px;text-align:center;font-size:{230 if to>9999 else 330}px;font-weight:900;line-height:1.1;color:#fff;direction:ltr;text-shadow:0 10px 40px rgba(5,10,35,.7)','0');an.push(t=>{{const u=cl((t-R(.3))/1.0),e=1-Math.pow(1-u,3);n.textContent=Math.round({to}*e).toLocaleString('en-US');n.style.opacity=t<R(.3)?0:1;n.style.transform='scale('+(t>R(1.3)?1+.08*Math.exp(-(t-R(1.3))*9):1)+')'}})}}
words(s,1190,130,[['{unit}',R(1.3),B]]);words(s,1390,80,{json.dumps([[w,0] for w in note.split()],ensure_ascii=False)}.map((w,i)=>[w[0],R(1.5)+i*.12]))"""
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
# 100 مزار (لوحة الموقف بتصوير المالك + mzarapp.com)
film('100',[P(2.9,(SU,.3),'تبغى تشوف','*معالم *مكة؟',z1=165,z2=165,room='haram',z=(1,1.03)),
 P(2.4,('lib/px35170537.mp4',9),'باص *واحد','يلف بك عليها',z1=190,z2=145,room='cn_street',tr='z'),
 S(9.6,(TW,1,10.13),js=ROAD(9.6),hits=[.1],room='cn_street',tr='z',z=(1,1.0)),
 P(2.9,(SU,6.5),'الجولة','*5 *ساعات',z1=170,z2=210,room='haram',tr='z'),
 P(3.3,('lib/px35189261.mp4',2),'*45 *ريال','للشخص',z1=230,z2=130,js=CH('أقل من 12 سنة مجاناً',1.0,740),room='haram',tr='h'),
 P(3.4,(TW,9),'الانطلاق من','*فيرمونت *وأنجم',z1=140,z2=140,js=CH('الحجز من تطبيق مزار',1.0,720),room='cn_street',tr='h')],
 ('أرسلها للي','*أول مرة يزور مكة'),cover=(0,1.5,'معالم مكة','بباص واحد',210,170,1180))
# 101 باص بـ4 ريالات
film('101',[P(2.9,('nc/raw/32.mp4',4.2),'للحرم بـ','*4 *ريالات؟',z1=170,z2=210,room='haram'),
 P(2.4,('nc/raw/11.mp4',2.0),'اسمها','*حافلات *مكة',z1=165,z2=180,room='cn_street',tr='z'),
 P(2.8,('nc/tk2.mp4',0),'اشتر *التذكرة','من الشباك أو التطبيق',z1=150,z2=110,room='haram',z=(1,1.0)),
 P(2.6,('nc/raw/32.mp4',.4),'اركب','من *مسجد *التنعيم',z1=220,z2=130,room='haram'),
 P(2.7,('nc/raw/11.mp4',1.8),'انزل في','موقف *جرول',z1=180,z2=170,room='cn_street'),
 P(2.7,('n7/raw/03.mp4',3.2),'وكمّل *مشي','للحرم',z1=165,z2=200,room='haram',tr='z')],
 ('احفظها','*لعمرتك الجاية'),cover=(0,1.6,'للحرم بكم؟','4 ريالات بس',190,170,1180),blur=(0,3))
# 102 أمانات الحرم (عكاظ 15 مارس 2026 و pep.gov.sa)
SA=SR2('المصدر: هيئة العناية بشؤون الحرمين')
film('102',[P(2.9,('n7/raw/07.mp4',.3),'معك *شنطة','ورايح الحرم؟',z1=190,z2=145,room='haram'),
 P(2.6,('n7/raw/11.mp4',2.9) if 0 else ('n7/raw/03.mp4',3.3),'حطها في','*الأمانات *مجاناً',z1=170,z2=150,room='haram',tr='z'),
 S(3.5,(NT,1,4.03),js=BIG(4,'ساعات','مجاناً، وطول اليوم','أقصى مدة')+';'+SA,hits=[.1,1.3],room='haram',tr='z',z=(1,1.0)),
 P(2.6,('n7/raw/02.mp4',.02),'الساحة *الغربية','خلف دورات المياه 6',n='1',z1=130,z2=108,room='haram'),
 P(2.8,('n7/raw/14.mp4',0),'شارع *أجياد','جنب دورات المياه 1',n='2',z1=150,z2=108,room='haram'),
 P(2.6,('n7/raw/17.mp4',0),'الساحة *الشرقية','جنب مكتبة مكة',n='3',z1=130,z2=130,room='haram'),
 P(2.8,('n7/raw/19.mp4',3.6),'التوسعة *الثالثة','مبنى الخدمات',n='4',z1=135,z2=130,room='haram')],
 ('أرسلها للي','*جاي بشنطته'),cover=(0,1.2,'شنطتك معك؟','الحرم يحفظها مجاناً',170,118,1180),blur=(3,))
# 103 صلاة وحدة
film('103',[P(3.0,(KB,.3),'صلاة *وحدة','بكم سنة؟',z1=200,z2=190,room='haram'),
 S(4.0,('lib/px36503837.mp4',11.5,4.53),js=BIG(100000,'صلاة','وصلاتك فيه أفضل منها','المسجد الحرام')+';'+SR2('رواه أحمد وابن ماجه'),hits=[.1,1.3],room='haram',tr='z',z=(1,1.0)),
 P(2.6,('real/px/35170561.mp4',2),'قسّمها على','*5 *صلوات',z1=160,z2=180,room='haram',tr='h'),
 S(3.9,('real/px/34683762.mp4',2,4.43),js=BIG(55,'سنة تقريباً','من صلواتك كلها','يعني'),hits=[.1,1.3],room='haram',tr='z',z=(1,1.0)),
 P(3.0,(NT,6),'لا *تفوّت','ولا فرض',z1=200,z2=190,room='haram',tr='h')],
 ('أرسلها للي','*بيصلي في الحرم'),cover=(0,1.4,'صلاة وحدة','بـ55 سنة',200,190,1180),blur=(0,4))
# 104 قباء (ابن ماجه 1412)
film('104',[P(3.0,('md/35940331.mp4',.2),'أجر *عمرة','وأنت في المدينة؟',z1=200,z2=130,room='haram'),
 P(2.8,('n9/raw/10.mp4',.1),'*توضأ','في سكنك',n='1',z1=220,z2=170,room='dj_corr'),
 P(2.9,('md/34918477.mp4',.3),'روح','*مسجد *قباء',n='2',z1=210,z2=170,room='haram'),
 P(2.7,('md/34918477.mp4',4),'وصلِّ','*فيه',n='3',z1=190,z2=190,room='haram'),
 P(4.4,('md/34918477.mp4',8.1),'«كان له','*كأجر *عمرة»',z1=190,z2=170,js=SRC('رواه ابن ماجه'),room='haram',tr='z')],
 ('أرسلها للي','*رايح المدينة'),cover=(0,1.4,'أجر عمرة','وأنت في المدينة',200,140,1180))
# 105 دعوة وحدة
film('105',[P(3.0,('real/px/35170561.mp4',1.5),'وقفت قدام','*الكعبة',z1=170,z2=240,room='haram',z=(1,1.06)),
 P(2.8,(KB,2.5),'وعندك','*دعوة *وحدة',z1=190,z2=190,room='haram',tr='z'),
 P(3.2,(NT,11),'وش *بتقول؟',z1=200,room='haram',tr='z',z=(1.02,1.12))],
 ('اكتبها هنا','*يمكن أحد يقول آمين'),cover=(0,1.4,'دعوة وحدة','وش بتقول؟',200,190,1180),blur=(0,1,2))
# 106 أي فندق يناسبك؟
film('106',[P(2.8,('lib/px35189267.mp4',2),'أي فندق','*يناسبك؟',z1=190,z2=210,room='cn_street'),
 P(3.0,('vo/raw/26.mp4',21.3),'عائلة كبيرة؟','*فوكو، *7 *أسرّة',z1=140,z2=160,room='dl_room',tr='z'),
 P(3.0,('cn/raw/04.mp4',3.6),'أقرب للساحات؟','*كونراد',z1=130,z2=220,js=CH('3 دقايق و40 ثانية',1.0,660),room='cn_street',tr='v'),
 P(2.9,('w2/fac.mp4',0),'سعر اقتصادي؟','*ورقان *النور',z1=135,z2=170,js=CH('باصات مجانية للحرم',1.0,680),room='cn_street',tr='v',z=(1,1.0)),
 P(3.0,('hc/raw/15.mp4',.5),'تبغى صالة؟','*هيلتون *المؤتمرات',z1=150,z2=128,room='hc_win',tr='v'),
 P(3.2,('n8/raw/10.mp4',56),'ممر على *الساحات؟','دبل تري جبل عمر',z1=130,z2=122,room='dj_corr',tr='v')],
 ('أرسل لنا','*عددكم وتاريخكم'),cover=(0,1.6,'أي فندق','يناسبك؟',220,200,1180))
# 107 جايب عيالك؟
film('107',[P(2.3,('n7/raw/02.mp4',.05),'جايب','*عيالك؟',z1=190,z2=230,room='haram'),
 P(2.8,('lib/px35189267.mp4',2.5),'*4 *أشياء','تريّحك معهم',z1=200,z2=140,room='cn_street',tr='z'),
 P(2.7,('w2/kids2.mp4',0),'*نادي أطفال','ورقان النور',n='1',z1=165,z2=140,room='mall2',z=(1,1.0)),
 P(3.0,('vo/raw/26.mp4',17.3),'كلكم في *غرفة','فوكو، 7 أسرّة',n='2',z1=140,z2=140,room='dl_room'),
 P(3.0,('dl/raw/13.mp4',.8),'غرفتين *بمدخل *واحد','دبل تري العزيزية',n='3',z1=108,z2=120,room='dl_corr' if 0 else 'dl_room'),
 P(3.0,('n6/raw/07.mp4',2),'والأكل *تحتكم','مول جبل عمر',n='4',z1=145,z2=130,room='mall2')],
 ('أرسل لنا','*أعمار عيالك'),cover=(2,.7,'جايب عيالك؟','4 أشياء تريّحك',160,140,1180))
# 108 محرم في الفندق (محظورات الإحرام؛ الصابون: binbaz.org.sa 24961)
film('108',[P(2.9,('n9/raw/14.mp4',.5),'*محرم؟','انتبه في الفندق',z1=230,z2=135,room='dj_corr'),
 P(2.7,('n9/raw/17.mp4',1),'*العطر','لا تتعطّر',n='1',z1=230,z2=170,room='dj_room'),
 P(2.7,('hc/raw/15.mp4',23.2),'الشعر *والأظافر','لا تقص منها',n='2',z1=135,z2=145,room='dj_corr'),
 P(3.1,('vo/raw/26.mp4',20.6),'وأنت *نايم','لا تغطي راسك',n='3',z1=165,z2=145,js=CH('للرجال',1.0,320),room='dl_room'),
 P(3.2,('n9/raw/11.mp4',0) if 0 else ('n9/raw/10.mp4',.1),'الصابون *المعطر','الأحوط تتركه',n='4',z1=135,z2=145,js=SRC('فتاوى ابن باز'),room='dj_corr')],
 ('أرسلها للي','*بيحرم'),cover=(0,1.5,'محرم؟','انتبه في الفندق',250,140,1180))
# 109 أول عمرة
film('109',[P(2.8,(SU,.3),'أول *عمرة؟','4 خطوات',z1=180,z2=190,room='haram'),
 P(2.7,('nc/raw/24.mp4',.6),'*الإحرام','من ميقاتك',n='1',z1=210,z2=160,room='haram'),
 P(2.9,(NT,6),'*الطواف','7 أشواط',n='2',z1=210,z2=180,room='haram'),
 P(2.9,('md/35155729.mp4',.5),'*السعي','7 أشواط',n='3',z1=220,z2=180,room='haram'),
 P(2.9,(KB,1),'*احلق *أو *قصّر','وتمت عمرتك',n='4',z1=140,z2=155,room='haram')],
 ('أرسلها للي','*أول مرة يعتمر'),cover=(0,1.4,'أول عمرة؟','4 خطوات بس',190,180,1180),blur=(2,4))

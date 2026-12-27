import sys;sys.path.insert(0,'kit');from gen import *;import json
# أرقام الحرم وشبابيك الفنادق (27 ديسمبر 2026): تعليمات وباصات وفنادق. مسودات بلا صوت، تُوقَّت على مازن بعد «ولّد». المصادر في STATUS.md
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
KB='real/px/40124009.mp4';TW='real/px/35189268.mp4';NT='nc/raw/50.mp4';SU='lib/px36503838.mp4'
DZ='lib/out/doubletree-aziziyah-street.mp4'
KS='real/px/41070641.mp4';CK='real/px/35189218.mp4';SA='md/35155729.mp4'
# 120 كسوة 1448 (عكاظ 2252900: 1,410 كجم، 47 قطعة، 150 صانعاً، 11 شهراً)
film('120',[P(2.8,(KS,3.4),'ثوب *الكعبة','كم *يزن؟',z1=170,z2=170,room='haram'),
 S(3.7,('real/px/35170561.mp4',.3,4.23),js=BIG(1410,'كيلو','كسوة هذي السنة 1448','الوزن'),hits=[.1,1.3],room='haram',tr='z',z=(1,1.0)),
 P(2.7,(KS,.2),'*47 *قطعة','من الحرير الأسود',z1=200,z2=125,room='haram',tr='h'),
 P(2.8,(KS,6.6),'*150 *صانع','اشتغلوا 11 شهر',z1=180,z2=140,room='haram',tr='h'),
 P(2.8,(KB,1),'وتتبدّل *كل *سنة','أول يوم من محرم',z1=130,z2=120,room='haram',tr='z')],
 ('كنت تدري؟','*أرسلها لأهلك'),cover=(0,1.4,'ثوب الكعبة','كم يزن؟',190,190,1180),blur=(0,2,3))
# 121 ساعة مكة (الجزيرة 2010 وواس: الدقائق 22م، الساعات 17م، الواجهة 43م)
film('121',[P(2.7,(CK,8.0),'عقرب ساعة *مكة','كم *طوله؟',z1=130,z2=190,room='haram'),
 S(3.6,('real/px/35189219.mp4',15,4.13),js=BIG(22,'متر','عقرب الدقايق لحاله','الطول'),hits=[.1,1.3],room='haram',tr='z',z=(1,1.0)),
 P(2.8,('real/px/35189261.mp4',3) if 0 else ('lib/px35189261.mp4',3),'كأنه *عمارة','من 7 أدوار',z1=165,z2=160,room='haram',tr='h'),
 P(2.7,('real/px/35189260.mp4',6),'وعقرب الساعات','*17 *متر',z1=125,z2=200,room='haram',tr='h'),
 P(2.7,('real/px/20324052.mp4',2),'وواجهة الساعة','*43 *متر',z1=130,z2=195,room='haram',tr='z')],
 ('مين شافها','*من قريب؟'),cover=(0,1.4,'عقرب ساعة مكة','كم طوله؟',138,200,1180))
# 122 السعي (سعوديبيديا عن واس: طول المسعى 375م. 375 × 7 = 2,625م)
film('122',[P(2.8,(SA,.4),'تمشي *كم *كيلو','في السعي؟',z1=145,z2=165,room='haram'),
 P(2.7,('real/px/3309006.mp4',.3),'الشوط *الواحد','نحو 375 متر',z1=145,z2=145,room='haram',tr='h'),
 P(2.5,(SA,3.2),'في *7 *أشواط',z1=185,room='haram',tr='h'),
 P(3.2,(KB,.5),'أكثر من','*كيلوين *ونص',z1=170,z2=175,room='haram',tr='z'),
 P(2.8,('real/px/3309006.mp4',7.5),'تعبت؟','*ارتاح *وكمّل',z1=200,z2=170,room='haram',tr='h')],
 ('أرسلها للي','*رايح يعتمر'),cover=(0,1.4,'السعي','كم كيلو تمشي؟',250,150,1180),blur=(4,))
# 123 دبل تري جبل عمر: الممر
CO='n8/raw/10.mp4'
film('123',[P(2.7,(CO,12.5),'وش في *آخر','هالممر؟',z1=170,z2=190,room='dj_corr'),
 P(2.4,(CO,23),'امش *معي',z1=200,room='dj_corr',tr='c'),
 P(2.4,(CO,33.5),'قرّبنا..',z1=200,room='dj_corr',tr='c'),
 P(3.2,(CO,45),'*شوف',z1=240,room='dj_corr',tr='c'),
 P(3.2,(CO,56),'دبل تري جبل عمر','الممر لكل النزلاء',z1=125,z2=120,room='dj_corr',tr='c')],
 ('أرسلها للي','*يحب الإطلالات'),cover=(0,1.4,'وش في آخر','هالممر؟',200,220,1180))
# 124 هيلتون المؤتمرات: الشباك
HC='hc/raw/09.mp4'
film('124',[P(2.4,(HC,28.8),'أول ما *تصحى',z1=170,room='hc_win'),
 P(2.4,(HC,32.6),'روح *للشباك',z1=180,room='hc_win',tr='c'),
 P(3.0,(HC,36.8),'وقول *صباح','الخير يا مكة',z1=165,z2=165,js=CH('الإطلالة حسب الغرفة',1.2,640),room='hc_win',tr='c'),
 P(2.8,('hc/raw/15.mp4',.5),'هيلتون *المؤتمرات','جبل عمر',z1=125,z2=165,room='hc_win',tr='h')],
 ('أرسل لنا','*تاريخ وصولك'),cover=(2,1.4,'أول ما تصحى','هذا اللي تشوفه',170,140,1180))

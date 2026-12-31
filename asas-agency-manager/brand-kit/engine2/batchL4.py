import sys;sys.path.insert(0,'kit')
# 179 جاي مكة بسيارتك؟ 180 عربات مجانية 181 زمزم والشنطة (31 ديسمبر 2026) من دليلي وزارة الحج والعمرة (umrah-guide-facts.md). معاينة بلا كلام وختام مازن من البنك. المقاطع من up/NNN (ترتيب رفعات المالك بالتاريخ)
_l=open('kit/batchL2.py').read();exec(_l[:_l.index("if __name__")])
V42=('mz/42.wav',18.74,19.95);UP=lambda n,a:(f'up/{n:03d}.mp4',a)
ICO=lambda svg,a=.15,x=370,y=400,sz=340:"{const d=el(s,'t','left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:%dpx;background:#2884FF;box-shadow:0 22px 60px rgba(5,10,35,.45)','<svg viewBox=\"0 0 100 100\" width=\"%d\" height=\"%d\" fill=\"none\" stroke=\"#fff\" stroke-width=\"5\" stroke-linecap=\"round\" stroke-linejoin=\"round\">%s</svg>');an.push(t=>{const u=t-R(%s);d.style.opacity=cl(u/.08);d.style.transform='scale('+(1+.5*Math.exp(-Math.max(0,u)*9))+')'})}"%(x,y,sz,sz,sz//2,sz,sz,svg.replace('"','\\"'),a)
WCH=ICO('<circle cx="42" cy="22" r="6" fill="#fff"/><path d="M42 32v22h20l8 18h8M42 42h16"/><circle cx="46" cy="64" r="16"/>')
BOX=ICO('<path d="M50 20c9 13 15 20 15 29a15 15 0 0 1-30 0c0-9 6-16 15-29z" fill="#fff" stroke="none"/><path d="M22 62v18h56V62M22 80h56"/>')
PWR=ICO('<rect x="30" y="20" width="40" height="60" rx="7"/><path d="M53 34L42 52h16L47 68"/><path d="M44 14h12"/>')
BS="{const d=el(s,'t','left:0;top:1080px;width:1080px;height:840px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.5) 30%,rgba(10,18,48,.62))');s.prepend(d)}"
def CR(n,L):open(f'f{n}/crop.txt','w').write('\n'.join(f'c{i} crop={c}' for i,c in L)+'\n')
if __name__=='__main__':
 MK('179',[
  C(2.8,UP(260,2.4),'جاي مكة *بسيارتك','في رمضان؟',(.12,.45,.75,1.35,1.55),'Driving to Makkah in Ramadan?',tr='h',room='cn_street',mv='none',fx=[('boomcin',.12,.85),('hit',.75,.6)]),
  C(1.9,UP(128,2.6),'وين *توقف؟',None,(.12,.5),'Where do you park?',tr='x',room='cn_street',mv='none',fx=[('boomtight',.5,.8)]),
  C(2.9,UP(266,4.2),'جاي من *جدة','الزايدي، الليث، النوارية',(.12,.4,.65,1.15,1.55,1.95),'From Jeddah: Zaidi, Laith, Nawariyah',tx='box',tr='f',room='cn_street',mv='none',fx=[('tog',.12,.5),('hit',.65,.5)]),
  C(2.5,UP(238,9.6),'من *الطائف','الشرائع، الهدا',(.12,.4,1.0,1.4),'From Taif: Sharai, Hada',tx='box',tr='f',room='cn_street',mv='none',fx=[('tog',.12,.5),('hit',.4,.5)]),
  C(2.3,UP(273,9.4),'من *المدينة','النوارية',(.12,.4,1.0),'From Madinah: Nawariyah',tx='box',tr='f',room='cn_street',mv='none',fx=[('tog',.12,.5),('hit',.4,.5)]),
  C(2.5,UP(234,2.6),'واركب *الباص','لمحطات الحرم',(.12,.5,1.1,1.45),'Then take the bus to the Haram',tr='w',room='cn_street',mv='none',fx=[('bus',.2,.5),('hit',.5,.5)]),
  C(2.8,UP(200,.4),'أو اسكن *قريب','وارتح من المشوار',(.12,.35,.75,1.3,1.6,1.8),'Or stay close and skip the trip',tx='rise',tr='d',room='dj_room',mv='none',fx=[('swup',.1,.4),('boomcin',.75,.7)])],
  ('احفظها','*لعمرتك'),'Save it for your Umrah',(0,1.2,'جاي بسيارتك؟','وين توقف في مكة',180,125,1180),V42,blur=())
 CR('179',[(0,'526:934:0:0'),(2,'512:908:0:0'),(3,'626:1112:40:0'),(4,'540:958:0:0')])
 MK('180',[
  C(2.7,('pxn/31944465.mp4',.2),'والدك ما يقدر','*يمشي *كثير؟',(.12,.5,.75,1.3,1.6),"Can't your father walk far?",tr='h',mv='none',fx=[('boomcin',.12,.85),('hit',1.3,.6)]),
  C(2.5,('pxn/8527587.mp4',10.0),'في الحرم عربات','*مجانية',(.12,.35,.8,1.35),'Free wheelchairs at the Haram',tr='x',mv='none',js=BS,fx=[('boombig',.15,.7),('hit',1.35,.6)]),
  C(2.4,('pxn/east.mp4',0),'وين؟ في','*الساحة *الشرقية',(.12,.55,.95,1.3),'Where? The eastern courtyard',tx='box',tr='f',mv='none',fx=[('tog',.12,.5),('hit',.95,.6)]),
  C(2.3,('pxn/8527587.mp4',13.2),'عند *جسر *الأرقم','وجسر الصفا',(.12,.45,.75,1.25,1.5),'At Al-Arqam and Safa bridges',tr='f',mv='none',js=BS,fx=[('tap',.45,.6),('hit',1.25,.5),('tap',1.75,.4)]),
  C(2.1,UP(280,1.0),'وعند جسر','*الشبيكة',(.12,.45,.9),'And at Shubaikah bridge',tr='w',mv='none',fx=[('hit',.9,.6)]),
  C(2.2,('pxn/8527587.mp4',22.3),'وتدفها أنت','*بنفسك',(.12,.55,1.0),'You push it yourself',tx='side',tr='f',mv='none',js=BS,fx=[('swup',.1,.4),('hit',1.0,.5)]),
  C(2.5,('pxn/35189249.mp4',8.2),'تبغى أحد *يدفها؟','موجود، بأجر',(.12,.45,.8,1.35,1.7),'Need a pusher? Available for a fee',tr='w',mv='none',fx=[('tap',.8,.5),('hit',1.7,.5)])],
  ('أرسلها *لأهلك','قبل العمرة'),'Send it to your family before Umrah',(1,1.2,'عربات مجانية','في الحرم، وين؟',180,150,1180),('mz/bk.wav',0,4.73),blur=())
 CR('180',[(1,'1215:2160:1500:0'),(3,'1215:2160:1500:0'),(5,'1215:2160:1500:0')])
 MK('181',[
  C(2.6,UP(901,.4),'لا تحط *زمزم','في شنطتك!',(.12,.35,.75,1.35,1.55),"Don't pack Zamzam in your suitcase!",tr='h',room='cn_lobby',mv='none',fx=[('boomdark',.12,.9),('hit',.75,.7)]),
  C(2.3,('pxn/18478923.mp4',.5),'ممنوع داخل','*الحقيبة *المشحونة',(.12,.55,1.0,1.4),'Not allowed in checked bags',tx='box',tr='x',room='cn_lobby',mv='none',fx=[('boomtight',.12,.8),('hit',1.0,.5)]),
  C(2.3,('pxn/18478923.mp4',5.5),'يفتحون شنطتك','*وتتأخر',(.12,.55,1.15),'They open your bag and you get delayed',tr='w',room='cn_lobby',mv='none',fx=[('hit',1.15,.7)]),
  C(2.5,('pxn/33182811.mp4',.5),'اشحنه *لحاله','بشروط الطيران',(.12,.55,1.2,1.5),'Ship it separately, by airline rules',tr='f',room='dj_room',mv='none',js=BOX,fx=[('tog',.15,.6),('hit',.55,.6),('tap',1.2,.6),('sw2',1.75,.35)]),
  C(2.5,('pxn/31040837.mp4',2),'*والباور بنك؟','في شنطة اليد فقط',(.12,.5,1.1,1.25,1.55,1.75),'Power bank? Hand bag only',tr='w',room='dj_room',mv='none',js=PWR,fx=[('tog',.15,.6),('tap',.55,.5),('hit',1.1,.5),('tap',1.75,.6)]),
  C(2.5,('pxn/37130582.mp4',.6),'وكن في المطار','قبل رحلتك *بأربع *ساعات',(.12,.35,.5,1.05,1.25,1.5,1.7),'Be at the airport 4 hours early',tx='rise',tr='d',room='cn_lobby',mv='none',js=BS,fx=[('clock',.6,.6,0),('clock',1.0,.6,1),('hit',1.4,.7)])],
  ('احفظها','*لعمرتك'),'Save it for your Umrah',(0,1.0,'لا تحط زمزم','في شنطتك!',185,190,1180),V42,blur=())
 CR('181',[(0,'1240:2204:920:1150'),(1,'1215:2160:1700:0'),(2,'1215:2160:150:0'),(5,'1215:2160:2000:0')])

import sys;sys.path.insert(0,'kit')
# 101 للحرم بـ4 ريالات (نسخة جديدة بتصوير المالك فقط، 31 ديسمبر 2026) و157 من أي بوابة تدخل ريان الجوار. بلا مقاطع مخازن: قاعدة المالك «بلا نساء ولا وشوم ولا شي ما له علاقة بالحرم». معاينة بلا كلام وختام مازن من البنك
_l=open('kit/batchL4.py').read();exec(_l[:_l.index('\nif __name__')])
def NM(n,L):
    p=f'kit/en_{n}.json';E=json.load(open(p));E['names']=L;json.dump(E,open(p,'w'),ensure_ascii=False,indent=0)
if __name__=='__main__':
 O=sys.argv[1:];_K=MK;_R=CR;_N=NM;MK=lambda n,*a,**k:(not O or n in O) and _K(n,*a,**k);CR=lambda n,L:(not O or n in O) and _R(n,L);NM=lambda n,L:(not O or n in O) and _N(n,L)
 MK('101',[
  C(2.7,UP(218,.2),'للحرم بـ','*4 *ريالات؟',(.12,.5,.8),'To the Haram for 4 riyals?',tr='h',room='cn_street',mv='none',fx=[('boomcin',.12,.85),('bus',.3,.5),('hit',.5,.7)]),
  C(2.3,UP(129,.1),'اسمها','*حافلات *مكة',(.12,.55,.9),"It's called Makkah Bus",tr='x',room='cn_street',mv='none',fx=[('boomtight',.55,.8),('hit',.9,.5),('bus',1.25,.5)]),
  C(2.2,UP(238,9.4),'اركب من','*مسجد *التنعيم',(.12,.45,.8,1.1),'Board at Taneem Mosque',tx='box',tr='f',room='haram',mv='none',fx=[('tog',.12,.5),('hit',.8,.6)]),
  C(2.4,UP(212,.1),'اشتر *التذكرة','من الكشك',(.12,.5,1.1,1.35),'Buy your ticket at the kiosk',tr='f',room='cn_street',mv='none',fx=[('tap',.5,.6),('hit',1.1,.5),('tap',1.6,.5)]),
  C(2.6,UP(234,2.4),'واركب باص','*12 *جرول',(.12,.45,.9,1.25),'Take bus 12 to Jarwal',tr='w',room='cn_street',mv='none',fx=[('bus',.15,.5),('boombig',.9,.7)]),
  C(2.7,UP(119,.5),'وكمّل *مشي','للحرم',(.12,.5,1.1),'Then walk to the Haram',tr='d',room='haram',mv='none',fx=[('step',.2,.6,1),('step',.5,.6,-1),('step',.8,.6,1),('boomcin',1.1,.75)])],
  ('احفظها','*لعمرتك'),'Save it for your Umrah',(0,2.2,'للحرم بكم؟','4 ريالات بس',190,170,1180),V42,blur=())
 CR('101',[(2,'660:1173:30:0'),(3,'500:889:0:391')])
 MK('157',[
  C(2.7,UP(104,.3),'واصل *ريان *الجوار؟','من وين تدخل؟',(.12,.4,.7,1.3,1.55,1.75),'Arriving at Rayan Al Jiwar? Which way in?',tr='h',room='cn_street',mv='none',fx=[('boomcin',.12,.85),('hit',1.3,.6)]),
  C(2.2,UP(104,16.6),'أكثر من','*برج',(.12,.45,.85),'More than one tower',tr='x',room='cn_street',mv='none',fx=[('boomtight',.85,.8),('tap',1.5,.5)]),
  C(2.0,('pxn/g2.mp4',0),'*المدخل *2','للسوق',(.12,.4,1.0),'Entrance 2: the shops',tx='box',tr='f',room='cn_street',mv='none',fx=[('tog',.12,.5),('hit',.4,.6),('hit',1.0,.6),('tap',1.4,.4)]),
  C(2.5,UP(145,2.6),'و*بوابة *3'.replace('و*بوابة','*وبوابة'),'للفندق',(.12,.5,1.1),'Gate 3: the hotel',tx='box',tr='f',room='cn_street',mv='none',fx=[('tog',.12,.5),('boombig',.5,.7)]),
  C(2.4,UP(114,.3),'ولا تلف','*بشنطك *كثير',(.12,.45,.85,1.25),'No wandering with your bags',tx='side',tr='w',room='dj_room',mv='none',fx=[('step',.15+i*.3,.6,1 if i%2 else -1) for i in range(6)]),
  C(2.5,UP(140,0),'اسأل عن بوابتك','*قبل *توصل',(.12,.45,.75,1.3,1.6),'Ask for your gate before you arrive',tr='d',room='cn_street',mv='none',fx=[('tap',.75,.5),('boomcin',1.3,.75)])],
  ('احفظها','*لعمرتك'),'Save it for your Umrah',(3,1.0,'ريان الجوار','من أي بوابة تدخل؟',190,125,1180),V42,blur=())
 CR('157',[(5,'860:1529:0:300')]);NM('157',[['Rayan Al Jiwar Hotel',.2,14.2,628,'ريان الجوار']])

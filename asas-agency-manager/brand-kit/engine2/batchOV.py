# 133، 137، 146، 184: أفلام بصوت المالك المسجل في لقطاته (1 يناير 2027). صوته من أول لحظة، كل كلام على لقطته، والكابشن بعبارات كاملة بالعربي والإنجليزي
# 133: خانة 108 (المواصلات) على لقطتين نظيفتين أمام الفندق لأن لقطته فيها نساء؛ 107 و112 مقصوصة الطرف لنفس السبب
import sys,json;sys.path.insert(0,'kit')
import gen;from gen import *
W={} # الملف -> عبارات: (إنجليزي، [[كلمة، بداية]...])
def T(f,*g):W[f]=[(e,[[w.split('|')[0],float(w.split('|')[1])] for w in s.split()]) for e,s in g]
LOG=[]
def capw(vo,at,fix):
    f,a,b=vo;M,L=tight(vo);G=W[f];o=[]
    for i,(e,ws) in enumerate(G):
        r=[[w.replace('_',' '),round(max(0,mp(M,t)-.03)+at,2)] for w,t in ws];n=mp(M,G[i+1][1][0][1])-.06 if i+1<len(G) else L+.12
        o.append((r,round(n+at,2)));LOG.append([e,r[0][1],round(n+at,2)])
    return o
gen.capw=capw
MSH='ما|%s شاء|%s الله|%s تبارك|%s الله|%s';MS='Mashallah, tabarakallah'
def bk(f,ts):T(f,('To book this hotel','وللحجز|%s بهذا|%s الفندق|%s'%ts[:3]),('At the best rates and offers','بأفضل|%s الأسعار|%s والعروض|%s'%ts[3:6]),('Link in bio','الرابط|%s في|%s البايو|%s'%ts[6:]))
B88=(.8,1.46,1.82,2.32,2.92,3.50,4.36,5.16,5.46);bk('up/088.mp4',B88);bk('ov4/dt.mp4',B88)
bk('up/089.mp4',(2.65,3.26,3.62,4.14,4.68,5.42,6.1,6.8,7.08));bk('up/087.mp4',(2.2,2.78,3.18,3.70,4.34,4.94,5.52,6.24,6.56))
T('rj/raw/105.mp4',('Four things set','أربعة|.94 أمور|1.64 تميّز|2.02'),('Rayan Al Jiwar Hotel apart','فندق|2.38 ريان|2.7 الجوار|3.04'),("From Makkah's other budget hotels",'عن|3.44 غيره|3.6 من|3.92 فنادق|4.04 مكة|4.46 الاقتصادية|4.74'))
T('rj/raw/107.mp4',("First: it's a budget hotel",'أولاً|2.72 إنه|3.38 من|3.58 الفنادق|3.7 الاقتصادية|4.2'),('Close to the Haram','القريبة|4.94 من|5.52 الحرم|5.66'),('About 1,200 metres away','يبعد|6.16 حوالي|6.38 كيلو|6.9 ومئتين|7.26 متر|7.64'),('From the Haram courtyards','عن|7.9 ساحات|8.02 المسجد|8.46 الحرام|8.84'))
q=2.6;T('rj/raw/108.mp4',('Second: the hotel has transport','ثانياً|%.2f الفندق|%.2f عندهم|%.2f مواصلات|%.2f'%(2.95-q,3.86-q,4.26-q,4.56-q)),('That brings you closer to the courtyards','تقربكم|%.2f إلى|%.2f ساحات|%.2f المسجد|%.2f الحرام|%.2f'%(5.08-q,5.6-q,5.78-q,6.28-q,6.66-q)),('Around the clock','على|%.2f مدار|%.2f الساعة|%.2f'%(7.08-q,7.32-q,7.86-q)))
T('rj/raw/109.mp4',('Third: a huge shopping centre','ثالثاً|.57 به|1.2 مجمع|1.28 تجاري|1.78 ضخم|2.22'),('That covers all your needs','يلبي|2.5 جميع|2.82 احتياجاتكم|3.22'),('Supermarket and gifts','من|3.9 السوبر|4.08 ماركت|4.42 والهدايا|5.43'),('And laundries','ومغاسل|6.62 الملابس|7.18'))
T('rj/raw/112.mp4',('Fourth, and most important','ورابعاً|2.04 وأهم|2.66'),('Its budget price','سعره|3.0 الاقتصادي|3.5'),('For such a fine hotel','مقارنة|4.14 بفخامته|4.98'))
T('up/084.mp4',('One of their most spacious rooms','وهذه|1.25 من|1.64 أوسع|1.86 الغرف|2.46 عندهم|2.76'),(MS,MSH%(3.28,3.38,3.58,3.82,4.26)),('A king-bed room','غرفة|4.5 بسرير|4.84 كينج|5.2'),("So spacious you can't see the bed",'من|5.54 اتساع|5.62 الغرفة|5.96 ما|6.38 ترى|6.5 السرير|6.78 أمامك|7.1'),(MS,MSH%(7.66,7.76,8.12,8.36,8.94)),("Here's the bed, Allahumma barik",'هنا|10.3 السرير|10.55 اللهم|11.02 بارك|11.64'),('See how spacious it is','وشوفوا|12.46 اتساع|12.78 المكان|13.2'),('How grand and elegant','وفخامته|14.3 وأناقته|15.2'))
T('up/249.mp4',('This is their biggest unit','وهذه|16.95 أكبر|17.74 وحدة|18.1 عندهم|18.42'),('A suite: 2 bedrooms, 2 bathrooms','جناح|18.74 مكوّن|19.24 من|19.54 غرفتين|19.76 ودورتين|20.42 مياه|20.96'),(MS,MSH%(21.3,21.44,21.6,21.84,22.28)),('The first room has four beds','هذه|22.97 الغرفة|23.14 الأولى|23.58 مكوّنة|23.88 من|24.16 أربع|24.36 أسرّة|24.7'),(MS,MSH%(25.18,25.34,25.54,25.82,26.34)),('What a beautiful place','على|26.6 جمال|26.78 المكان|27.14'),('With a bathroom inside this room','وهنا|27.6 دورة|28.1 المياه|28.48 داخل|28.9 هذه|29.34 الغرفة|29.54'),('Now to the second room, the master','وننتقل|30.65 للغرفة|31.12 الثانية|31.58 الماستر|32.06'),('And here is its bathroom','وهنا|33.18 دورة|33.5 المياه|33.9'),('This room has a king bed','وهذه|36.15 الغرفة|36.64 بسرير|37.18 كينج|37.72'),(MS,MSH%(38.04,38.18,38.54,38.8,39.3)),('So much space, Allahumma barik','على|39.52 سعة|39.74 المكان|40.1 اللهم|41.27 بارك|41.84'))
T('up/182.mp4',('This suite has a bedroom','وهذا|5.3 الجناح|5.74 بغرفة|6.22 نوم|6.76'),('A living room and a bathroom','وصالة|7.08 ودورة|7.58 مياه|7.96'),(MS,MSH%(8.32,8.42,8.6,8.76,9.2)),('Here is the bathroom','هنا|9.42 دورة|9.52 المياه|9.86'),('This is the living room','وهذه|10.91 الصالة|11.22 اللهم|11.78 بارك|12.26'),('With a single bed in the living room','وهنا|12.78 سرير|13.02 مفرد|13.42 موجود|13.92 في|14.26 الصالة|14.38'),('Now to the bedroom','ننتقل|15.58 الآن|15.98 للغرفة|16.3'),('Three separate beds','هذه|16.84 الغرفة|17.08 بثلاثة|17.56 أسرّة|18.24 منفصلة|18.68'),(MS,MSH%(19.2,19.36,19.64,19.86,20.38)),('Allahumma barik','اللهم|21.2 بارك|21.46'))
def sc(f,P,room,tr):
    vo=(f,P[0][0],P[-1][1]);PCS[vo]=P;return V_(vo,room=room,tr=tr,js='')
def F(n,L,bkf,bp,name,en,cx,nat=0):
    del LOG[:];vo=(bkf,bp[0],bp[1]);PCS[vo]=[bp];S_=L+[dict(V_(vo,room='dl_room',tr='f',js='book(s,R(0))',gap=.45),bk=True)]
    film(n,S_,cover=(0,.5,'','',150,120,1120),v4=dict(open='none',txs=['none'],beats=[],fx=[]))
    C=json.load(open(f'f{n}/conf.json'));e=C['cuts'][len(L)]
    if nat:C['nat']=1;json.dump(C,open(f'f{n}/conf.json','w'),ensure_ascii=False)
    json.dump(dict(lines=LOG,names=[[en,.12,round(e-.12,2),cx,name]]),open(f'kit/en_{n}.json','w'),ensure_ascii=False,indent=0);print(n,C['cuts'])
RJ=('ريان الجوار','Rayan Al Jiwar Hotel',628)
ALL={'133':lambda n:F(n,[sc('rj/raw/105.mp4',[(.9,5.52)],'cn_street','h'),sc('rj/raw/107.mp4',[(2.68,9.34)],'cn_street','f'),sc('rj/raw/108.mp4',[(.32,5.76)],'cn_street','f'),sc('rj/raw/109.mp4',[(.5,7.93)],'cn_street','f'),sc('rj/raw/112.mp4',[(2.0,6.02)],'cn_street','f')],'up/087.mp4',(2.15,7.06),*RJ,nat=1),
'137':lambda n:F(n,[sc('up/084.mp4',[(1.22,9.5),(10.28,16.02)],'dl_room','h')],'up/088.mp4',(.78,5.98),*RJ),
'146':lambda n:F(n,[sc('up/249.mp4',[(16.86,34.5),(36.08,42.58)],'dl_room','h')],'up/089.mp4',(2.6,7.6),*RJ),
'184':lambda n:F(n,[sc('up/182.mp4',[(5.25,22.42)],'dj_room','h')],'ov4/dt.mp4',(.78,5.98),'دبل تري جبل عمر','DoubleTree Jabal Omar',558)}
for n in sys.argv[1:] or ALL:ALL[n](n)

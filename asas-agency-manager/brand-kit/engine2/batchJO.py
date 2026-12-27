import sys;sys.path.insert(0,'kit')
# 159 إلى 163: من جولة المالك بالسيارة في جبل عمر (27 ديسمبر 2026). أفكار غير الأفلام الستة في محادثته الثانية
import json as _j;_ns=_j.load(open('nsh/map.json'))
_s=open('kit/batchZ.py').read()
exec(_s.split("G('133'")[0])
exec(_s[_s.index('def NF('):_s.index('# 138 ')]) if 'def NF(' in _s else None
NS={};R_=lambda n:f'jcx/{int(n):02d}.mp4'
def M(d,v_,a,l1,l2=None,q=(),tr='w',mv='push',tx='slam',**k):return (X(P(d,(R_(v_),a),l1,l2,room='cn_street',**k),tx,mv=mv,tr=tr),list(q))
AW=lambda x,a,fl,y=520:f"""{{const d=el(s,'t','left:{x}px;top:{y}px;width:300px;height:300px','<svg viewBox="0 0 100 100" width="300" height="300" style="transform:scaleX({fl})"><circle cx="50" cy="50" r="48" fill="#2884FF"/><path d="M68 50H30M48 30L28 50L48 70" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>');an.push(t=>{{const u=t-R({a});d.style.opacity=u<0?0:cl(u/.08);d.style.transform='translateX('+(Math.sin(Math.max(0,u)*7)*{-14 if fl>0 else 14})+'px) scale('+(u<0?1.5:1+.5*Math.exp(-u*9))+')'}})}}"""
L_,R__=1,-1
TG=[['tog',.12,.6]]
# 159 وصلت الدائرة: يمين ولا يسار؟
G('159',[
 M(3.0,25,6.6,'وصلت *الدائرة','يمين ولا يسار؟',[['boomtight',.12,.85],['tap',.95,.5],['tap',1.25,.5]],tr='h',js=AW(100,.95,1)+AW(680,1.25,-1)),
 M(2.3,24,14.0,'يمين',None,[['swup',.05,.4],['hit',.2,.7]],tx='side',z1=230,js=AW(680,.1,-1)),
 M(2.3,24,24.0,'فندق *العنوان',None,TG,tr='f',z1=170),
 M(2.6,21,12.0,'يسار','باقي الفنادق',[['swup',.05,.4],['hit',.2,.7]],tx='side',z1=210,z2=130,js=AW(100,.1,1)),
 M(2.2,21,23.9,'أجنحة *هيلتون',None,TG,tr='f',z1=160),
 M(2.2,20,11.0,'حياة *ريجنسي',None,TG,tr='w',mv='pull',z1=165),
 M(2.0,5,2.5,'يقابله *روتانا',None,TG,tr='w',z1=165),
 M(2.0,20,38.6,'*كونراد',None,TG,tr='w',mv='pull',z1=230),
 M(2.0,18,12.0,'*جميرا',None,TG,tr='w',z1=230),
 M(2.4,1,2.4,'وقدام','*سوفيتيل',[['boomcin',.12,.7]],tr='d',z1=150,z2=200)],
 ('احفظها','*قبل ما توصل'),(0,1.3,'يمين ولا يسار؟','دائرة جبل عمر',150,140,1180),blur=(1,5,6,8))
# 160 خمّن الفندق من مدخله: اللوحة تنكشف من حركة السيارة نفسها
QN=lambda i,r,z:f"{{const n=el(s,'t','left:390px;top:330px;width:300px;height:300px;border-radius:150px;background:#fff;box-shadow:0 18px 50px rgba(5,10,35,.4);text-align:center;font-size:200px;line-height:290px;font-weight:900;color:#2884FF','؟');an.push(t=>{{const u=t-R(.1),v=t-R({r});n.style.opacity=u<0?0:v>0?1-cl(v/.1):1;n.style.transform='scale('+(1+.35*Math.exp(-Math.max(0,u)*8)+.07*Math.sin(Math.max(0,u)*9))+')'}})}}"
def GU(i,d,n,a,r,name,z,tr,mv='none'):
    q=[['tog',.12,.5]]+[['clock',.4+k*.5,.5,k%2] for k in range(int((r-.4)/.5))]+[['hit',r+.02,.9],['tap',r+.1,.5]]
    return (X(S(d,(R_(n),a,round(d+.53,2)),room='cn_street',tr=tr,z=(1,1.0),js=QN(i,r,z)+WK(1330,z,[[w,r+k*.14,1 if k else 0] for k,w in enumerate(name.split())],'slam')),mv=mv),q)
G('160',[
 M(2.8,2,8.6,'تعرف الفندق','*من *مدخله؟',[['sub1',.1,.7],['hit',.3,.6]],tr='h',z1=150,z2=165,tx='drop'),
 GU(1,4.4,21,21.4,2.7,'أجنحة هيلتون',165,'f'),
 GU(2,3.6,5,1.1,2.0,'روتانا',230,'w'),
 GU(3,4.4,18,9.0,2.7,'جميرا',230,'w'),
 GU(4,3.9,24,20.6,2.3,'العنوان',220,'w'),
 GU(5,4.0,1,.5,2.0,'سوفيتيل',220,'x')],
 ('كم واحد','*عرفت؟'),(2,1.0,'خمّن الفندق','من مدخله',165,170,1180),blur=(3,))
# 161 9 فنادق في طريق واحد: اكتب رقم فندقك
NM=lambda i:f"bigN(s,200,'{i}',R(.05),99,330,B);"
H9=[(26,13.2,'ماريوت',210,'push'),(26,4.3,'دبل *تري',190,'pull'),(23,1.8,'*العنوان',215,'push'),(21,24.2,'أجنحة *هيلتون',155,'pull'),(20,10.6,'حياة *ريجنسي',160,'push'),(5,2.6,'*روتانا',220,'pull'),(20,39.0,'*كونراد',220,'push'),(18,12.4,'*جميرا',220,'pull'),(17,7.4,'*سوفيتيل',210,'push')]
G('161',[M(2.5,21,13.4,'*9 *فنادق','في جبل عمر',[['boombig',.1,.9],['ris2',2.2,.3]],tr='h',z1=190,z2=165)]+
 [M(1.75,n,a,t,None,[['shut' if i%2==0 else 'hit',.05,.6],['tap',.18,.4]],tr='wxu gwpxwd'.replace(' ','')[i%9],mv=mv,tx=('side','slam','drop')[i%3],z1=z,at=.06,js=NM(i+1)) for i,(n,a,t,z,mv) in enumerate(H9)],
 ('اكتب *رقمه','نرسل لك السعر'),(2,1.0,'9 فنادق','أيهم فندقك؟',215,165,1180),blur=(8,9))
# 162 فندق الساعة: من بعيد إلى تحت البرج
G('162',[
 M(3.0,22,.4,'*الساعة','من بعيد',[['boomdark',.12,.8],['hit',.6,.5]],tr='h',z1=220,z2=150),
 M(2.6,16,1.4,'*قرّب',None,TG,tr='f',z1=240,tx='rise'),
 M(2.6,16,6.4,'*أكثر',None,TG,tr='f',z1=240,tx='rise'),
 M(2.4,16,12.2,None,None,[['whlow',.1,.4]],tr='f') if 0 else M(2.4,16,12.2,'وأنت *تحتها',None,TG,tr='f',z1=170,tx='rise'),
 M(3.4,16,22.6,'فيرمونت','*ساعة *مكة',[['boommetal',.12,.85],['hit',.5,.5]],tr='d',z1=190,z2=165)],
 ('تسكن *فيه؟','أرسل لنا تاريخك'),(0,2.0,'فندق الساعة','من تحت البرج',185,150,1180))
# 163 نشيد «هل يا ترى يخفى حنين قلوبنا»: الطريق لمكة. بلا بطاقة ختام، يخفت في آخره
NF('163','1',41.0,[45.68,48.8,50.8,54.4,57.6,60.6,64.4,67.9,70.6,75.5],[(R_(27),7.4),(R_(12),4.2),(R_(28),11.0),(R_(16),1.5),(R_(28),1.6),(R_(27),27.0),(R_(26),19.6),(R_(6),5.5),(R_(25),7.4),(R_(22),.6)],{0:('الطريق','*لمكة',165,190)},('',''),(9,2.5,'الطريق','لمكة',200,215,1180),room='cn_street')
NS={'163':('1',41.0,34.6)}
_ns.update(NS);json.dump(_ns,open('nsh/map.json','w'))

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
# 159 عربي + إنجليزي (29 ديسمبر): الإنجليزي تحت العربي
SC=[
 M(3.0,25,6.6,'وصلت *الدائرة','يمين ولا يسار؟',[['boomtight',.12,.85],['tap',.95,.5],['tap',1.25,.5]],tr='h',js=AW(100,.95,1)+AW(680,1.25,-1)),
 M(2.3,24,14.0,'يمين',None,[['swup',.05,.4],['hit',.2,.7]],tx='side',z1=230,js=AW(680,.1,-1)),
 M(2.3,23,1.6,'فندق *العنوان',None,TG,tr='f',z1=170),
 M(2.6,21,12.0,'يسار','باقي الفنادق',[['swup',.05,.4],['hit',.2,.7]],tx='side',z1=210,z2=130,js=AW(100,.1,1)),
 M(2.2,21,23.9,'أجنحة *هيلتون',None,TG,tr='f',z1=160),
 M(2.2,20,11.0,'حياة *ريجنسي',None,TG,tr='w',mv='pull',z1=165),
 M(2.0,5,2.5,'يقابله *روتانا',None,TG,tr='w',z1=165,y=330),
 M(2.0,20,38.6,'*كونراد',None,TG,tr='w',mv='pull',z1=230),
 M(2.0,18,12.0,'*جميرا',None,TG,tr='w',z1=230),
 M(2.4,1,2.4,'وقدام *سوفيتيل',None,[['boomcin',.12,.7]],tr='d',z1=150,y=330)]
import json;Y0=1180;_m=open('kit/batchMZ2.py').read()
exec(_m[_m.index('def FIT2'):_m.index('R_=lambda')])
EN_=['At the roundabout: right or left?','Right','Address Jabal Omar','Left: the other hotels','Hilton Suites','Hyatt Regency','Opposite it: Rotana','Conrad','Jumeirah','Straight ahead: Sofitel']
EL=[];t_=0
for (s_,q_),x_ in zip(SC,EN_):
    top=s_.get('y')==330;y_=round(330+s_['z1']*1.48) if top else FIT2(s_)
    EL.append([x_,round(t_+.12,2),round(t_+s_['d']-.02,2),y_,54]);t_+=s_['d']
G('159',SC,
 ('احفظها','*قبل ما توصل'),(0,1.3,'يمين ولا يسار؟','دائرة جبل عمر',150,140,1180),blur=(1,5,6,8))

D=json.load(open('f159/conf.json'))['D'];e=round(t_,2)
EL+=[['Save it before you arrive',e+.3,D-.05,985,46],['Message us to book your Makkah hotel',e+1.15,D-.05,1150,40],['Link in bio',e+2.45,D-.05,1492,38]]
json.dump(dict(lines=EL,names=[],end=1),open('kit/en_159.json','w'),ensure_ascii=False,indent=0)

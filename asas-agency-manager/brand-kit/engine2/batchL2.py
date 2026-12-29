import sys;sys.path.insert(0,'kit')
# 175 رخام الحرم و176 حلاقة مجانية عند المروة (29 ديسمبر 2026): على نفس نوع نجاح «ضعت في الحرم» (20 ألف إنستقرام، 160 ألف فيسبوك). معاينة بلا كلام، وختام مازن من البنك. بعد موافقة المالك: مازن بـ«ولّد»
_w=open('kit/batchW.py').read();exec(_w.split('# 125 أفشل طريقة')[0])
import json;Y0=1180;_m=open('kit/batchMZ2.py').read();exec(_m[_m.index('def FIT2'):_m.index('R_=lambda')])
TS="{const d=el(s,'t','left:0;top:0;width:1080px;height:1040px;background:linear-gradient(rgba(10,18,48,.62),rgba(10,18,48,.5) 65%,rgba(10,18,48,0))');s.prepend(d)}"
def C(d,src,l1,l2,wt,en,tx='slam',mv='push',tr='w',room='haram',z1=150,z2=160,js='',fx=(),top=0):return dict(top=top,s=X(P(d,src,l1,l2,z1=z1,z2=z2,room=room,wt=list(wt),tr=tr,js=(TS if top else '')+js),tx,mv=mv),en=en,fx=fx)
def MK(n,sc,end,ende,cover,vo,blur=()):
    t=0;EL=[];o=[];Q=[];one=vo[0]=='mz/bk.wav' and vo[2]>4 # ختام مازن كاملاً من تسجيل واحد متصل
    for c in sc:
        s=c['s'];y=(s.update(y=370,z1=min(s['z1'],150),z2=min(s['z2'],160)) or round(370+s['z1']*1.43+s['z2']*1.44)) if c.get('top') else FIT2(s);d=s['d'];EL.append([c['en'],round(t+.12,2),round(t+d-.02,2),y,min(54,round(54*37/len(c['en'])))]);o+=[[x[0],round(t+x[1],2)]+list(x[2:]) for x in c['fx']];Q.append(s);t+=d
    k=len(Q);film(n,Q,end,cover=cover,blur=blur,endd=5.05 if one else 4.35,endw=[.18,.75],mz=[(*vo,k,.14)]+([] if one else [('mz/bk.wav',2.18,4.73,k,1.62)]),v4=dict(open='none',txs=['none'],beats=[],fx=o))
    D=json.load(open(f'f{n}/conf.json'))['D'];e=round(t,2)
    EL+=[[ende,e+.3,D-.05,985,46],['Message us to book your Makkah hotel',e+(2.1 if one else 1.7),D-.05,1150,40],['Link in bio',e+2.6,D-.05,1492,38]]
    json.dump(dict(lines=EL,names=[],end=1),open(f'kit/en_{n}.json','w'),ensure_ascii=False,indent=0)

SLAB="{const d=el(s,'t','left:260px;top:470px;width:700px;height:380px','<svg viewBox=\"0 0 700 380\" width=\"700\" height=\"380\"><defs><linearGradient id=\"mg\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop offset=\"0\" stop-color=\"#fff\"/><stop offset=\"1\" stop-color=\"#DCE6F7\"/></linearGradient></defs><path d=\"M150 40H610L500 190H40Z\" fill=\"url(#mg)\"/><path d=\"M40 190H500V300H40Z\" fill=\"#C3D1EA\"/><path d=\"M500 190L610 40V150L500 300Z\" fill=\"#9FB3D8\"/><path d=\"M180 80C260 110 300 60 380 110S470 150 520 100M110 150C200 130 240 170 330 150\" fill=\"none\" stroke=\"#B7C6E3\" stroke-width=\"5\"/></svg>');const m=el(s,'t','left:95px;top:640px;width:180px;height:150px;text-align:center;direction:ltr;font-weight:900;font-size:60px;line-height:150px;color:#fff;text-shadow:0 4px 18px rgba(5,10,35,.8)','5 cm');const b=el(s,'t','left:284px;top:662px;width:8px;height:108px;background:#2884FF;border-radius:4px','');an.push(t=>{const u=t-R(.1),v=t-R(.55);d.style.opacity=cl(u/.1);d.style.transform='translateY('+(-240*Math.exp(-Math.max(0,u)*9))+'px)';m.style.opacity=b.style.opacity=cl(v/.12);b.style.transform='scaleY('+cl(v/.2)+')'})}"
def DROP(up): # قطرات تدخل الرخام ليلاً أو تطلع منه نهاراً
    return "{const g=el(s,'t','left:190px;top:400px;width:700px;height:470px','');const sl=el(s,'t','left:200px;top:790px;width:680px;height:64px;border-radius:14px;background:linear-gradient(#fff,#C3D1EA);box-shadow:0 20px 60px rgba(5,10,35,.5)','');const D=[];for(let i=0;i<9;i++){const q=el(g,'t','left:'+(40+i*72)+'px;top:0;width:44px;height:58px','<svg viewBox=\"0 0 44 58\" width=\"44\" height=\"58\"><path d=\"M22 2C32 18 42 28 42 38a20 18 0 0 1-40 0C2 28 12 18 22 2Z\" fill=\"#2884FF\" stroke=\"#fff\" stroke-width=\"3\"/></svg>');D.push(q)}an.push(t=>{const u=t-R(.1);sl.style.opacity=cl(u/.12);D.forEach((q,i)=>{const p=((u*.95+i*.37)%1+1)%1,y="+("(1-p)*370" if up else "p*p*370")+";q.style.transform='translateY('+y+'px)';q.style.opacity=u<0?0:cl(p/.15)*cl((1-p)/.15)})})}"
SCI="{const d=el(s,'t','left:390px;top:440px;width:300px;height:300px;border-radius:150px;background:#2884FF;box-shadow:0 22px 60px rgba(5,10,35,.45)','<svg viewBox=\"-150 -150 300 300\" width=\"300\" height=\"300\"><g class=\"a\"><path d=\"M-8 10L22 -98\" stroke=\"#fff\" stroke-width=\"15\" stroke-linecap=\"round\"/><circle cx=\"-30\" cy=\"62\" r=\"27\" fill=\"none\" stroke=\"#fff\" stroke-width=\"14\"/><path d=\"M-8 10L-20 37\" stroke=\"#fff\" stroke-width=\"14\"/></g><g class=\"b\"><path d=\"M8 10L-22 -98\" stroke=\"#fff\" stroke-width=\"15\" stroke-linecap=\"round\"/><circle cx=\"30\" cy=\"62\" r=\"27\" fill=\"none\" stroke=\"#fff\" stroke-width=\"14\"/><path d=\"M8 10L20 37\" stroke=\"#fff\" stroke-width=\"14\"/></g></svg>');const a=d.querySelector('.a'),b=d.querySelector('.b');an.push(t=>{const u=t-R(.1),w=9*Math.abs(Math.sin(Math.max(0,u)*7));a.setAttribute('transform','rotate('+w+')');b.setAttribute('transform','rotate('+(-w)+')');d.style.opacity=cl(u/.08);d.style.transform='scale('+(1+.5*Math.exp(-Math.max(0,u)*9))+')'})}"
if __name__=='__main__':
 # 175: عكاظ 31 مايو 2026 (رخام تاسوس، 5 سم، يمتص الرطوبة ليلاً ويطلقها نهاراً، من جزيرة تاسوس اليونانية)، وسبق (لا أجهزة تبريد تحت الأرض)
 MK('175',[
  C(2.6,('pxn/m1.mp4',0),'الشمس *تحرق','وأرض الحرم باردة!',(.12,.55,1.15,1.45,1.75),'Scorching sun, yet a cool floor',tr='h',mv='none',top=1,fx=[('boomcin',.12,.85),('hit',1.75,.7)]),
  C(1.9,('pxn/sun.mp4',0),'ليش ما *تحرقك؟',None,(.12,.45,.7),"Why doesn't it burn your feet?",tr='x',fx=[('boomtight',.7,.8)]),
  C(2.1,('pxn/35202027.mp4',1.2),'فيه تكييف','*تحت *الأرض؟',(.12,.45,.95,1.2),'Is there cooling under the floor?',tx='side',mv='pull',fx=[('ris1',.5,.35),('hit',1.2,.5)]),
  C(2.4,('pxn/m2.mp4',.2),'لا! السر','في *الرخام',(.12,.6,1.0,1.2),'No! The secret is the marble',tr='x',mv='none',top=1,fx=[('boombig',.12,.85),('hit',1.2,.6)]),
  C(2.4,('pxn/par.mp4',.3),'رخام *تاسوس','يجي من اليونان',(.12,.55,1.15,1.45,1.65),'Thassos marble, from Greece',tx='box',tr='f',fx=[('tog',.12,.5),('tap',1.15,.5)]),
  C(2.2,('n7/raw/19.mp4',5.2),'سماكته','*5 *سنتي',(.12,.7,1.0),'5 cm thick',tx='rise',tr='u',mv='none',js=SLAB,fx=[('boommetal',.3,.7),('hit',.7,.5)]),
  C(2.4,('pxn/35189259.mp4',1),'بالليل يمتص','*الرطوبة',(.12,.6,1.15),'At night it absorbs moisture',tr='d',js=DROP(0),fx=[('whlow',.1,.4),('hit',1.15,.5)]),
  C(2.5,('n7/raw/17.mp4',0),'وبالنهار يطلّعها','*ويبقى *بارد',(.12,.65,1.3,1.6),'By day it releases it and stays cool',tr='i',js=DROP(1),fx=[('ris1',.4,.35),('boomcin',1.3,.75)])],
  ('أرسلها *لأهلك','قبل العمرة'),'Send it to your family before Umrah',(0,1.2,'ليش أرض الحرم','باردة؟',150,230,1130),('mz/bk.wav',0,4.73),blur=())
 # 176: عكاظ 16 أغسطس 2026 (عربات التحلل من النسك المجانية، عند باب المروة، على مدار الساعة، للرجال والنساء)
 MK('176',[
  C(2.6,('pxn/k1.mp4',.3),'حلاقة *مجاناً','عند الحرم!',(.12,.55,1.2,1.4),'Free haircut at the Haram!',tr='h',fx=[('shut',.12,.7),('hit',.55,.7),('shut',.95,.4)]),
  C(2.2,('pxn/m1.mp4',.4),'خلصت الطواف','*والسعي؟',(.12,.55,1.2),"Finished tawaf and sa'i?",tx='side',tr='w',mv='none',top=1,fx=[('swup',.1,.4),('hit',1.2,.5)]),
  C(1.9,('pxn/35189223.mp4',1),'لا تدوّر','*حلاق',(.12,.4,.85),'No need to look for a barber',tr='x',fx=[('boomtight',.85,.8)]),
  C(2.5,('pxn/35155761.mp4',1),'روح عند','*باب *المروة',(.12,.45,.9,1.2),'Go to Al-Marwa gate',tx='box',tr='f',fx=[('tog',.12,.5),('boomcin',1.2,.75)]),
  C(2.5,('n7/raw/20.mp4',5.5),'فيه عربات','*حلق *وتقصير',(.12,.4,1.0,1.4),'Carts for shaving or trimming hair',tr='w',js=SCI,fx=[('shut',.2,.5),('hit',1.0,.6)]),
  C(2.0,('pxn/k2.mp4',.2),'للرجال','*والنساء',(.12,.75),'For men and women',tx='rise',tr='f',mv='pull',fx=[('tap',.12,.5),('hit',.75,.6)]),
  C(2.3,('pxn/35189259.mp4',4),'وعلى مدار','*الساعة',(.12,.5,.95),'24 hours a day',tr='d',mv='push',fx=[('clock',.1,.6,0),('clock',.5,.6,1),('hit',.95,.7)])],
  ('احفظها','*لعمرتك'),'Save it for your Umrah',(0,1.6,'حلاقة مجاناً','عند الحرم!',165,190,1180),('mz/42.wav',18.74,19.95),blur=())

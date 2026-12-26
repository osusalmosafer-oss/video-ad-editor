import sys;sys.path.insert(0,'kit');from gen import *;import json
# 99: مين يصلي بك هذا الأسبوع؟ (جدول رئاسة الشؤون الدينية، 18 إلى 24 رجب 1448). لكل أسبوع: غيّر HR وMD والتاريخ
PR=['الفجر','الظهر','العصر','المغرب','العشاء'];HR=['الوليد الشمسان','أسامة خياط','ماهر المعيقلي','عبدالرحمن السديس','بندر بليلة'];MD=['صالح المغامسي','عبدالله القرافي','محمد برهجي','خالد المهنا','أحمد الحذيفي'];DT='18 إلى 24 رجب 1448هـ'
D1=[2.1]*5;D2=[2.1]*5;OFF=.25   # تُستبدل بتوقيت مازن
def IM(m,i,n,a=.12,b=.75):
    dots=''.join(f'<span style="flex:1;text-align:center;font-size:44px;font-weight:{900 if k==i else 700};color:{"#fff" if k==i else "#7F8DBE"};background:{"#2884FF" if k==i else "transparent"};border-radius:40px;padding:6px 0 16px">{p}</span>' for k,p in enumerate(PR))
    z=150 if len(n)<15 else 128
    return f"""chip(s,965,'المسجد {"الحرام" if m==0 else "النبوي"}',R({.0 if i else .05}),99,{{w:560,h:104,z:60}});words(s,1085,150,[['{PR[i]}',R({a}),B]]);words(s,1300,66,[['الشيخ',R({b-.1:.2f})]]);words(s,1395,{z},{json.dumps([[w,round(b+j*.14,2)] for j,w in enumerate(n.split(' '))],ensure_ascii=False)}.map(w=>[w[0],R(w[1])]));el(s,'t','left:60px;top:1655px;width:960px;display:flex;direction:rtl','{dots}')"""
row=lambda i:f"""{{const g=el(s,'t','left:50px;top:{715+i*166}px;width:980px;height:148px;display:flex;direction:rtl;align-items:center;border-radius:34px;background:rgba(255,255,255,.08)','<span style="flex:1;text-align:center;min-width:0;font-size:{40 if len(HR[i])>15 else 47}px;font-weight:800;color:#fff;white-space:nowrap">{HR[i]}</span><span style="width:176px;text-align:center;font-size:46px;font-weight:900;color:#fff;background:#2884FF;border-radius:30px;padding:16px 0 28px">{PR[i]}</span><span style="flex:1;text-align:center;min-width:0;font-size:{40 if len(MD[i])>15 else 47}px;font-weight:800;color:#fff;white-space:nowrap">{MD[i]}</span>');an.push(t=>{{const q=cl((t-R({.25+i*.1:.2f}))/.35),e=1-Math.pow(1-q,3);g.style.opacity=e;g.style.transform='translateY('+(1-e)*50+'px)'}})}}"""
TAB="""{const d=el(s,'t','left:0;top:0;width:1080px;height:1920px;background:rgba(16,22,56,.86)');s.prepend(d)}words(s,400,104,[['أئمة',R(.1)],['هذا',R(.18)],['الأسبوع',R(.26),B]]);words(s,525,52,[['"""+DT+"""',R(.35)]]);el(s,'t','left:50px;top:625px;width:980px;display:flex;direction:rtl;font-size:50px;font-weight:900;color:#6FD0FF','<span style="flex:1;text-align:center">المسجد الحرام</span><span style="width:176px"></span><span style="flex:1;text-align:center">المسجد النبوي</span>');"""+';'.join(row(i) for i in range(5))+""";chip(s,1575,'صوّر الشاشة واحفظها',R(.9),99,{w:620,h:108,z:58,blue:1});el(s,'t','left:0;top:1712px;width:1080px;text-align:center;font-size:38px;font-weight:600;color:#BFD0F5','المصدر: رئاسة الشؤون الدينية، والجدول قابل للتغيير')"""
HK="""words(s,1040,170,[['مين',R(.08)],['يصلي',R(.25)],['بك',R(.5)]]);words(s,1270,190,[['هذا',R(1.0)],['الأسبوع؟',R(1.2),B]]);chip(s,1560,'"""+DT+"""',R(1.6),99,{w:700,h:110,z:60,blue:1})"""
# توقيت مازن: كل سطر [بداية، نهاية، بداية الوقفة، نهاية الوقفة]
V=json.load(open('mz/99.json'));F='mz/99.wav';mz=[];BL=lambda q:[q[0],q[1]]
def LN(k,sc,ld=.1):
    a,b,p,q=V[k]
    if q-p>.12:mz.extend([(F,a,p,sc,ld),(F,q,b,sc,round(ld+p-a+.08,3))]);return round(ld+(p-a)+.08+(b-q),3),round(ld+(p-a)+.08,3)
    mz.append((F,a,b,sc,ld));return round(ld+b-a,3),round(ld+.62,3)
def TT(m):return f"""words(s,1080,130,[['في' if 0 else '{"في" if m==0 else "وفي"}',R(.08)],['المسجد',R(.3)]]);words(s,1270,230,[['{"الحرام" if m==0 else "النبوي"}',R(.72),B]])""".replace("'في' if 0 else ","")
SC=[];e,_=LN(0,0);SC.append(S(round(e+.12,2),('im/h5.mp4',0,round(e+.65,2)),js=HK,hits=[.1,1.2],room='haram',z=(1,1.0)))
for m,N,t in ((0,HR,1),(1,MD,7)):
    c='h' if m==0 else 'n';e,_=LN(t,len(SC),.08);SC.append(S(round(e+.06,2),(f'im/{"t0" if m==0 else "n3"}.mp4',.0,round(e+.59,2)),js=TT(m),hits=[.72],room='haram',tr='z',z=(1,1.0)))
    for i in range(5):
        e,q=LN(t+1+i,len(SC),.1);D=round(e+.1,2);SC.append(S(D,(f'im/{c}{i+1}.mp4',0,round(D+.53,2)),js=IM(m,i,N[i],.1,round(q+.12,2)),hits=[.1,q],room='haram',tr='h',z=(1,1.0)))
LN(13,len(SC),.12);SC.append(S(3.3,('nc/raw/50.mp4',11,3.83),js=TAB,hits=[.25],room='haram',tr='z'))
A0,A1=2.18,4.73;mz.append(('mz/bk.wav',A0,A1,len(SC),.12))
film('99',SC,('أرسلها للي','*بيصلي في الحرم'),cover=(2,.9,'مين يصلي بك','هذا الأسبوع؟',170,170,1100),blur=(13,),endd=3.3,endw=(.05,.2,.35,.5,.65),mz=mz)

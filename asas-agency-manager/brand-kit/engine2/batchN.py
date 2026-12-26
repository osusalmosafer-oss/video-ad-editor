import sys;sys.path.insert(0,'kit');from gen import *;import json
# مقاطع جديدة على نمط الأعلى مشاهدة في الحساب (26 ديسمبر 2026): كيف توصل، كم دقيقة، والأقرب
def CNT(lbl,to,unit,note,y=470):
    "عداد يصعد حتى الرقم. to بالثواني (mm:ss) أو دقايق"
    f="(v=>Math.floor(v/60)+':'+String(Math.floor(v%60)).padStart(2,'0'))" if to>60 else "(v=>String(Math.round(v)))"
    return f"""topS(s,R(-.2),99);{{const d=el(s,'t','left:0;top:0;width:1080px;height:1180px;background:linear-gradient(rgba(10,18,48,.88),rgba(10,18,48,.78) 72%,rgba(10,18,48,0))');s.prepend(d);an.push(t=>d.style.opacity=io((t-R(-.1))/.3))}}chip(s,320,'{lbl}',R(.12),99,{{w:560,h:132,z:78,blue:1}});
{{const n=el(s,'t','left:0;top:{y}px;width:1080px;text-align:center;font-size:300px;font-weight:900;line-height:1.05;color:#fff;direction:ltr;text-shadow:0 10px 40px rgba(5,10,35,.7)','0'),f={f};an.push(t=>{{const u=cl((t-R(.4))/1.1),e=1-Math.pow(1-u,3);n.textContent=f({to}*e);n.style.opacity=t<R(.4)?0:1;const p=t>R(1.5)?1+.09*Math.exp(-(t-R(1.5))*9):1;n.style.transform='scale('+p+')'}})}}
words(s,{y+310},100,[['{unit}',R(1.5)]]);sc2(s,R(-.2),99,1440);words(s,1500,76,{json.dumps([[w,0] for w in note.split()],ensure_ascii=False)}.map((w,i)=>[w[0],R(1.7)+i*.12]))"""
def PINJS(file,names,TS,END,hook=''):
    F=json.dumps(json.load(open(file)),separators=(',',':'))
    return f"""const FL={F},NM={json.dumps(names,ensure_ascii=False)},TS={json.dumps(TS)},EN={END};{hook}
{{const d=el(s,'t','left:0;top:1130px;width:1080px;height:790px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.74) 42%,rgba(10,18,48,.9))');s.prepend(d)}}
NM.map((n,i)=>{{const g=el(s,'t','left:-70px;top:-180px;width:140px;height:186px;transform-origin:70px 184px;z-index:'+(20-i),'<svg width="140" height="186" viewBox="0 0 120 160"><path d="M60 158C60 158 114 96 114 58A54 54 0 0 0 6 58C6 96 60 158 60 158Z" fill="#2884FF" stroke="#fff" stroke-width="8"/></svg><div style="position:absolute;left:0;top:26px;width:140px;text-align:center;font-size:78px;line-height:84px;font-weight:1000">'+(i+1)+'</div>');
an.push(t=>{{const q=FL[Math.min(FL.length-1,Math.max(0,Math.round((t-R(0))*60)))][i],a=R(TS[i])+.1,k=t<a?0:bk((t-a)/.3);g.style.opacity=t<a?0:1;g.style.transform='translate('+q[0]+'px,'+q[1]+'px) scale('+(t>R(EN)?.8:1.2)*k+')'}});
const w=hide(words(s,1330,n.length>10?140:190,n.split(' ').map((x,j)=>[x,R(TS[i])+.12+j*.12])),(i<NM.length-1?R(TS[i+1]):R(EN))-.1)}})"""
def T_(s,*wt):s['wt']=wt;return s
# 90: كم دقيقة فعلاً؟
film('90',[S(3.2,('hc/raw/09.mp4',37.4,2.9),'«قريب من الحرم»','كم *يعني؟',z1=140,z2=200,at=.2,room='hc_win'),
 S(2.0,('n7/raw/07.mp4',.3,2.5),'حسبناها لك','*بالدقايق',z1=150,z2=190,at=.2,room='haram',tr='z'),
 S(3.6,('lib/f90.mp4',0,4.1),js=CNT('أنجم',3,'دقايق','إلى بداية ساحات الحرم'),hits=[.12,1.5],room='haram',tr='z',z=(1,1.0)),
 S(3.6,('cn/raw/04.mp4',2.6,4.13),js=CNT('كونراد',220,'دقيقة وثانية','من المصعد إلى الساحات'),hits=[.12,1.5],room='cn_street',tr='h'),
 S(3.6,('vo/raw/46.mp4',12.3,3.3),js=CNT('فوكو',19,'دقيقة','مشي على أرض مستوية'),hits=[.12,1.5],room='vo_street',tr='h'),
 S(3.4,('n8/raw/11.mp4',5.5,4.4),'لا تسأل كم متر','اسأل *كم *دقيقة',z1=130,z2=165,at=.2,room='dj_corr',tr='v')],
 ('فندقك كم *دقيقة؟','اكتب اسمه'),cover=(2,2.6,'كم دقيقة؟','من فندقك للحرم',210,140,1180))
# 91: أقرب 4 فنادق في جبل عمر
film('91',[S(14.4,('lib/f91.mp4',0,14.69),js=PINJS('lib/f91.mp4.json',['أجنحة هيلتون','حياة ريجنسي','كونراد','جميرا'],[2.7,4.9,7.1,9.3],11.5,"hide(words(s,1230,150,[['أقرب',R(.2)],['4',R(.4),B],['فنادق',R(.55),B]]),R(2.55));hide(words(s,1440,120,[['للحرم',R(.85)],['في',R(1.0)],['جبل',R(1.1)],['عمر',R(1.25)]]),R(2.55));words(s,1330,150,[['أي',R(12.0)],['واحد',R(12.15)]]);words(s,1530,150,[['سكنت؟',R(12.4),B]]);"),hits=[.2,2.8,5.0,7.2,9.4,12.0],room='haram',z=(1,1.0))],
 ('أرسل لنا','*تاريخ وصولك'),cover=(0,12.9,'أقرب 4 فنادق','للحرم في جبل عمر',170,124,1180))
# 92: ساكن في كونراد؟
N_=lambda n:"topS(s,R(-.2),99);bigN(s,170,'%s',R(.12),99,300,B)"%n
film('92',[S(2.75,('rm/g4.mp4',0,3.04),'ساكن في كونراد؟','ما تحتاج *سيارة',z1=130,z2=140,at=.2,room='cn_street',z=(1,1.0)),
 T_(S(2.2,('rm/ph.mp4',0,2.73),'*صيدلية','يمين البوابة',z1=200,z2=130,at=.15,js=N_('1'),hits=[.12],room='cn_street',tr='v',z=(1,1.0)),.08,.4,.55),
 T_(S(2.15,('rm/js.mp4',0,2.68),'*قهوة وعصير','بعد البوابة',z1=170,z2=130,at=.15,js=N_('2'),hits=[.12],room='mall2',tr='v',z=(1,1.0)),.08,.2,.42,.55),
 T_(S(2.1,('rm/tm.mp4',0,2.63),'*تمور *وهدايا','الدور الثاني',z1=170,z2=130,at=.15,js=N_('3'),hits=[.12],room='mall2',tr='v',z=(1,1.0)),.08,.2,.42,.55),
 T_(S(2.35,('rm/ms.mp4',0,2.88),'*مصلى *نساء','الدور الثاني',z1=180,z2=130,at=.15,js=N_('4'),hits=[.12],room='mall2',tr='v',z=(1,1.0)),.08,.2,.42,.55),
 S(2.25,('rm/rs2.mp4',0,2.78),'مطعم *الرومانسية','الدور الثالث',z1=130,z2=130,at=.15,js=N_('5'),hits=[.12],room='mall2',tr='v',z=(1,1.0)),
 S(3.0,('cn/raw/04.mp4',3.6,3.53),'والحرم؟','*3 *دقايق *و40 *ثانية',z1=190,z2=112,at=.15,room='cn_street',tr='z')],
 ('أرسلها للي','*ساكن في جبل عمر'),cover=(0,2.6,'ساكن في كونراد؟','كل شي تحتك',130,170,1180))
# 93: تخيّل تاخذ أمك
film('93',[S(3.0,('fm/src/10.mp4',.3,3.3),'تخيّل','تاخذ *أمك *للحرم',z1=200,z2=130,at=.3,room='dj_corr'),
 S(2.4,('fm/src/02.mp4',0,2.93),'وتفتح *الباب',z1=165,at=.3,room='dj_room',tr='h'),
 S(2.4,('fm/src/02.mp4',3.0,2.93),'وتروح *للشباك',z1=155,at=.3,room='dj_room',tr='c'),
 S(2.9,('fm/src/02.mp4',6.0,3.4),'وتشوف..',z1=210,at=1.1,js="chip(s,1720,'الإطلالة حسب الغرفة',R(1.4),99,{w:560,h:90,z:46})",room='dj_room',tr='c'),
 S(3.4,('fm/src/11.mp4',12.6,3.93),js="topS(s,R(-.2),99);words(s,330,230,[['الكعبة',R(.35),B]])",hits=[.35],room='dj_room',tr='z',g='r',z=(1,1.06))],
 ('مين بتاخذه','*معك؟'),cover=(4,1.2,'تخيّل أمك','تشوف هذا من الشباك',190,112,1230))
# 94: طاولة تطل على ساحات الحرم (نمط مصلى برج الساعة والكافيهات المطلة)
film('94',[S(2.6,('n6/raw/08.mp4',13.9,2.95),'طاولة تطل','على *ساحات *الحرم',z1=175,z2=140,at=.15,room='mall2',g='h',z=(1.0,1.1)),
 S(2.1,('n6/raw/14.mp4',.2,2.6),'وبدون ما','*تحجز *غرفة',z1=160,z2=180,at=.15,room='mall2',tr='c',g='h'),
 T_(S(2.4,('rm/hy3.mp4',0,2.93),'ادخل من بوابة','*حياة *ريجنسي',z1=150,z2=170,at=.12,js=N_('1'),hits=[.12],room='cn_street',tr='z',z=(1,1.0)),.05,.15,.25,.45,.6),
 T_(S(1.9,('n6/raw/05.mp4',.05,2.4),'اطلع','*الدور *الرابع',z1=190,z2=165,at=.12,js=N_('2'),hits=[.12],room='mall2',tr='v'),.08,.3,.42),
 T_(S(2.7,('n6/raw/08.mp4',2.2,3.2),'جلسات *المطاعم','خذ طاولة الشباك',z1=145,z2=130,at=.12,js=N_('3'),hits=[.12],room='mall2',tr='v'),.08,.2,.6,.72,.84),
 S(2.8,('n6/raw/08.mp4',10.8,3.1),'اجلس','*وشوف',z1=190,z2=210,at=.3,room='mall2',tr='z',g='h',z=(1.0,1.08))],
 ('أرسلها للي','*رايح معك'),cover=(0,1.9,'طاولة تطل','على ساحات الحرم',190,140,1180))
# 95: نسيت ثوبك؟
film('95',[S(2.5,('n5/raw/17.mp4',0,3.0),'نسيت *ثوبك؟','لا تشيل هم',z1=165,z2=150,at=.15,room='mall2'),
 S(1.9,('n5/raw/08.mp4',2.4,2.4),'كله داخل','*مول جبل عمر',z1=170,z2=150,at=.15,room='mall2',tr='z'),
 S(2.0,('n5/raw/17.mp4',4.2,2.5),'*ثياب','الدور الثالث',z1=220,z2=130,at=.12,js=N_('1'),hits=[.12],room='mall2',tr='v'),
 S(2.4,('n5/raw/11.mp4',2.95,2.93),'*سوبرماركت','وصيدلية جنبه',z1=165,z2=130,at=.12,js=N_('2'),hits=[.12],room='mall2',tr='v'),
 T_(S(2.1,('rm/tm.mp4',0,2.63),'*تمور *وهدايا','بوابة 3',z1=170,z2=130,at=.12,js=N_('3'),hits=[.12],room='mall2',tr='v',z=(1,1.0)),.08,.2,.42,.55),
 S(2.0,('n5/raw/06.mp4',.2,2.6),'*عطور','الدور الأول',z1=220,z2=130,at=.12,js=N_('4'),hits=[.12],room='mall2',tr='v')],
 ('أرسلها للي','*ينسى دايم'),cover=(0,1.5,'نسيت ثوبك؟','كله في مول جبل عمر',180,124,1180))

import sys;sys.path.insert(0,'kit');from gen import *;import json
# مسجد التنعيم (لقطات المالك nc، 26 ديسمبر 2026)
def T_(s,*wt):s['wt']=wt;return s
N_=lambda n:"topS(s,R(-.2),99);bigN(s,170,'%s',R(.12),99,300,B)"%n
def SKY(file):
    F=json.dumps(json.load(open(file)),separators=(',',':'))
    return f"""const FL={F};{{const d=el(s,'t','left:0;top:1130px;width:1080px;height:790px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.74) 42%,rgba(10,18,48,.9))');s.prepend(d)}}
[['الحرم',.55],['التنعيم',1.35]].map((n,i)=>{{const g=el(s,'t','left:-150px;top:-250px;width:300px;height:250px;transform-origin:150px 250px;z-index:20','<div style="position:absolute;left:0;top:0;width:300px;text-align:center"><span style="display:inline-block;background:'+(i?'#2884FF':'#fff')+';color:'+(i?'#fff':'#1F2449')+';border-radius:40px;padding:4px 30px 14px;font-size:56px;line-height:72px;font-weight:900">'+n[0]+'</span></div><svg style="position:absolute;left:100px;top:112px" width="100" height="136" viewBox="0 0 120 160"><path d="M60 158C60 158 114 96 114 58A54 54 0 0 0 6 58C6 96 60 158 60 158Z" fill="#2884FF" stroke="#fff" stroke-width="8"/><circle cx="60" cy="58" r="20" fill="#fff"/></svg>');
an.push(t=>{{const q=FL[Math.min(FL.length-1,Math.max(0,Math.round((t-R(0))*60)))][i],a=R(n[1]),k=t<a?0:bk((t-a)/.3);g.style.opacity=t<a?0:1;g.style.transform='translate('+q[0]+'px,'+q[1]+'px) scale('+k+')'}})}});
hide(words(s,1330,150,[['من',R(.25)],['مسجد',R(.4)]]),R(3.3));hide(words(s,1520,190,[['التنعيم',R(.6),B]]),R(3.3));
words(s,1330,170,[['7',R(4.9),B],['كيلو',R(5.0),B],['ونص',R(5.15),B]]);words(s,1530,120,[['تقريباً',R(5.35)],['عن',R(5.5)],['الحرم',R(5.6)]])"""
film('96',[T_(S(2.7,('nc/raw/24.mp4',.6,3.23),'وأنت في *مكة','من وين *تحرم؟',z1=170,z2=170,room='haram'),.12,.3,.42,.8,.95,1.1),
 S(6.9,('lib/f96.mp4',0,7.4),js=SKY('lib/f96.mp4.json'),hits=[.55,1.35,4.9],room='haram',tr='z',z=(1,1.0)),
 T_(S(2.8,('nc/raw/25.mp4',10.7,3.1),'مسجد أم المؤمنين','*عائشة رضي الله عنها',z1=130,z2=106,room='haram',tr='z'),.1,.2,.35,.6,.75,.85,.95),
 T_(S(3.1,('nc/sg.mp4',0,3.63),'ليش؟ لأنه خارج','*حدود *الحرم',z1=130,z2=175,room='haram',tr='h',z=(1,1.0)),.1,.6,.75,1.0,1.15),
 T_(S(2.1,('nc/raw/22.mp4',5.2,2.63),'مواقف *سيارات','جنب المسجد',z1=140,z2=130,js=N_('1'),hits=[.12],room='haram',tr='v'),.1,.25,.45,.58),
 T_(S(2.4,('nc/raw/01.mp4',1.2,2.93),'*اغتسل','الدورات فيها دش',z1=210,z2=130,js=N_('2'),hits=[.12],room='dj_corr',tr='v'),.1,.4,.55,.68),
 T_(S(2.2,('nc/raw/17.mp4',.2,2.73),'*صلِّ','في المسجد',z1=220,z2=140,js=N_('3'),hits=[.12],room='dj_corr',tr='v'),.1,.4,.52),
 T_(S(3.0,('nc/raw/18.mp4',.6,3.53),'انوِ ولبِّ','*لبيك *اللهم *عمرة',z1=170,z2=140,js=N_('4'),hits=[.12],room='haram',tr='v'),.1,.3,.8,1.0,1.2),
 T_(S(2.9,('nc/raw/32.mp4',3.4,3.43),'وارجع *للحرم','بباص حافلات مكة',z1=150,z2=124,js=N_('5'),hits=[.12],room='haram',tr='v'),.1,.3,.6,.72,.85),
 T_(S(2.3,('nc/raw/11.mp4',2.6,2.83),'التذكرة','من *عند *الباصات',z1=180,z2=140,room='haram',tr='h'),.1,.4,.52,.65)],
 ('احفظها','*لعمرتك الجاية'),cover=(0,1.6,'من وين تحرم','وأنت في مكة؟',170,140,1180),blur=(2,6,7,8))

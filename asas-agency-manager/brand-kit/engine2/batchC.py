import sys;sys.path.insert(0,'kit');from gen import *;import json
def duel(name,title,a,b,room,tr='v',d=3.4):
    return S(d,(f'spl/{name}.mp4',0,d+.45),js=f"chip(s,60,'{a}',R(.1),99,{{w:560,h:104,z:56,dx:-190}});chip(s,1745,'{b}',R(.1),99,{{w:560,h:104,z:56,dx:0}});chip(s,885,'{title}',R(.35),99,{{w:560,h:156,z:92,blue:1}})",hits=[.35],room=room,tr=tr,z=(1,1.0))
A,B2='هيلتون المؤتمرات','دبل تري جبل عمر'
def loc58():
    F=json.dumps(json.load(open('lib/m58.mp4.json')),separators=(',',':'))
    js="const F="+F+""",NS='http://www.w3.org/2000/svg';chip(s,300,'الموقع',R(.3),99,{w:560,h:156,z:92,blue:1});
const sv=el(s,'t','left:0;top:0;width:1080px;height:1920px','<svg width="1080" height="1920" viewBox="0 0 1080 1920">'+['#fff','#2884FF'].map(c=>'<path pathLength="1" fill="none" stroke="rgba(10,18,48,.55)" stroke-width="26" stroke-linecap="round"/><path pathLength="1" fill="none" stroke="'+c+'" stroke-width="14" stroke-linecap="round"/>').join('')+'</svg>');const pa=[...sv.querySelectorAll('path')];
const mk=(x,c,w)=>el(s,'t','left:0;top:0;width:'+w+'px;height:84px;border-radius:42px;background:'+c+';color:'+(c=='#fff'?'#1F2449':'#fff')+';font-size:46px;font-weight:900;line-height:84px;text-align:center;box-shadow:0 8px 26px rgba(5,10,35,.5)',x),dt=c=>el(s,'t','left:-23px;top:-23px;width:46px;height:46px;border-radius:50%;background:'+c+';border:7px solid #fff;box-shadow:0 4px 18px rgba(5,10,35,.7)');
const L=[mk('هيلتون المؤتمرات','#2884FF',430),mk('دبل تري','#fff',240),mk('ساحات الحرم','#1F2449',330)],Dn=[dt('#2884FF'),dt('#1F2449'),dt('#6FD0FF')],OF=[[-150,110],[-120,-150],[-70,-150]],T0=[1.3,1.65,2.05];
an.push(t=>{const f=F[Math.min(F.length-1,Math.max(0,Math.round((t-R(0)+.24)*60)))];for(let i=0;i<3;i++){const k=eo((t-R(T0[i]))/.35),on=t>=R(T0[i])?1:0;Dn[i].style.opacity=on;Dn[i].style.transform='translate('+f[i][0]+'px,'+f[i][1]+'px) scale('+(.4+.6*k)+')';L[i].style.opacity=k*on;L[i].style.transform='translate('+(f[i][0]+OF[i][0])+'px,'+(f[i][1]+OF[i][1]+(1-k)*24)+'px)'}
[[1,-150],[0,40]].forEach(([i,b],q)=>{const a=f[i],e=f[2],g=eo((t-R(2.5+q*.35))/.8),d='M'+a[0]+' '+a[1]+' Q'+(a[0]+e[0])/2+' '+((a[1]+e[1])/2+b)+' '+e[0]+' '+e[1];for(const h of[pa[q*2],pa[q*2+1]]){h.setAttribute('d',d);h.style.strokeDasharray='1';h.style.strokeDashoffset=1-g;h.style.opacity=t>=R(2.5+q*.35)?1:0}})});
sc2(s,R(3.3),99,1290);words(s,1300,130,[['هيلتون',R(3.6)],['أقرب',R(3.85),B]]);words(s,1490,96,[['لساحات',R(4.1)],['الحرم',R(4.25)]])"""
    return S(5.2,('lib/m58.mp4',0,5.73),js=js,hits=[.3,1.3,1.65,2.05,3.6],room='hc_win',tr='z',z=(1,1.0))
film('58',[S(3.2,('spl/58view.mp4',0,3.6),js="bigN(s,780,'مين يفوز؟',R(.4),99,190)",hits=[.4],room='hc_win'),
 duel('58bed','السرير',A,B2,'hc_room'),duel('58bath','الحمام',A,B2,'cn_bath'),duel('58sit','الجلسة',A,B2,'hc_suite'),duel('58view','الإطلالة',A,B2,'hc_win','z'),loc58()],
 ('فوق *ولا *تحت؟','صوّت بالتعليقات'),cover=(4,1.5,'مين يفوز؟','المؤتمرات ولا دبل تري',180,100,775))
film('61',[S(3.6,('hc/raw/09.mp4',38.0,2.4),'«إطلالة حرم»','يعني تشوف *الكعبة؟',z1=150,z2=126,room='hc_win'),
 S(2.4,('n4/raw/07.mp4',8.6,3.2),'مو *شرط!',z1=230,room='cn_suite',tr='z'),
 S(3.4,('n8/raw/10.mp4',47.5,5.0),'غالباً تشوف','*الساحات *والمبنى',z1=160,z2=140,room='dj_room',tr='v'),
 S(3.8,('fm/src/11.mp4',16.8,4.33),js="topS(s,R(-.2),99);{const d=el(s,'t','left:0;top:0;width:1080px;height:900px;background:linear-gradient(rgba(10,18,48,.82),rgba(10,18,48,.55) 62%,rgba(10,18,48,0))');s.prepend(d);an.push(t=>d.style.opacity=io((t-R(-.1))/.3))}words(s,270,150,[['تبغى',R(.4)],['الكعبة؟',R(.6),B]]);words(s,470,100,[['لازم',R(1.0)],['يكون',R(1.15)],['مكتوب',R(1.3)]]);chip(s,650,'Kaaba View',R(1.6),99,{ltr:1,z:88,h:150,w:740,blue:1})",hits=[.4,1.0,1.6],room='cn_suite',tr='v',g='r',z=(1,1.0)),
 S(2.8,('n8/raw/11.mp4',5.5,4.4),'اسأل *قبل','ما تدفع الفرق',z1=190,z2=140,room='dj_corr')],
 ('احفظها','*قبل ما تحجز'),cover=(3,2.0,'تبغى الكعبة؟','لازم يكون مكتوب',190,112,1230))
R_=lambda n,t,src,room,tr='v',z=170:S(2.3,src,js=f"topS(s,R(-.2),99);bigN(s,170,'{n}',R(.2),99,330,B);sc2(s,R(-.2),99,1430);words(s,1430,{z},[['{t}',R(.45)]])",hits=[.2,.45],room=room,tr=tr)
film('62',[S(3.2,('n8/raw/14.mp4',2.8,4.6),'رتّبها *من *عندك','وش أهم شي بالفندق؟',z1=150,z2=116,room='dj_room'),
 R_('1','القرب',('n7/raw/07.mp4',.2,2.9),'haram'),R_('2','الإطلالة',('n8/raw/10.mp4',47.5,3.6),'dj_room'),R_('3','السرير',('hc/raw/14.mp4',2.0,2.9),'hc_room'),R_('4','السعر',('hc/raw/16.mp4',.1,3.3),'hc_lobby'),R_('5','الفطور',('stk/bf1.mp4',0,4.2),'dl_cafe')],
 ('اكتب *ترتيبك','مثال: 4 1 3'),cover=(0,2,'رتّبها!','وش أهم شي بالفندق؟',210,106,1120))
V4,V5='فوكو، 4 نجوم','كونراد، 5 نجوم'
film('63',[S(3.2,('spl/63lob.mp4',0,3.6),js="bigN(s,760,'4 ولا 5؟',R(.4),99,230)",hits=[.4],room='vo_lobby'),
 duel('63out','المدخل',V4,V5,'vo_street'),duel('63lob','اللوبي',V4,V5,'cn_lobby'),duel('63bed','الغرفة',V4,V5,'cn_room'),duel('63bath','الحمام',V4,V5,'cn_bath')],
 ('الفرق *يستاهل؟','وش رايك؟'),cover=(2,1.5,'4 ولا 5 نجوم؟','شوف الفرق بعينك',150,116,775))
film('64',[S(3.0,('n8/raw/10.mp4',31,4.5),'*3 *غلطات','تخرب سكنك',z1=200,z2=170,room='dj_corr',g='l'),
 S(3.6,('dl/raw/01.mp4',0,1.78),'فندقين *بنفس *الاسم','وما قريت الحي',z1=125,z2=140,js=N if 0 else "topS(s,R(-.2),99);bigN(s,170,'1',R(.2),99,330,B)",hits=[.2],room='vo_sign',tr='v'),
 S(3.6,('n9/raw/09.mp4',2.6,5.0),'رباعية *بسريرين','وأنتم 4 كبار',z1=140,z2=140,js="topS(s,R(-.2),99);bigN(s,170,'2',R(.2),99,330,B)",hits=[.2],room='dj_room',tr='v'),
 S(3.6,('n9/raw/13.mp4',.05,2.8),'إطلالة *جزئية','وتحسبها كاملة',z1=145,z2=140,js="topS(s,R(-.2),99);bigN(s,170,'3',R(.2),99,330,B)",hits=[.2],room='dj_room',tr='v',g='h'),
 S(2.8,('n8/raw/18.mp4',5.2,4.4),'أي وحدة','*صارت لك؟',z1=170,z2=180,room='dj_room',tr='z')],
 ('أرسلها للي','*بيحجز'),cover=(0,1.5,'3 غلطات','تخرب سكنك في مكة',200,112,1120))

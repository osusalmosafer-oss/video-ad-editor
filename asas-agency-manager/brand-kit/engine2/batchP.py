import sys;sys.path.insert(0,'kit');from gen import *
# 97: ورقان النور من داخل، بلقطات متحركة. الصوت: مازن الموجود (mz/18.wav)، بلا نقاط
def T_(s,*wt):s['wt']=wt;return s
HK="""hide(words(s,1250,180,[['كم',R(.1)],['غرفة',R(.32),B]]),R(1.42));hide(words(s,1470,140,[['في',R(.55)],['هالفندق؟',R(.72)]]),R(1.42));
{const n=el(s,'t','left:0;top:1190px;width:1080px;text-align:center;font-size:290px;font-weight:900;line-height:1.05;color:#6FD0FF;direction:ltr;text-shadow:0 10px 40px rgba(5,10,35,.7)','0');an.push(t=>{const u=cl((t-R(1.5))/1.35),e=1-Math.pow(1-u,3);n.textContent=Math.round(1386*e).toLocaleString('en-US');n.style.opacity=t<R(1.5)?0:1;const p=t>R(2.85)?1+.07*Math.exp(-(t-R(2.85))*9):1;n.style.transform='scale('+p+')'})}
words(s,1530,96,[['غرفة',R(1.7)],['وجناح',R(1.85)]]);{const d=el(s,'t','left:0;top:1000px;width:1080px;height:920px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.8) 40%,rgba(10,18,48,.92))');s.prepend(d)}"""
A0,A1=2.18,4.73
film('97',[S(3.55,('wg/f/cl/intro.mp4',0,5.5),js=HK,hits=[.1,1.5,2.85],room='cn_street',z=(1,1.0)),
 T_(S(1.75,('wr/door.mp4',0,2.28),'اختر','*وحدة',z1=200,z2=220,room='dj_corr',tr='z',z=(1,1.0)),.1,.35),
 T_(S(2.2,('wr/beds.mp4',0,2.73),'غرف لحد','*4 *أشخاص',z1=170,z2=190,room='dj_room',tr='c',z=(1,1.0)),.42,.7,.98,1.2),
 T_(S(2.2,('wr/suite.mp4',0,2.73),'وللعوائل','*غرفتين *نوم',z1=170,z2=175,room='dj_room',tr='h',z=(1,1.0)),.12,.75,1.3),
 T_(S(1.65,('wr/lobby.mp4',0,2.18),'*أكبر فندق','تابيستري',z1=170,z2=160,room='mall2',tr='v',z=(1,1.0)),.15,.45,.9),
 T_(S(1.7,('wr/cafe.mp4',0,2.23),'من هيلتون','في *العالم',z1=170,z2=190,room='mall2',tr='h',z=(1,1.0)),.05,.15,.42,.6),
 T_(S(1.2,('wr/rest.mp4',0,1.73),'*مطعم ومقهى',z1=165,room='mall2',tr='v',z=(1,1.0)),.05,.2),
 T_(S(1.3,('wr/kids.mp4',0,1.83),'ونادي *أطفال',z1=165,room='mall2',tr='v',z=(1,1.0)),.05,.2),
 T_(S(1.95,('n7/raw/07.mp4',.3,2.48),'وباص *مجاني','إلى *الحرم',z1=165,z2=200,room='haram',tr='z'),.15,.55,.95,1.1)],
 ('أرسل لنا','*تاريخ وصولك'),cover=(0,.5,'ورقان النور','كم غرفة في هالفندق؟',180,124,1180),blur=(),endd=5.0,endw=(.15,.4,.65,1.0),
 mz=[('mz/18.wav',.0,1.31,0,.08),('mz/18.wav',1.53,3.37,0,1.48),('mz/18.wav',4.18,4.94,1,.15),('mz/18.wav',6.45,7.68,2,.4),('mz/18.wav',7.87,9.53,3,.12),('mz/18.wav',10.7,13.38,4,.12),('mz/18.wav',15.12,16.66,8,.12),('mz/18.wav',16.82,18.44,9,.12),('mz/18.wav',18.55,21.16,9,1.85)])

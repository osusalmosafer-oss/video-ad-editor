import sys;sys.path.insert(0,'kit');from gen import *
# 98: ورقان النور، 4 نجوم وبسعر اقتصادي. مسودة بلا صوت، تُوقَّت على مازن بعد «ولّد»
def T_(s,*wt):s['wt']=wt;return s
ST="""{const d=el(s,'t','left:0;top:0;width:1080px;height:900px;background:linear-gradient(rgba(10,18,48,.75),rgba(10,18,48,0))');s.prepend(d);for(let i=0;i<4;i++){const a=.35+i*.24,g=el(s,'t','left:'+(782-i*188)+'px;top:470px;width:170px;height:170px;transform-origin:50% 50%','<svg width="170" height="170" viewBox="0 0 100 100" style="filter:drop-shadow(0 0 26px rgba(111,208,255,.75))"><path d="M50 6L62.9 35.2L94.7 38.5L70.9 59.8L77.6 91L50 75L22.4 91L29.1 59.8L5.3 38.5L37.1 35.2Z" fill="#6FD0FF"/></svg>');
an.push(t=>{const q=t<R(a)?0:bk((t-R(a))/.38);g.style.opacity=t<R(a)?0:1;g.style.transform='scale('+q*(1+.05*Math.sin((t-R(a))*3))+') rotate('+(1-Math.min(1,Math.max(0,(t-R(a))/.38)))*-40+'deg)'})}}"""
film('98',[T_(S(3.0,('wg/f/cl/intro.mp4',1.6,2.6),'تبغى *4 *نجوم','وبسعر *اقتصادي؟',z1=170,z2=150,js=ST,hits=[.35,.59,.83,1.07],room='cn_street',z=(1.0,1.08)),.15,.4,.6,1.45,1.7),
 T_(S(1.8,('wr/corr.mp4',0,2.33),'ورقان النور','من *هيلتون',z1=170,z2=190,room='dj_corr',tr='z',z=(1,1.0)),.1,.4,.85,1.0),
 T_(S(2.0,('wr/quad.mp4',0,2.53),'غرف لحد','*4 *أشخاص',z1=170,z2=190,room='dj_room',tr='h',z=(1,1.0)),.1,.4,.7,.9),
 T_(S(1.3,('wr/caf.mp4',0,1.83),'مطعم *ومقهى',z1=165,room='mall2',tr='v',z=(1,1.0)),.05,.25),
 T_(S(1.3,('wr/kids.mp4',0,1.83),'ونادي *أطفال',z1=165,room='mall2',tr='v',z=(1,1.0)),.05,.25),
 T_(S(2.9,('n7/raw/19.mp4',.5,3.43),'والحرم؟ باصات','*مجانية',z1=140,z2=210,js="chip(s,1215,'توديك وتجيبك',R(1.7),99,{w:520,h:104,z:60,blue:1})",room='haram',tr='z'),.1,.55,.95),
 T_(S(2.3,('wr/win.mp4',0,2.83),'وللسعر، أرسل لنا','*تاريخ *وصولك',z1=125,z2=170,room='dj_room',tr='h',z=(1,1.0)),.1,.5,.7,1.0,1.25)],
 ('ورقان النور','*4 *نجوم من هيلتون'),cover=(0,.3,'4 نجوم','وبسعر اقتصادي؟',230,150,1180),blur=(5,),endd=3.7)

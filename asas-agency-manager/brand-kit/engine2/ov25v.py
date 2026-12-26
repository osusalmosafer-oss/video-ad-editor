# يبني f25v: ov.html و conf.json و cfg.py من توقيت صوت المالك
import json,os
B='/tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad/';n=json.load(open(B+'lib/jo25vn.json'));TS,END,D=n['TS'],n['END'],n['D'];BK=17.5
F=json.dumps(json.load(open(B+'f25v/cl/fly.mp4.json')),separators=(',',':'))
b=open(B+'f25/body.js').read();b=b[b.index('s=S[0]'):];b=b[:b.index('sc2(s,12.4')]
h=f"const FLY={F},NM={json.dumps(n['NM'],ensure_ascii=False)},TS={json.dumps(TS)},END={END};\n"
b=b.replace("sc2(s,-1,2.75,1230)","sc2(s,-1,2.1,1230)").replace("[['جبل',.35],['عمر',.6,B]]),2.7)","[['جبل',.7],['عمر',1.0,B]]),2.05)").replace("[['من',.95],['فوق',1.15]]),2.7)","[['من',1.3],['فوق',1.5]]),2.05)").replace("t-2.9)/.3","t-2.0)/.3")
q=f"""sc2(s,15.7,40,1390);words(s,1390,140,[['أي',15.8],['واحد',16.02,B]]);words(s,1590,140,[['اختيارك؟',16.42]]);
s=S[1];const g2=PINS.map((p,i)=>{{const g=el(s,'t','left:-46px;top:-120px;width:92px;height:124px;transform-origin:46px 122px;z-index:'+(20-i),p.querySelector('svg').outerHTML.replace('width="140" height="186"','width="92" height="123"')+'<div style="position:absolute;left:0;top:17px;width:92px;text-align:center;font-size:51px;line-height:56px;font-weight:1000">'+(i+1)+'</div>');an.push(t=>{{const f=FLY[Math.min(FLY.length-1,Math.max(0,Math.round(t*60)))][i];g.style.transform='translate('+f[0]+'px,'+f[1]+'px)'}});return g}});
book(s,{BK});words(s,1255,96,[['وللحجز',17.7],['في',18.3],['فنادق',18.5]]);hide;words(s,1385,130,[['جبل',19.22,B],['عمر',19.46,B]]);words(s,1760,68,[['الرابط',21.64],['في',22.0],['البايو',22.2]]);
"""
H,two,E=json.load(open(B+'kit/ov2.json'));open(B+'f25v/ov.html','w').write(H+two+h+b+q+E)
json.dump(dict(D=D,cuts=[0,BK,D],hits=[.7,15.8,16.42,17.62]+[round(t+.27,2) for t in TS],big=[],foley=[],vo=[['rec/a.wav',.08,23.4,.06]],amb=[],rooms=['wind','wind'],tr=['h','c','h'],bk=True,hq=1,ambg=1.25),open(B+'f25v/conf.json','w'))
open(B+'f25v/cfg.py','w').write("S=[('cl/fly.mp4',0,1,'e',1,1),('cl/fly2.mp4',0,1,'e',1,1)]\nSTB={};TGT={};BLUR=();PH=[];PHT=(99,99)\n")
os.system(f'cp {B}kit/r2.py {B}f25v/r.py;cp {B}kit/snd3.py {B}f25v/snd.py;cp {B}vo/g/ov.js {B}f25v/;cp {B}f25/cover.png {B}f25v/')

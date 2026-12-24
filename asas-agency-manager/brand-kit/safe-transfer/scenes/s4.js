import {bg,line,pill,small,BLUE,NAVY,SKY} from './lib.js';
MOTION.scene({id:'s4',start:26.2,end:30.2,draw(t,lt,ctx){const{X,at}=ctx;bg(ctx,'navy',t);const im=ctx.img('logo'),k=at(lt,.05,.7,'expoOut'),w=400,h=w*im.height/im.width;X.save();X.globalAlpha=k;X.translate(540,215+h/2);X.scale(.94+.06*k,.94+.06*k);X.drawImage(im,-w/2,-h/2,w,h);X.restore();
 line(ctx,'اسألنا عنها كلها',860,108,.4,lt,{color:'#fff',accent:[0],acol:SKY});line(ctx,'قبل ما تحوّل لنا',1000,108,.65,lt,{color:'#fff'});small(ctx,'لحجز فندقك في مكة راسلنا على الواتساب',1130,46,1.1,lt,'#fff');
 const b=at(lt,1.25,1.7,'expoOut'),pu=1+.025*ctx.beatPulse(t,5,2);if(b>0){X.save();X.translate(540,1250);X.scale(b*pu,b*pu);X.fillStyle='#fff';X.beginPath();X.roundRect(-400,-68,800,136,68);X.fill();ctx.text(X,'+966 56 640 3938',0,28,{family:'Cairo',weight:900,size:80,color:NAVY,align:'center',dir:'ltr'});X.restore()}
 small(ctx,'الرابط في البايو',1410,50,1.7,lt,SKY)}});

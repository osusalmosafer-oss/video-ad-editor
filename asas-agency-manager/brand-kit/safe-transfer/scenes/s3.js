import {bg,line,small,check,BLUE,NAVY,SKY} from './lib.js';
const R=[['الحساب','باسم المنشأة، مو شخصي'],['السجل التجاري','عند وزارة التجارة'],['الترخيص','من وزارة السياحة'],['رقم الحجز','واتصل على الفندق'],['الإلغاء والاسترجاع','مكتوب']];
MOTION.scene({id:'s3',start:27,end:31,draw(t,lt,ctx){const{X,E,prog}=ctx;bg(ctx,'white',t);line(ctx,'تأكد قبل ما تحوّل',360,102,.05,lt,{accent:[0]});
 R.forEach((r,i)=>{const s=.25+i*.16,k=E.expoOut(prog(lt,s,s+.5));if(k<=0)return;const y=555+i*188;X.save();X.translate(515+(1-k)*(i%2?-800:800),y);X.shadowColor='rgba(31,36,73,.22)';X.shadowBlur=26;X.shadowOffsetY=12;X.fillStyle=i%2?NAVY:BLUE;X.beginPath();X.roundRect(-415,-80,830,160,42);X.fill();X.shadowColor='transparent';check(X,-328,0,46,0,prog(lt,s+.4,s+.75));
  ctx.text(X,r[0],380,-6,{family:'Cairo',weight:900,size:62,color:'#fff',align:'right'});ctx.text(X,r[1],380,54,{family:'Cairo',weight:700,size:44,color:i%2?SKY:'#E3F0FF',align:'right'});X.restore()})}});

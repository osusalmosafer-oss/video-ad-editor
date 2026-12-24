import {bg,line,BLUE,NAVY,SKY} from './lib.js';
const R=[['1','الشنطة','مجاناً 4 ساعات'],['2','الباب','1 أو 79 أو 19'],['3','الخريطة','باركود واحد'],['4','العربة','200 ريال'],['5','الأسورة','لازمة للعربة'],['6','الباص','اسأل قبل الحجز']];
MOTION.scene({id:'s8',start:31,end:34,draw(t,lt,ctx){const{X,E,prog}=ctx;bg(ctx,'white',t);line(ctx,'الستة قدامك',340,128,.1,lt,{accent:[0]});
 R.forEach((r,i)=>{const s=.25+i*.16,k=E.expoOut(prog(lt,s,s+.5)),col=i%2,row=i>>1,x=col?306:730,y=600+row*330;if(k<=0)return;const fl=Math.cos((1-k)*Math.PI*.5);X.save();X.translate(x,y+(1-k)*90);X.scale(Math.max(.02,fl),1);X.globalAlpha=Math.min(1,k*2);
  const dark=(row+col)%2;X.shadowColor='rgba(31,36,73,.25)';X.shadowBlur=30;X.shadowOffsetY=14;X.fillStyle=dark?NAVY:BLUE;X.beginPath();X.roundRect(-202,-138,404,276,44);X.fill();X.shadowColor='transparent';
  X.fillStyle='#fff';X.beginPath();X.arc(150,-78,38,0,6.3);X.fill();ctx.text(X,r[0],150,-59,{family:'Cairo',weight:900,size:52,color:dark?NAVY:BLUE,align:'center'});
  ctx.text(X,r[1],-20,-48,{family:'Cairo',weight:900,size:66,color:'#fff',align:'center',maxWidth:270});ctx.text(X,r[2],0,70,{family:'Cairo',weight:700,size:44,color:dark?SKY:'#fff',align:'center',maxWidth:380});X.restore()})}});

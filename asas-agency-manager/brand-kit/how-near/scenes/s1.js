import {bg,line,pill,BLUE,NAVY,SKY} from './lib.js';
MOTION.scene({id:'s1',start:0,end:3.5,draw(t,lt,ctx){const{X,E,prog,at}=ctx;bg(ctx,'blue',t);
 const st=E.cubicInOut(prog(lt,.25,1.35)),rel=lt>1.55?1-E.expoIn(prog(lt,1.55,1.7)):1,h=lt-1.7,sp=h>0?Math.exp(-h*5)*Math.cos(h*26)*.22:0,k=st*rel,pull=k>.9?Math.sin(lt*60)*3:0;
 X.save();X.translate(540+pull,760);X.scale(1+sp*.6,1-sp-.14*k);ctx.text.drawKashida(X,'قريب',0,60,980,{family:'Cairo',weight:900,size:300,color:'#fff',align:'center'},Math.max(0,k));X.restore();
 const w=ctx.lerp(270,470,k)*(1+sp*.5),y=960;X.save();X.fillStyle=NAVY;X.beginPath();X.roundRect(540-w,y,w*2,88,16);X.fill();X.beginPath();X.rect(540-w,y,w*2,88);X.clip();X.fillStyle='#fff';for(let i=-30;i<=30;i++){const x=540+i*w/12;X.fillRect(x-3,y,6,i%4===0?52:30)}X.restore();
 [-1,1].forEach(s=>{X.fillStyle=SKY;X.beginPath();X.roundRect(540+s*w-14,y-26,28,140,14);X.fill()});
 line(ctx,'من الحرم',1200,170,-.35,lt,{color:'#fff'});pill(ctx,'كم يعني؟',1420,130,1.85,lt,{bg:'#fff',fg:NAVY})}});

import {bg,line,pill,stage,shadow,BLUE,NAVY,SKY} from './lib.js';
import {phone} from './phone.js';
MOTION.scene({id:'s1',start:0,end:4,setup(ctx){this.st=stage(ctx);this.p=phone(ctx);this.st.add(this.p)},
draw(t,lt,ctx){const{X,E,prog}=ctx;bg(ctx,'blue',t);const hit=lt-1.85,k=lt<1.85?.92*E.cubicInOut(prog(lt,.25,1.8)):.92*(1-E.backOut?1-E.expoOut(prog(lt,1.95,2.5)):0)*(lt<2.5?1:0),sh=hit>0?Math.exp(-hit*7):0;
 X.save();X.translate(Math.sin(lt*95)*20*sh,Math.cos(lt*80)*14*sh);shadow(ctx,540,1800,300,.4);this.p.screen(lt,Math.max(0,k),hit>0?1:0);this.p.scale.setScalar(3.35*(1+.02*Math.sin(lt*2)));this.p.position.set(0,-.98,0);this.p.rotation.set(-.03,-.2+.09*lt+sh*.12*Math.sin(lt*50),-.03+.012*lt);this.st.draw(X);
 if(hit>0){const q=E.expoOut(prog(hit,0,.28)),s=2.4-1.4*q;X.save();X.translate(540,1110);X.rotate(-.14);X.scale(s,s);X.globalAlpha=q;X.shadowColor='rgba(14,20,54,.5)';X.shadowBlur=50;X.shadowOffsetY=18;X.fillStyle=NAVY;X.beginPath();X.roundRect(-330,-140,660,280,60);X.fill();X.shadowColor='transparent';X.strokeStyle='#fff';X.lineWidth=12;X.beginPath();X.roundRect(-304,-114,608,228,42);X.stroke();ctx.text(X,'وقّف!',0,62,{family:'Cairo',weight:900,size:190,color:'#fff',align:'center'});X.restore()}X.restore();
 line(ctx,'لا تحوّل ريال',315,146,-.35,lt,{color:'#fff',accent:[0],acol:NAVY});pill(ctx,'قبل ما تتأكد من 5',455,76,.55,lt,{bg:'#fff',fg:NAVY})}});

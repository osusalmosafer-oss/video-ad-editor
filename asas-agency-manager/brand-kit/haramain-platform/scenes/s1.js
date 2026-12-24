import {bg,line,pill,stage,shadow,minar,BLUE,NAVY,SKY} from './lib.js';
import {phone} from './phone.js';
MOTION.scene({id:'s1',start:0,end:3.6,setup(ctx){const s=this.st=stage(ctx);this.p=phone(ctx);s.add(this.p);this.m=[[-1.42,3.6],[1.42,3.6],[-.62,4.3],[.62,4.3]].map(([x,h])=>{const g=minar(ctx,h);g.position.set(x,0,-1.4);s.add(g);return g})},
draw(t,lt,ctx){const{X,E,prog}=ctx;bg(ctx,'blue',t);const z=E.expoIn(prog(lt,2.95,3.6));X.save();X.translate(540,1180);X.scale(1+z*1.6,1+z*1.6);X.translate(-540,-1180);shadow(ctx,540,1800,320,.4);
 this.m.forEach((g,i)=>{const k=E.expoOut(prog(lt,.35+i*.12,1.15+i*.12));g.position.y=-5.4+k*2.35;g.rotation.y=.4});this.p.screen({img:'home',y:0});this.p.scale.setScalar(3.1);this.p.position.set(0,-.98,0);this.p.rotation.set(-.04,-.28+.15*lt,0);this.st.draw(X);X.restore();
 X.globalAlpha=1-prog(lt,3,3.3);line(ctx,'الحرمين في جوالك',325,104,-.35,lt,{color:'#fff',accent:[0],acol:NAVY,out:3.05});pill(ctx,'تطبيق رسمي ومجاني',455,72,.7,lt,{bg:'#fff',fg:NAVY,out:3.05});X.globalAlpha=1}});

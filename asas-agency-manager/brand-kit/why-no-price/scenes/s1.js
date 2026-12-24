import {bg,line,pill,stage,tag,doors,shadow,NAVY,BLUE,SKY} from './lib.js';
const B=[[250,640,.0],[800,760,-.2],[210,930,.12],[850,1050,.24],[250,1230,.36],[760,1340,.48],[300,1480,.6]];
MOTION.scene({id:'s1',start:0,end:3.6,setup(ctx){this.st=stage(ctx);this.g=tag(ctx);this.st.add(this.g)},
draw(t,lt,ctx){const{X,E,prog,at}=ctx;bg(ctx,'white',t);const q=E.expoIn(prog(lt,1.15,1.5)),h=lt-1.5;
 B.forEach(([x,y,s],i)=>{const k=E.expoOut(prog(lt,s-.1,s+.35));if(k<=0||q>=1)return;const w=330,pull=q;X.save();X.translate(ctx.lerp(x,540,pull),ctx.lerp(y+(1-k)*80+Math.sin(lt*3+i)*8,1020,pull));X.scale(k*(1-pull),k*(1-pull));X.rotate((i%2?.04:-.04)+pull*2);X.shadowColor='rgba(31,36,73,.25)';X.shadowBlur=30;X.shadowOffsetY=12;X.fillStyle=i%2?NAVY:BLUE;X.beginPath();X.roundRect(-w/2,-62,w,124,[40,40,i%2?40:8,i%2?8:40]);X.fill();X.shadowColor='transparent';ctx.text(X,'كم السعر؟',0,20,{family:'Cairo',weight:900,size:60,color:'#fff',align:'center'});X.restore()});
 if(lt>1.35){const k=E.expoOut(prog(lt,1.38,1.9)),r=h>0?Math.exp(-h*5)*Math.sin(h*22)*.14:0;shadow(ctx,540,1590,260*k,.3);this.g.position.y=-.75;this.g.scale.setScalar(1.6*k+r);this.g.rotation.set(.05,(1-k)*9-.4+.45*Math.sin(lt*2),.08*Math.sin(lt*2.4));this.st.draw(X)}
 line(ctx,'كم السعر؟',390,170,-.35,lt,{accent:[1],out:1.3});line(ctx,'ليش ما نكتب',340,132,1.4,lt);line(ctx,'السعر؟',500,170,1.6,lt,{accent:[0]});
 doors(ctx,E.cubicInOut(prog(lt,3.05,3.5)))}});

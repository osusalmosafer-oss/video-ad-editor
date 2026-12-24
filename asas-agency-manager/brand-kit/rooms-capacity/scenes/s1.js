import {bg,line,pill,stage,room,iso,NAVY,BLUE} from './lib.js';
MOTION.scene({id:'s1',start:0,end:3.4,setup(ctx){const s=this.st=stage(ctx);this.a=room(ctx,5.6,3.6,{big:1,sofa:1.9});this.b=room(ctx,4,3.6);s.add(this.a);s.add(this.b);this.a.build(9);this.b.build(9)},
draw(t,lt,ctx){const{X,at}=ctx;bg(ctx,'blue',t);const k=at(lt,-.12,.42,'expoIn'),h=lt-.42,j=h>0?Math.exp(-h*6)*Math.sin(h*30)*.35:0;
 X.save();if(h>0){const q=Math.exp(-h*7)*20;X.translate(Math.sin(lt*90)*q,Math.cos(lt*70)*q)}
 const r=.12*Math.sin(lt*1.5);this.a.position.set((1-k)*2.4+j,1.85,-(1-k)*1.5);this.a.rotation.y=r+(1-k);this.b.position.set(-(1-k)*2.4-j,-2.85,(1-k)*1.5);this.b.rotation.y=-r-(1-k);[this.a,this.b].forEach(m=>m.scale.setScalar(.8));iso(this.st,.62,.55,26-.5*lt,1.1);this.st.draw(X);X.restore();
 line(ctx,'جناح ولا رباعية؟',340,122,-.35,lt,{color:'#fff'});pill(ctx,'أي وحدة تكفي 4؟',485,76,.75,lt,{bg:NAVY});
 pill(ctx,'جناح',1070,62,.5,lt,{bg:'#fff',fg:NAVY,x:200});pill(ctx,'رباعية',1510,62,.6,lt,{bg:'#fff',fg:NAVY,x:800})}});

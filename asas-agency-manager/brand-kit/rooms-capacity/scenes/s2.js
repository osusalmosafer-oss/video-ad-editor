import {bg,line,pill,small,stage,room,iso,suitcase,fall,COL,NAVY,BLUE,SKY} from './lib.js';
const P=[[-.9,.75],[.35,.9],[1.4,.35],[1.75,1.15]];
MOTION.scene({id:'s2',start:3.4,end:8,setup(ctx){const s=this.st=stage(ctx);this.g=new ctx.THREE.Group();this.r=room(ctx,5.4,3.7,{big:1,sofa:1.9});this.g.add(this.r);this.c=P.map((p,i)=>{const m=suitcase(ctx,COL[i]);this.g.add(m);return m});s.add(this.g)},
draw(t,lt,ctx){const{X}=ctx;bg(ctx,'navy',t);this.r.build(lt+.15);this.c.forEach((m,i)=>{fall(ctx,m,P[i][0],P[i][1],.65+i*.24,lt);if(i>1&&lt>2){const a=lt-2-(i-2)*.12;if(a>0){m.position.x+=a*(i===2?3.2:6);m.position.z+=a*(i===2?7:1.5);m.position.y=.05+8*a-9*a*a;m.rotation.set(a*6,a*5,a*4)}}});
 const hit=lt>2?Math.exp(-(lt-2)*7)*.12*Math.sin((lt-2)*30):0;this.g.rotation.y=.22*Math.sin(lt*.9-.6);this.g.rotation.z=hit;iso(this.st,.62,.6,24.8-.5*lt,1.7);this.st.draw(X);
 line(ctx,'جناح بغرفة نوم',360,124,.1,lt,{color:'#fff',accent:[0],acol:SKY});pill(ctx,'شخصين فقط',540,128,2.1,lt);small(ctx,'كبير، لكن مو لأربعة',1555,58,2.6,lt,'#fff')}});

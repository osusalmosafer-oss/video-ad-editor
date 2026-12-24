import {bg,line,pill,count,stage,room,iso,suitcase,fall,COL,NAVY,BLUE} from './lib.js';
const P=[[-1.1,.7],[-.25,1.05],[.6,.6],[1.35,1.05]],C=[BLUE,NAVY,BLUE,NAVY];
MOTION.scene({id:'s3',start:7,end:10,setup(ctx){const s=this.st=stage(ctx);this.g=new ctx.THREE.Group();this.r=room(ctx,4.2,3.7);this.g.add(this.r);this.c=P.map((p,i)=>{const m=suitcase(ctx,C[i]);this.g.add(m);return m});s.add(this.g)},
draw(t,lt,ctx){const{X}=ctx;bg(ctx,'white',t);this.r.build(lt+.2);const S=i=>.5+i*.27;let n=0,s=0;this.c.forEach((m,i)=>{fall(ctx,m,P[i][0],P[i][1],S(i),lt);if(lt>S(i)+.3){n=i+1;s=lt-S(i)-.3}});
 this.g.rotation.y=-.25+.16*lt;iso(this.st,.62,.6,22-.4*lt,1.75);this.st.draw(X);
 line(ctx,'الرباعية تكفي',340,120,.05,lt);count(ctx,n,s,535,290,BLUE)}});

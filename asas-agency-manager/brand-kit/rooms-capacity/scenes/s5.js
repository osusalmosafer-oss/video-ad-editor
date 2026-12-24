import {bg,line,pill,stage,room,iso,suitcase,fall,mat,box,put,NAVY,BLUE} from './lib.js';
const P=[[-1.75,.8],[-.75,1],[.85,.8],[1.85,1]];
MOTION.scene({id:'s5',start:8,end:12.4,setup(ctx){const s=this.st=stage(ctx),T=ctx.THREE;this.g=new T.Group();this.r=room(ctx,5.6,3.7,{sofa:1.2,big:0});this.g.add(this.r);this.w=new T.Group();put(this.w,box(ctx,.14,1.35,3.7,.03,mat(ctx,'#FFFFFF',{c:0,r:.7})),0,.68,0);put(this.w,box(ctx,.2,.1,3.76,.03,mat(ctx,BLUE)),0,1.38,0);this.g.add(this.w);this.c=P.map((p,i)=>{const m=suitcase(ctx,i%2?NAVY:BLUE);this.g.add(m);return m});s.add(this.g)},
draw(t,lt,ctx){const l0=lt;lt=lt-1.3;const{X,E,prog}=ctx;bg(ctx,'white',t);this.r.build(lt+1.65);const k=E.expoIn(prog(lt,.45,.8)),h=lt-.8;this.w.visible=lt>.45;this.w.position.set(.05,(1-k)*7,0);X.save();if(h>0){const q=Math.exp(-h*8)*16;X.translate(0,Math.sin(h*60)*q)}
 this.c.forEach((m,i)=>fall(ctx,m,P[i][0],P[i][1],.95+i*.16,lt));this.g.rotation.y=-.12-.1*lt*.5;iso(this.st,.42,.68,25-.3*lt,1.75);this.st.draw(X);X.restore();
 line(ctx,'تبغون جناح لأربعة؟',350,104,.1,l0,{accent:[2],out:1.35});line(ctx,'جناح بغرفتين',350,136,.1,lt,{accent:[1]});pill(ctx,'يكفي 4',535,124,1.5,lt)}});

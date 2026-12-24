import {bg,line,pill,stage,room,iso,suitcase,fall,NAVY,BLUE,SKY} from './lib.js';
const R=[['ثنائية','شخصين',2.7,[[-.45,.8],[.55,.8]]],['ثلاثية','3 أشخاص',3.5,[[-.85,.8],[.1,.95],[1,.7]]],['رباعية','4 أشخاص',4.3,[[-1.2,.75],[-.3,1.05],[.6,.65],[1.45,1.05]]]],T0=[0,2,4];
MOTION.scene({id:'s4',start:10,end:16,setup(ctx){const s=this.st=stage(ctx),T=ctx.THREE;this.g=new T.Group();s.add(this.g);this.R=R.map(q=>{const g=new T.Group(),r=room(ctx,q[2],3.6,{sofa:1.2});g.add(r);const c=q[3].map((p,i)=>{const m=suitcase(ctx,i%2?NAVY:BLUE);g.add(m);return m});this.g.add(g);return{g,r,c}})},
draw(t,lt,ctx){const{X,E,prog}=ctx,i=lt<2?0:lt<4?1:2,u=lt-T0[i];bg(ctx,i===1?'navy':'blue',t);
 this.R.forEach((q,j)=>{q.g.visible=j===i;if(j!==i)return;const k=E.expoOut(prog(u,0,.5));if(j){q.r.build(9);q.g.scale.set(ctx.lerp(R[j-1][2]/R[j][2],1,k),1+.18*Math.sin(prog(u,0,.4)*Math.PI),1)}else{q.r.build(u+.2);q.g.scale.set(1,1,1)}
  q.c.forEach((m,n)=>{const p=R[j][3][n];if(j&&n<R[j-1][3].length){const o=R[j-1][3][n];fall(ctx,m,ctx.lerp(o[0],p[0],k),ctx.lerp(o[1],p[1],k),-2,u)}else fall(ctx,m,p[0],p[1],j?.45:.45+n*.25,u)})});
 this.g.rotation.y=.2*Math.sin(lt*.8-1);iso(this.st,.62,.6,21,1.75);this.st.draw(X);
 R.forEach((q,j)=>{const s=T0[j]+.05,o=j<2?T0[j+1]-.24:99;line(ctx,q[0],350,156,s,lt,{color:'#fff',out:o});pill(ctx,q[1],535,104,s+.35,lt,{bg:'#fff',fg:NAVY,out:o})})}});

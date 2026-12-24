import {bg,head,line,pill,small,stage,mat,box,cyl,put,shadow,BLUE,NAVY} from './lib.js';
MOTION.scene({id:'s5',start:19.5,end:24,setup(ctx){const st=this.st=stage(ctx),T=ctx.THREE,g=this.g=new T.Group(),w=mat(ctx,'#FFFFFF'),b=mat(ctx,BLUE),n=mat(ctx,NAVY),s=mat(ctx,'#CBD9EE',{m:.6});
 put(g,box(ctx,3.1,.42,1.35,.16,w),0,-.55,0);put(g,box(ctx,.75,.72,1.3,.2,b),-1.25,-.2,0);put(g,box(ctx,3.2,.12,1.4,.05,b),0,-.72,0);
 put(g,box(ctx,.72,.2,1.15,.08,n),.15,-.12,0);put(g,box(ctx,.18,.75,1.15,.08,n),.52,.22,0);put(g,box(ctx,.72,.2,1.15,.08,n),1.15,-.12,0);put(g,box(ctx,.18,.75,1.15,.08,n),1.5,.22,0);
 [[-.95,.58],[-.95,-.58],[1.45,.58],[1.45,-.58]].forEach(([x,z])=>put(g,cyl(ctx,.04,1.75,s),x,.5,z));put(g,box(ctx,2.95,.14,1.5,.06,b),.25,1.4,0);
 const st2=new T.Mesh(new T.TorusGeometry(.2,.035,10,24),n);st2.rotation.y=Math.PI/2;st2.rotation.x=.4;put(g,st2,-.62,.32,.25);put(g,box(ctx,.06,.16,.26,.03,mat(ctx,'#BFE6FF')),-1.64,-.12,.4);
 this.w=[[-1.05,.62],[1.1,.62],[-1.05,-.62],[1.1,-.62]].map(([x,z])=>{const q=new T.Group(),a=cyl(ctx,.36,.24,n,32),h=cyl(ctx,.16,.26,w,6);q.add(a,h);q.rotation.x=Math.PI/2;return put(g,q,x,-.85,z)});st.add(g)},
draw(t,lt,ctx){const{X,at}=ctx;bg(ctx,'white',t);head(ctx,lt,4,true);
 X.save();for(let i=0;i<16;i++){const y=880+ctx.hash01(i,1)*520,sp=1400+ctx.hash01(i,2)*1600,w=140+ctx.hash01(i,4)*260,x=((ctx.hash01(i,3)*1700+lt*sp)%1700)-400;X.fillStyle=`rgba(40,132,255,${.12+ctx.hash01(i,5)*.22})`;X.beginPath();X.roundRect(x,y,w,8,4);X.fill()}
 X.fillStyle=NAVY;X.fillRect(0,1448,1080,10);for(let i=0;i<8;i++){const x=((i*190+lt*1100)%1520)-220;X.fillStyle=BLUE;X.beginPath();X.roundRect(x,1480,110,12,6);X.fill()}X.restore();
 const k=at(lt,-.1,.8,'expoOut');shadow(ctx,540+(1-k)*900,1450,420,.35);this.g.position.set((1-k)*7,-.78+Math.sin(lt*21)*.018,0);this.g.rotation.set(.1,-.42+.16*Math.sin(lt*1.2),Math.sin(lt*17)*.008);this.g.scale.setScalar(.88);this.w.forEach(m=>m.rotation.y=lt*12);this.st.draw(X);
 line(ctx,'عربة الطواف والسعي',350,96,.15,lt);const p=at(lt,.85,1.65,'cubicOut');if(lt>.85){const v=Math.round(200*p),pop=1+.08*Math.sin(ctx.prog(lt,1.6,1.95)*Math.PI);X.save();X.translate(540,570);X.scale(pop,pop);ctx.text(X,ctx.num(v)+' ريال',0,50,{family:'Cairo',weight:900,size:190,color:BLUE,align:'center',maxWidth:900});X.restore()}
 small(ctx,'حسب اللوحة الرسمية، أكتوبر 2026',735,46,1.9,lt,NAVY)}});

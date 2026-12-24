import {bg,line,pill,small,stage,suitcase,skyline,mat,box,cyl,put,tp,tag,check,BLUE,NAVY,SKY,DEEP} from './lib.js';
const D=4.4,GAP=14,S=i=>10+i*GAP;
const TX=[['الموقف','مجاني ولا برسوم؟'],['الإطلالة','اطلب تأكيدها قبل ما تدفع'],['عدد الأشخاص','الغرفة تكفيكم كلكم؟'],['الفطور','داخل السعر ولا برسوم؟'],['التاريخ','جرّب يوم ثاني وقارن']];
function hero(E,prog,lerp,lt){const i=Math.min(5,Math.floor(lt/D)),u=lt-i*D,s=S(i);if(i===5){const k=E.cubicOut(prog(u,0,1.25));return{s:lerp(s-7.5,s-1.7,k),v:1-k,i,u}}
 if(u<.95)return{s:lerp(s-7.5,s-1.9,u/.95),v:1,i,u};if(u<1.2)return{s:lerp(s-1.9,s-2.5,E.cubicOut((u-.95)/.25)),v:-.4,i,u};if(u<2.8)return{s:s-2.5,v:0,i,u};const p=(u-2.8)/(D-2.8);return{s:lerp(s-2.5,s+6.5,Math.pow(p,1.45)),v:Math.min(1,p*2),i,u}}
MOTION.scene({id:'s2',start:3.4,end:28.9,setup(ctx){const T=ctx.THREE,st=this.st=stage(ctx,{far:120});this.sk=skyline(ctx,st);this.h=suitcase(ctx,'#FFFFFF');st.add(this.h);const nv=mat(ctx,NAVY),sk=mat(ctx,SKY),wh=mat(ctx,'#FFFFFF'),bl=mat(ctx,BLUE);
 // الأرض مع حفرة عند المرحلة 3
 const seg=(a,b)=>{const w=b-a,x=-(a+b)/2;put(st.scene,box(ctx,w,2.4,3.4,.08,nv),x,-1.2,0);put(st.scene,box(ctx,w+.04,.16,3.46,.05,sk),x,0,0);for(let q=a+.7;q<b-.4;q+=1.4)put(st.scene,box(ctx,.5,.26,.04,.03,bl),-q,-.75-(Math.floor(q)%2)*.55,1.71)};seg(-8,S(2)-1.75);seg(S(2)+1.75,S(5)+9);
 // عملات سؤال على الطريق
 this.co=[];for(let i=0;i<5;i++)for(let j=0;j<3;j++){const g=new T.Group(),c=cyl(ctx,.36,.1,wh,32);c.rotation.x=Math.PI/2;g.add(c);put(g,tp(ctx,'؟',.75,BLUE),0,0,.07);const b=tp(ctx,'؟',.75,BLUE);b.rotation.y=Math.PI;put(g,b,0,0,-.07);const s=S(i)+3.3+j*1.15;g.position.set(-s,2.6+(j===1?.45:0),.3);g.s=s;st.add(g);this.co.push(g)}
 this.o=[...Array(6)].map((_,i)=>{const g=new T.Group();g.position.x=-S(i);st.add(g);return g});
 // 1 حاجز الموقف
 {const g=this.o[0];put(g,box(ctx,.55,1.7,.6,.1,bl),-1.3,.85,-.2);put(g,box(ctx,.6,.18,.65,.06,wh),-1.3,1.75,-.2);const a=this.arm=new T.Group();for(let i=0;i<7;i++)put(a,box(ctx,.44,.24,.16,.03,i%2?nv:wh),.22+i*.43,0,0);a.position.set(-1.3,1.35,.25);g.add(a);const p=new T.Group();put(p,cyl(ctx,.06,3.4,wh),0,1.7,0);put(p,box(ctx,1.25,1.25,.16,.12,bl),0,3.1,0);put(p,tp(ctx,'P',1.2,'#FFFFFF'),0,3.1,.1);p.position.set(-1.9,0,-1);g.add(p)}
 // 2 لوحة الإطلالة
 {const g=this.o[1],b=this.bill=new T.Group();put(b,box(ctx,2.7,2.5,.22,.1,wh),0,0,0);put(b,box(ctx,2.45,2.25,.05,.04,bl),0,0,.11);put(b,tp(ctx,'إطلالة',.95,'#FFFFFF'),0,.5,.16);put(b,tp(ctx,'كعبة',1.05,'#FFFFFF'),0,-.45,.16);put(b,box(ctx,2.45,2.25,.05,.04,nv),0,0,-.11);const r=new T.Group();for(let i=0;i<5;i++){const h=.6+ctx.hash01(i,5)*1;put(r,box(ctx,.4,h,.06,.02,i%2?sk:bl),-.92+i*.46,-1.1+h/2,0)}put(r,tp(ctx,'مدينة؟',.85,'#FFFFFF'),0,.68,.02);r.rotation.y=Math.PI;r.position.z=-.17;b.add(r);b.position.set(0,1.45,.2);g.add(b)}
 // 3 المنصة
 {const g=this.o[2],p=this.pl=new T.Group();put(p,box(ctx,3.3,.34,2.4,.1,wh),0,-.17,0);put(p,box(ctx,3.34,.1,2.44,.04,bl),0,-.3,0);g.add(p);this.sg=['شخصين','4 أشخاص'].map((n,i)=>{const q=new T.Group();put(q,box(ctx,i?2.5:2.2,.86,.16,.1,i?bl:nv),0,0,0);put(q,tp(ctx,n,.72,'#FFFFFF'),0,0,.1);q.position.set(0,-1.05,1.3);p.add(q);return q});this.fr=[BLUE,SKY,NAVY].map(c=>{const m=suitcase(ctx,c);m.scale.setScalar(1.25);st.add(m);return m})}
 // 4 غطاء الفطور
 {const g=this.o[3];put(g,cyl(ctx,1.5,.14,wh,48),0,.6,0);put(g,cyl(ctx,.16,.6,sk,20),0,.3,0);put(g,cyl(ctx,.7,.08,sk,32),0,.05,0);const d=this.dome=new T.Group(),q=new T.Mesh(new T.SphereGeometry(1.25,40,20,0,6.2832,0,Math.PI/2),mat(ctx,'#BFD9FF',{m:.35,r:.18}));d.add(q);put(d,new T.Mesh(new T.SphereGeometry(.17,20,14),bl),0,1.36,0);d.position.y=.68;g.add(d);this.tg=tag(ctx);this.tg.position.set(0,1.75,.2);g.add(this.tg)}
 // 5 التقويم
 {const g=this.o[4],c=this.cal=new T.Group();put(c,box(ctx,2.5,2.7,.4,.14,wh),0,1.35,0);put(c,box(ctx,2.54,.76,.46,.12,bl),0,2.4,0);[-.75,.75].forEach(x=>put(c,cyl(ctx,.08,.5,nv,14),x,2.8,0));this.dy=[['الخميس','17'],['الاثنين','14']].map(([a,b])=>{const q=new T.Group();put(q,tp(ctx,a,.66,'#FFFFFF'),0,2.4,.28);put(q,tp(ctx,b,1.7,NAVY),0,1,.24);c.add(q);return q});g.add(c)}
 // الفندق والعلم
 {const g=this.o[5];put(g,box(ctx,3.6,3.7,2,.08,wh),-2.7,1.85,-1.4);for(let r=0;r<3;r++)for(let c=0;c<4;c++)put(g,box(ctx,.5,.5,.06,.03,bl),-3.95+c*.83,1.75+r*.68,-.38);put(g,box(ctx,1.1,1.25,.1,.05,nv),-2.7,.65,-.38);put(g,box(ctx,1.7,.14,.8,.05,bl),-2.7,1.36,-.1);put(g,cyl(ctx,.07,4.1,wh),0,2.05,.2);put(g,new T.Mesh(new T.SphereGeometry(.16,20,14),sk),0,4.15,.2);this.fl=box(ctx,1.25,.8,.06,.03,bl);g.add(this.fl)}
 this.cf=ctx.particles3D({count:130,seed:9,geometry:'rounded',color:SKY,spawn:(i,r)=>({p:[r.range(-1.5,1.5),1,.6],v:[r.range(-3,3),r.range(5,10),r.range(-1,3)],s:r.range(.06,.14),delay:r()*.25,life:r.range(1.6,2.6),color:r.pick(['#ffffff',SKY,NAVY,BLUE])}),gravity:-9});this.cf.mesh.position.x=-S(5);st.add(this.cf.mesh)},
draw(t,lt,ctx){const{X,E,prog}=ctx,L=ctx.lerp,H=hero(E,prog,L,lt),{i,u}=H,nk=Math.min(1,Math.max(0,.5+.5*Math.sin((lt/D-.5)*Math.PI)));bg(ctx,'blue',t);X.save();X.globalAlpha=i%2?E.cubicInOut(prog(u,-.0,.5))*(1-E.cubicInOut(prog(u,D-.35,D))):0;if(X.globalAlpha>0)bg(ctx,'navy',t);X.restore();
 let hy=H.v>.05?Math.abs(Math.sin(H.s*1.25))*.32*H.v:0,sq=0;const hit=u-.95;if(i<5&&hit>0)sq=Math.exp(-hit*9)*Math.cos(hit*26)*.22;
 const jump=(a,b,h)=>{const p=prog(u,a,b);return Math.sin(p*Math.PI)*h};if(i===3)hy+=jump(2.95,3.75,2.7);if(i===4)hy+=jump(2.95,3.75,2.1);if(i===5)hy+=jump(1.15,1.9,1.7);
 let hs=H.s,py=0;
 if(i===2){const on=u>.55;const c=S(2);if(u<2.8)hs=L(c-7.5,c-.98,Math.min(1,u/.8));else hs=L(c-.98,c+6.5,Math.pow((u-2.8)/(D-2.8),1.45));const load=E.expoOut(prog(u,.8,1.2)),fix=E.expoOut(prog(u,2.35,2.75));py=-.95*load*(1-fix)+(load*(1-fix))*Math.sin(u*34)*.05;if(u>.75&&hs<c+1.5)hy=py;sq=0}
 this.pl.position.y=i===2?py:0;this.sg.forEach((g,j)=>{const f=E.cubicInOut(prog(i>2?9:i<2?0:u,2.3,2.65));g.visible=j===(f>.5?1:0);g.rotation.y=j?(1-f)*Math.PI:-f*Math.PI});
 this.fr.forEach((m,j)=>{m.visible=i===2;if(i!==2)return;const c=S(2),tx=c-.98+(j+1)*.66,k=E.cubicOut(prog(u,.15+j*.12,.85+j*.12));let s=L(c-7.5-(j+1),tx,k);const go=u>2.8?Math.pow((u-2.8)/(D-2.8),1.45)*9:0;s=u>2.8?tx+go:s;m.position.set(-s,.08+(k>.95&&s<c+1.6?py:0)+Math.abs(Math.sin(s*1.4+j))*.3*(k<.98||go?1:0),j%2?.75:-.45);m.rotation.y=-.35});
 this.h.position.set(-hs,.08+hy,.35);this.h.scale.set(1.45*(1-sq),1.45*(1+sq),1.45);this.h.rotation.set(0,-.4,H.v*.14+(i===3||i===4?prog(u,2.95,3.75)*6.2832:0));if((i===3||i===4)&&u>2.95&&u<3.75)this.h.position.y+=.5*Math.sin(prog(u,2.95,3.75)*Math.PI);
 const U=n=>lt-n*D;this.arm.rotation.z=E.backOut?E.backOut(prog(U(0),2.35,2.75))*1.4:prog(U(0),2.35,2.75)*1.4;
 {const v=U(1),f=E.cubicInOut(prog(v,1.55,2.1)),up=E.cubicInOut(prog(v,2.45,2.85));this.bill.rotation.y=-.12+f*Math.PI+.05*Math.sin(v*3);this.bill.position.y=1.45-up*3.2}
 {const v=U(3),k=E.expoOut(prog(v,1.5,2));this.dome.position.set(-k*1.9,.68+k*1.6-E.cubicIn(prog(v,2.2,2.8))*6*0,-k*1.6);this.dome.rotation.z=k*.5;const g=E.expoOut(prog(v,1.6,2.1)),o=E.expoIn(prog(v,2.55,2.85));this.tg.visible=g>0;this.tg.scale.setScalar(Math.max(.001,g*.85*(1-o*.75)));this.tg.position.y=1.75-o*.75;this.tg.rotation.y=(1-g)*8+.35*Math.sin(v*3)}
 {const v=U(4),f=prog(v,1.55,2.1);this.dy[0].visible=f<.5;this.dy[1].visible=f>=.5;this.cal.rotation.y=-.12+E.cubicInOut(f)*6.2832;const d=E.expoOut(prog(v,2.4,2.8));this.cal.scale.set(1+.05*d,1-.42*d,1)}
 {const v=U(5);this.fl.position.set(.65,L(1.1,3.15,E.cubicInOut(prog(v,1.5,2.3))),.2);this.fl.rotation.y=.25*Math.sin(v*5);this.cf.mesh.visible=v>1.5;if(v>1.5)this.cf.update(v-1.5)}
 this.co.forEach((g,j)=>{const k=hs>g.s-.3?1:0,tt=k;g.visible=!k;g.rotation.y=lt*3+j*.5;g.position.y=2.6+(j%3===1?.45:0)+Math.sin(lt*4+j)*.06});
 const off=i===5?L(1.2,.75,E.cubicInOut(prog(u,.4,1.5))):1.2,base=i===2?(u<2.8?Math.min(S(2)-1.2,H.s+.0):H.s):H.s;let cs=H.s+off;if(i===2){const hold=S(2)-1.3+0;cs=u<.95?L(S(2)-7.5+1.2,S(2)-.0,E.cubicInOut(u/.95)):u<2.8?S(2):L(S(2),S(2)+6.5+1.2,Math.pow((u-2.8)/(D-2.8),1.45))}
 const c=this.st.camera,sh=hit>0&&i<5?Math.exp(-hit*9)*.16*Math.sin(hit*60):0;c.position.set(-cs+1.1+sh,3+sh,17);c.lookAt(-cs,2.45,0);this.sk.forEach((g,j)=>g.position.x=8-cs*(j?.45:.7));this.st.draw(X);
 const g=X.createLinearGradient(0,0,0,800);g.addColorStop(0,'rgba(14,20,54,.55)');g.addColorStop(1,'rgba(14,20,54,0)');X.fillStyle=g;X.fillRect(0,0,1080,800);
 // لوحة النقاط
 for(let n=0;n<5;n++)check(X,540+(2-n)*92,212,33,0,prog(lt,n*D+3.0,n*D+3.35));
 TX.forEach(([a,b],n)=>{const s=n*D+.45,o=n*D+D-.28;pill(ctx,'المرحلة '+(n+1),318,48,s-.15,lt,{bg:'#fff',fg:NAVY,out:o});line(ctx,a,475,136,s,lt,{color:'#fff',out:o});pill(ctx,b,620,66,s+1.0,lt,{bg:n%2?BLUE:NAVY,out:o})});
 if(u>.95&&u<1.35&&i<5&&i!==2){const k=prog(u,.95,1.35),x=600,y=1230;X.save();X.translate(x,y);X.globalAlpha=1-k;X.strokeStyle='#fff';X.lineWidth=12;X.lineCap='round';for(let n=0;n<9;n++){const a=n*.698,r=60+k*150;X.beginPath();X.moveTo(Math.cos(a)*r,Math.sin(a)*r);X.lineTo(Math.cos(a)*(r+50*(1-k)),Math.sin(a)*(r+50*(1-k)));X.stroke()}X.restore()}
 line(ctx,'وصّلت فندقك',400,150,5*D+1.2,lt,{color:'#fff'});pill(ctx,'بدون ولا غلطة',560,92,5*D+1.75,lt,{bg:'#fff',fg:NAVY})}});

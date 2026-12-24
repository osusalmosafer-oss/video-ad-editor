import {bg,head,line,pill,small,stage,mat,box,BLUE,NAVY,SKY,DEEP} from './lib.js';
const G=[['1','باب الملك عبدالعزيز','العليان جراند، الشهداء، سويس أوتيل مكة'],['79','باب الملك فهد','أنجم، أبراج الكسوة'],['19','باب السلام','للجاي من محبس الجن']];
MOTION.scene({id:'s3',start:9,end:15.5,setup(ctx){const T=ctx.THREE,st=this.st=stage(ctx,{far:90});st.scene.fog=new T.Fog(DEEP,24,62);
 const sh=new T.Shape();sh.moveTo(-2.6,-3.2);sh.lineTo(2.6,-3.2);sh.lineTo(2.6,3.9);sh.lineTo(-2.6,3.9);sh.closePath();const h=new T.Path();h.moveTo(-1.35,-3.2);h.lineTo(-1.35,.2);h.quadraticCurveTo(-1.35,1.45,0,2.05);h.quadraticCurveTo(1.35,1.45,1.35,.2);h.lineTo(1.35,-3.2);h.closePath();sh.holes.push(h);
 const geo=new T.ExtrudeGeometry(sh,{depth:.9,bevelEnabled:true,bevelSize:.07,bevelThickness:.07,bevelSegments:2,curveSegments:20});
 const rim=new T.Shape();rim.moveTo(-1.5,-3.2);rim.lineTo(-1.5,.22);rim.quadraticCurveTo(-1.5,1.58,0,2.24);rim.quadraticCurveTo(1.5,1.58,1.5,.22);rim.lineTo(1.5,-3.2);rim.lineTo(1.35,-3.2);rim.lineTo(1.35,.2);rim.quadraticCurveTo(1.35,1.45,0,2.05);rim.quadraticCurveTo(-1.35,1.45,-1.35,.2);rim.lineTo(-1.35,-3.2);
 const rg=new T.ExtrudeGeometry(rim,{depth:.14,bevelEnabled:false,curveSegments:20});
 G.forEach((q,i)=>{const z=-i*16,a=new T.Mesh(geo,mat(ctx,['#F4F8FF','#CFE3FF','#F4F8FF'][i],{r:.5,c:.2}));a.position.z=z;st.add(a);const r=new T.Mesh(rg,new T.MeshBasicMaterial({color:BLUE}));r.position.z=z+.98;st.add(r);
  const pl=box(ctx,2.5,1.4,.22,.12,new T.MeshBasicMaterial({color:BLUE,fog:false}));pl.position.set(0,3.02,z+1.05);st.add(pl);const n=ctx.textPlane(q[0],{family:'Cairo',weight:900,size:260,height:2.3,color:'#FFFFFF'});n.position.set(0,3.02,z+1.22);st.add(n)});
 for(let i=0;i<44;i++){const b=new T.Mesh(new T.PlaneGeometry(.12,1.1),new T.MeshBasicMaterial({color:i%2?SKY:BLUE}));b.rotation.x=-Math.PI/2;b.position.set(i%2?-1.1:1.1,-3.15,8-i*1.35);st.add(b)}},
draw(t,lt,ctx){const{X}=ctx;bg(ctx,'navy',t);const z=ctx.kf(lt,[[-.3,25],[.55,14.6],[1.75,13.8,'linear'],[2.45,-1.4,'cubicInOut'],[3.75,-2.2,'linear'],[4.45,-17.4,'cubicInOut'],[6.6,-18.6,'linear']]);
 const c=this.st.camera;c.position.set(Math.sin(lt*1.1)*.35,.95,z);c.lookAt(Math.sin(lt*1.1)*.1,.95,z-10);this.st.draw(X);
 const g=X.createLinearGradient(0,1180,0,1920);g.addColorStop(0,'rgba(14,20,54,0)');g.addColorStop(.45,'rgba(14,20,54,.92)');g.addColorStop(1,DEEP);X.fillStyle=g;X.fillRect(0,1180,1080,740);
 const g2=X.createLinearGradient(0,0,0,330);g2.addColorStop(0,'rgba(14,20,54,.95)');g2.addColorStop(.6,'rgba(14,20,54,.8)');g2.addColorStop(1,'rgba(14,20,54,0)');X.fillStyle=g2;X.fillRect(0,0,1080,330);
 head(ctx,lt,2,false);const T0=[.35,2.3,4.3],T1=[1.95,3.95,9];G.forEach((q,i)=>{line(ctx,q[1],1380,88,T0[i],lt,{color:'#fff',out:T1[i],max:900});small(ctx,q[2],1475,44,T0[i]+.25,lt,SKY,T1[i])});
 }});

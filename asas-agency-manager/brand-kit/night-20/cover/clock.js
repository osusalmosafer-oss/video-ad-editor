import {mat,box,cyl,put,tp,BLUE,NAVY,SKY} from './lib.js';
const TAU=Math.PI*2;
// ساعة منبّه 3D، وset(h) بالساعات
export function clock(ctx,o={}){const T=ctx.THREE,g=new T.Group(),bd=mat(ctx,o.body||NAVY),wh=mat(ctx,'#FFFFFF',{c:.2,r:.5}),b=cyl(ctx,1.2,.4,bd,64);b.rotation.x=Math.PI/2;g.add(b);const f=cyl(ctx,1.05,.06,wh,64);f.rotation.x=Math.PI/2;put(g,f,0,0,.2);
 for(let i=0;i<12;i++){const a=i/12*TAU,q=box(ctx,i%3?.04:.07,i%3?.1:.16,.03,.01,mat(ctx,i%3?'#9DB4DC':BLUE));q.rotation.z=-a;put(g,q,Math.sin(a)*.94,Math.cos(a)*.94,.24)}
 [['12',0,.62],['3',.66,0],['6',0,-.62],['9',-.66,0]].forEach(([s,x,y])=>put(g,tp(ctx,s,.62,NAVY),x,y,.245));
 const H=new T.Group(),M=new T.Group();put(H,box(ctx,.12,.62,.05,.03,mat(ctx,NAVY)),0,.24,0);put(M,box(ctx,.075,.9,.05,.03,mat(ctx,BLUE)),0,.36,0);H.position.z=.29;M.position.z=.35;g.add(H,M);const c=cyl(ctx,.1,.08,mat(ctx,NAVY));c.rotation.x=Math.PI/2;put(g,c,0,0,.39);
 g.bells=[-1,1].map(s=>{const e=new T.Mesh(new T.SphereGeometry(.34,32,16,0,TAU,0,Math.PI/2),mat(ctx,o.bell||BLUE));const q=new T.Group();q.add(e);q.position.set(s*.72,1.08,0);q.rotation.z=-s*.6;if(!o.nobell)g.add(q);return q});
 g.set=h=>{H.rotation.z=-h/12*TAU;M.rotation.z=-(h%1)*TAU};return g}
// حلقة 24 ساعة، كل قطعة ساعة
export function ring(ctx,r0=1.42,r1=1.74){const T=ctx.THREE,g=new T.Group(),S=[];for(let i=0;i<24;i++){const a=TAU/24,s=new T.Shape(),p=.022;s.absarc(0,0,r1,Math.PI/2-p,Math.PI/2-a+p,true);s.absarc(0,0,r0,Math.PI/2-a+p*1.2,Math.PI/2-p*1.2,false);s.closePath();const geo=new T.ExtrudeGeometry(s,{depth:.2,bevelEnabled:true,bevelSize:.012,bevelThickness:.02,bevelSegments:2,curveSegments:8});const m=new T.Mesh(geo,mat(ctx,BLUE)),q=new T.Group();m.position.z=-.1;q.add(m);q.rotation.z=-i*a;g.add(q);const mid=(r0+r1)/2;S.push({q,m,x:Math.sin((i+.5)*a)*mid,y:Math.cos((i+.5)*a)*mid,a:i*a})}g.S=S;
 g.col=(i,c)=>S[i].m.material.color.set(c===BLUE?'#0072E8':c);
 // drop: ثوانٍ منذ سقوط القطعة
 g.drop=(i,d)=>{const s=S[i];if(d<=0){s.q.position.set(0,0,0);s.q.rotation.set(0,0,-s.a);s.q.visible=true;return}const n=Math.hypot(s.x,s.y);s.q.position.set(s.x/n*d*1.9,s.y/n*d*1.6-d*d*5.5,d*1.6);s.q.rotation.set(d*2,d*1.5,-s.a+d*1.2);s.q.visible=d<1.3};
 g.pop=(i,k)=>S[i].q.scale.setScalar(k);return g}

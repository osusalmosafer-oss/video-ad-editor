import {bg,stage,suitcase,mat,box,put,BLUE,NAVY,SKY} from './lib.js';
import {cart,bus} from './obj.js';
MOTION.scene({id:'s1',start:0,end:1,setup(ctx){const s=this.st=stage(ctx,{samples:8});const P=(m,x,y,z,k,rx,ry,rz)=>{m.position.set(x,y,z);m.scale.setScalar(k);m.rotation.set(rx,ry,rz);s.add(m)};
 const n=ctx.extrudedText('6',{family:'Cairo',weight:900,size:460,height:4.6,depth:1.1,layers:60,color:'#FFFFFF',sideColor:'#9CCBFF',sideColor2:NAVY});P(n,.0,-.68,0,1.42,.04,-.3,0);
 P(bus(ctx),1.28,.84,-1.4,.36,.12,-.55,.03);P(cart(ctx),1.02,-1.28,2.2,.3,.12,-.55,0);P(suitcase(ctx,'#2884FF'),-1.08,-1.72,2.2,.86,.08,.4,.04);
 const g=new ctx.THREE.Group();put(g,box(ctx,1.7,1.35,.2,.1,mat(ctx,NAVY)),0,0,0);const t=ctx.textPlane('79',{family:'Cairo',weight:900,size:260,height:1.35,color:'#FFFFFF'});put(g,t,0,0,.13);P(g,-1.42,.62,-.4,.56,.02,.4,-.06)},
draw(t,lt,ctx){const{X}=ctx,g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#3D97FF');g.addColorStop(.55,BLUE);g.addColorStop(1,'#0F5AD0');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 X.beginPath();X.moveTo(0,1000);X.lineTo(1080,1300);X.lineTo(1080,1920);X.lineTo(0,1920);X.fillStyle=NAVY;X.fill();
 const r=X.createRadialGradient(540,1080,40,540,1080,640);r.addColorStop(0,'rgba(111,208,255,.6)');r.addColorStop(1,'rgba(111,208,255,0)');X.fillStyle=r;X.fillRect(0,300,1080,1400);
 const T=(s,x,y,z,c)=>ctx.text(X,s,x,y,{family:'Cairo',weight:900,size:z,color:c,align:'center'});
 this.st.draw(X);
 X.save();X.shadowColor='rgba(14,20,54,.35)';X.shadowBlur=30;X.shadowOffsetY=12;T('لا تدخل',540,425,190,'#fff');T('الحرم',540,640,226,NAVY);X.restore();
 X.save();X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=30;X.shadowOffsetY=12;X.fillStyle='#fff';X.beginPath();X.roundRect(80,1478,920,156,78);X.fill();X.restore();T('قبل ما تعرف هذي الستة',540,1582,74,NAVY);
 const im=ctx.img('logo'),h=92,w=h*im.width/im.height;X.drawImage(im,540-w/2,1722,w,h)}});

import {bg,stage,room,suitcase,iso,BLUE,NAVY,SKY} from './lib.js';
MOTION.scene({id:'s1',start:0,end:1,setup(ctx){const s=this.st=stage(ctx,{samples:8});const az=.62,rx=Math.cos(az),rz=-Math.sin(az),P=(m,r,y,k)=>{m.position.set(r*rx,y,r*rz);m.scale.setScalar(k);s.add(m)};
 const a=room(ctx,5.6,3.6,{big:1,sofa:1.9}),b=room(ctx,4,3.6);a.build(9);b.build(9);P(a,1.55,.55,.59);P(b,-2.1,-.12,.61);
 const F=(c,r,y,k,ry)=>{const m=suitcase(ctx,c);m.position.set(r*rx+7*Math.sin(az),y,r*rz+7*Math.cos(az));m.scale.setScalar(k);m.rotation.y=az+ry;s.add(m)};F('#FFFFFF',2.1,1.2,1.28,-.25);F(BLUE,.72,1.12,1.28,.2);F('#6FD0FF',-.72,1.12,1.28,-.15);F('#FFFFFF',-2.1,1.04,1.28,.25);iso(s,az,.5,26,1.1)},
draw(t,lt,ctx){const{X}=ctx,g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#3D97FF');g.addColorStop(.55,BLUE);g.addColorStop(1,'#0F5AD0');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 X.save();X.beginPath();X.moveTo(0,930);X.lineTo(1080,1290);X.lineTo(1080,1920);X.lineTo(0,1920);X.fillStyle=NAVY;X.fill();X.restore();
 const r=X.createRadialGradient(620,980,40,620,980,620);r.addColorStop(0,'rgba(111,208,255,.55)');r.addColorStop(1,'rgba(111,208,255,0)');X.fillStyle=r;X.fillRect(0,300,1080,1300);
 const T=(s,x,y,z,c,o={})=>ctx.text(X,s,x,y,{family:'Cairo',weight:900,size:z,color:c,align:'center',...o});
 X.save();X.shadowColor='rgba(14,20,54,.35)';X.shadowBlur=30;X.shadowOffsetY=12;T('جناح ولا',540,425,186,'#fff');T('رباعية؟',540,655,212,NAVY);X.restore();
 this.st.draw(X);
 const s='أي وحدة تكفي 4؟';X.save();X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=30;X.shadowOffsetY=12;X.fillStyle='#fff';X.beginPath();X.roundRect(110,1478,860,156,78);X.fill();X.restore();T(s,540,1586,90,NAVY);
 const im=ctx.img('logo'),h=92,w=h*im.width/im.height;X.drawImage(im,540-w/2,1722,w,h)}});

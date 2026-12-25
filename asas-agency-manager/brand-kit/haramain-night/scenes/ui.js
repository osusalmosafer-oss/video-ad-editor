import {SKY} from './lib.js';
const F={family:'Cairo'};
export const tx=(ctx,s,x,y,size,o={})=>ctx.text(ctx.X,s,x,y,{...F,weight:o.w||800,size,color:o.c||'#fff',align:o.a||'center',alpha:o.k??1,dir:o.d,maxWidth:o.m});
// لوح زجاج: كحلي شفاف بحافة ضوء
export function glass(ctx,x,y,w,h,r,k,o={}){const X=ctx.X;X.shadowColor='rgba(2,5,20,.6)';X.shadowBlur=70;X.shadowOffsetY=34;X.fillStyle=o.f||'rgba(17,24,58,.86)';X.beginPath();X.roundRect(x-w/2,y-h/2,w,h,r);X.fill();X.shadowColor='transparent';
 let g=X.createLinearGradient(x-w/2,y-h/2,x+w/2,y+h/2);g.addColorStop(0,'rgba(255,255,255,.20)');g.addColorStop(.35,'rgba(255,255,255,.03)');g.addColorStop(1,'rgba(111,208,255,.10)');X.fillStyle=g;X.fill();
 g=X.createLinearGradient(x-w/2,y-h/2,x+w/2,y+h/2);g.addColorStop(0,'rgba(255,255,255,.75)');g.addColorStop(.4,'rgba(255,255,255,.14)');g.addColorStop(1,'rgba(111,208,255,.55)');X.strokeStyle=g;X.lineWidth=2.5;X.stroke()}
// دخول وخروج موحد لكل العناصر
export function pop(ctx,t,s,e,cx,cy,fn,o={}){const X=ctx.X,E=ctx.E,k=E.expoOut(ctx.prog(t,s,s+.7)),q=E.cubicIn(ctx.prog(t,e-.3,e));if(k<=0||q>=1)return;X.save();X.globalAlpha=Math.min(1,k*1.4)*(1-q);X.translate(cx+(o.dx||0)*(1-k),cy+(1-k)*(o.dy??90)-q*40+Math.sin(t*1.5+cx)*5);const z=.9+.1*k;X.scale(z,z);X.rotate((o.r||0));fn(k);X.restore()}
export function title(ctx,a,b,s,e,t,o={}){const X=ctx.X,E=ctx.E,q=E.cubicIn(ctx.prog(t,e-.25,e));if(t<s||q>=1)return;const L=ctx.text.layout(X,a,{...F,weight:900,size:o.z||112,maxWidth:1000});
 X.save();X.globalAlpha=1-q;ctx.text.drawLayout(X,L,540,1530,{color:'#fff',perWord:i=>{const k=E.expoOut(ctx.prog(t,s+i*.08,s+i*.08+.6));return{clipUp:1,dy:(1-k)*150,alpha:k>0?1:0,color:'#fff'}}});
 const k=E.cubicOut(ctx.prog(t,s+.25,s+.75));tx(ctx,b,540,1612+(1-k)*24,50,{w:700,c:SKY,k:k*(1-q),m:960});X.restore()}

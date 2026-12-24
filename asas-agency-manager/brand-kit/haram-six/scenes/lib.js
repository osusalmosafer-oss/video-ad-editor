export const BLUE='#2884FF',NAVY='#1F2449',SKY='#6FD0FF',WHITE='#FFFFFF',DEEP='#0E1436';
export function bg(ctx,kind,t){const X=ctx.X,g=X.createLinearGradient(0,0,1080,1920);
 const c={blue:['#3D97FF',BLUE,'#1767E0'],white:['#FFFFFF','#F3F8FF','#D9EAFF'],navy:['#2A3270',NAVY,DEEP]}[kind];
 g.addColorStop(0,c[0]);g.addColorStop(.5,c[1]);g.addColorStop(1,c[2]);X.fillStyle=g;X.fillRect(0,0,1080,1920);
 const a=kind==='white'?'rgba(40,132,255,.09)':'rgba(255,255,255,.08)';
 X.save();X.translate(540,960);X.rotate(-.42);X.fillStyle=a;for(let i=-4;i<6;i++){const x=((i*330+t*130)%1980+1980)%1980-990;X.fillRect(x-1000+500,-1500,120,3000)}X.restore();
 X.fillStyle=kind==='white'?'rgba(31,36,73,.10)':'rgba(255,255,255,.16)';for(let i=0;i<60;i++){const x=ctx.hash01(i,3)*1080,y=((ctx.hash01(i,7)*1920-t*(30+ctx.hash01(i,9)*90))%1920+1920)%1920,r=2+ctx.hash01(i,11)*5;X.beginPath();X.arc(x,y,r,0,6.3);X.fill()}}
export function head(ctx,lt,n,dark){const X=ctx.X,k=ctx.at(lt,.05,.4,'expoOut'),w=132,gap=16,x0=(1080-(6*w+5*gap))/2;X.save();X.globalAlpha=k;
 for(let i=0;i<6;i++){const x=x0+(5-i)*(w+gap);X.fillStyle=dark?'rgba(31,36,73,.16)':'rgba(255,255,255,.28)';X.beginPath();X.roundRect(x,176,w,14,7);X.fill();
  const f=i<n-1?1:i===n-1?ctx.at(lt,.1,.6,'cubicOut'):0;if(f>0){X.fillStyle=dark?BLUE:'#fff';X.beginPath();X.roundRect(x+w*(1-f),176,w*f,14,7);X.fill()}}X.restore()}
export function line(ctx,str,y,size,s,t,o={}){const X=ctx.X,L=ctx.text.layout(X,str,{family:'Cairo',weight:900,size,maxWidth:o.max||960});
 const ko=o.out?ctx.at(t,o.out,o.out+.22,'cubicIn'):0;if(t<s||ko>=1)return;
 ctx.text.drawLayout(X,L,540,y-ko*70,{color:o.color||NAVY,perWord:i=>{const k=ctx.at(t,s+i*.09,s+i*.09+.38,'expoOut');return{clipUp:1,dy:(1-k)*size*1.15,alpha:(k>0?1:0)*(1-ko),color:(o.accent||[]).includes(i)?(o.acol||BLUE):(o.color||NAVY)}}})}
export function pill(ctx,str,y,size,s,t,o={}){const X=ctx.X,k=ctx.at(t,s,s+.4,'expoOut'),ko=o.out?ctx.at(t,o.out,o.out+.2,'cubicIn'):0;if(k<=0||ko>=1)return;
 X.save();X.font=ctx.font('Cairo',900,size);X.direction='rtl';const w=Math.min(960,X.measureText(str).width+size*1.1),h=size*1.62,x=o.x||540;X.globalAlpha=(1-ko);
 X.translate(x,y-ko*60);X.beginPath();X.roundRect(-w/2,-h/2,w*1,h,h/2);X.save();X.clip();X.fillStyle=o.bg||BLUE;X.fillRect(w/2-w*k,-h/2,w*k,h);
 ctx.text(X,str,0,size*.36+(1-k)*40,{family:'Cairo',weight:900,size,color:o.fg||'#fff',align:'center',maxWidth:w-size*.6});X.restore();X.restore()}
export function small(ctx,str,y,size,s,t,color,out){const k=ctx.at(t,s,s+.35,'cubicOut'),ko=out?ctx.at(t,out,out+.2):0;if(k<=0||ko>=1)return;ctx.text(ctx.X,str,540,y+(1-k)*30,{family:'Cairo',weight:700,size,color,align:'center',alpha:k*(1-ko),maxWidth:900})}
export const mat=(ctx,c,o={})=>new ctx.THREE.MeshPhysicalMaterial({color:c,roughness:o.r??.32,metalness:o.m??.05,clearcoat:o.c??.6,clearcoatRoughness:.2,envMapIntensity:o.e??.9});
export const box=(ctx,w,h,d,r,m)=>new ctx.THREE.Mesh(new ctx.RoundedBoxGeometry(w,h,d,4,r),m);
export const cyl=(ctx,r,h,m,s=28)=>new ctx.THREE.Mesh(new ctx.THREE.CylinderGeometry(r,r,h,s),m);
export function stage(ctx,o={}){const st=ctx.stage3D({fov:32,camera:[0,0,12],env:'room',tone:'neutral',exposure:1.05,...o});const T=ctx.THREE,l=new T.DirectionalLight('#ffffff',2.4);l.position.set(4,7,8);st.add(l);const r=new T.DirectionalLight('#8fc4ff',1.6);r.position.set(-6,2,-3);st.add(r);return st}
export const put=(g,m,x,y,z)=>{m.position.set(x,y,z);g.add(m);return m};
export function shadow(ctx,x,y,rx,a){const X=ctx.X;X.save();X.translate(x,y);X.scale(1,.16);const g=X.createRadialGradient(0,0,0,0,0,rx);g.addColorStop(0,`rgba(14,20,54,${a})`);g.addColorStop(1,'rgba(14,20,54,0)');X.fillStyle=g;X.beginPath();X.arc(0,0,rx,0,6.3);X.fill();X.restore()}

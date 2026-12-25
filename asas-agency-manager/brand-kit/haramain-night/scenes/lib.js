export const BLUE='#2884FF',NAVY='#1F2449',SKY='#6FD0FF',WHITE='#FFFFFF',DEEP='#0E1436';
export function bg(ctx,kind,t){return;const X=ctx.X,g=X.createLinearGradient(0,0,1080,1920);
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
export const mat=(ctx,c,o={})=>new ctx.THREE.MeshPhysicalMaterial({color:c===BLUE?'#0072E8':c,roughness:o.r??.32,metalness:o.m??.05,clearcoat:o.c??.6,clearcoatRoughness:.2,envMapIntensity:o.e??.9});
export const box=(ctx,w,h,d,r,m)=>new ctx.THREE.Mesh(new ctx.RoundedBoxGeometry(w,h,d,4,r),m);
export const cyl=(ctx,r,h,m,s=28)=>new ctx.THREE.Mesh(new ctx.THREE.CylinderGeometry(r,r,h,s),m);
export function stage(ctx,o={}){const st=ctx.stage3D({fov:32,camera:[0,0,12],env:'room',tone:'neutral',exposure:1.05,...o});const T=ctx.THREE,l=new T.DirectionalLight('#ffffff',2.4);l.position.set(4,7,8);st.add(l);const r=new T.DirectionalLight('#8fc4ff',1.6);r.position.set(-6,2,-3);st.add(r);return st}
export const put=(g,m,x,y,z)=>{m.position.set(x,y,z);g.add(m);return m};
export function shadow(ctx,x,y,rx,a){const X=ctx.X;X.save();X.translate(x,y);X.scale(1,.16);const g=X.createRadialGradient(0,0,0,0,0,rx);g.addColorStop(0,`rgba(14,20,54,${a})`);g.addColorStop(1,'rgba(14,20,54,0)');X.fillStyle=g;X.beginPath();X.arc(0,0,rx,0,6.3);X.fill();X.restore()}
// ── غرف «بيت الدمى» ──
export function suitcase(ctx,c='#2884FF'){const T=ctx.THREE,g=new T.Group(),b=mat(ctx,c),n=mat(ctx,c===NAVY?BLUE:NAVY),s=mat(ctx,'#DCE8FA',{m:.5});
 put(g,box(ctx,.62,.86,.34,.09,b),0,.55,0);[-.15,0,.15].forEach(x=>put(g,box(ctx,.045,.7,.03,.01,n),x,.55,.175));[-.14,.14].forEach(x=>put(g,cyl(ctx,.02,.32,s,8),x,1.1,-.06));put(g,box(ctx,.36,.07,.08,.03,n),0,1.27,-.06);[-.2,.2].forEach(x=>put(g,box(ctx,.1,.13,.22,.04,n),x,.07,0));return g}
export function room(ctx,w,d,o={}){const T=ctx.THREE,g=new T.Group(),H=o.h||2.3,parts=[];const add=(m,x,y,z,dl)=>{const q=new T.Group();q.position.set(x,y,z);q.add(m);g.add(q);parts.push([q,dl]);return q};
 const wall=mat(ctx,'#F4F8FF',{c:0,r:.8,e:.6}),wall2=mat(ctx,'#C9DDFB',{c:0,r:.8,e:.6}),wh=mat(ctx,'#FFFFFF'),bl=mat(ctx,BLUE),nv=mat(ctx,NAVY),sk=mat(ctx,'#8FD2FF');
 const f=new T.Group();put(f,box(ctx,w+.16,.26,d+.16,.06,nv),0,-.13,0);put(f,box(ctx,w,.04,d,.01,mat(ctx,'#E3EEFF',{c:.1,r:.6})),0,.02,0);add(f,0,0,0,0);
 const bw=new T.Group();put(bw,box(ctx,w+.16,H,.14,.03,wall),0,H/2,0);put(bw,box(ctx,w+.18,.1,.18,.03,bl),0,H,0);
 const ww=Math.min(1.5,w*.4);put(bw,box(ctx,ww+.16,1.16,.06,.03,wh),0,1.4,.08);put(bw,new T.Mesh(new T.PlaneGeometry(ww,1),new T.MeshBasicMaterial({color:'#5DB8FF'})),0,1.4,.12);put(bw,box(ctx,.05,1,.05,.01,wh),0,1.4,.13);add(bw,0,0,-d/2-.01,.12);
 const lw=new T.Group();put(lw,box(ctx,.14,H,d+.16,.03,wall2),0,H/2,0);put(lw,box(ctx,.18,.1,d+.18,.03,bl),0,H,0);put(lw,box(ctx,.06,1.7,.85,.03,bl),.08,.87,d*.18);put(lw,cyl(ctx,.045,.06,wh,12),.14,.85,d*.18+.28);add(lw,-w/2-.01,0,0,.2);
 const rug=box(ctx,w*.62,.03,d*.45,.015,sk);add(rug,.1,.055,d*.12,.3);
 const sofa=new T.Group(),sw=o.sofa||1.3;put(sofa,box(ctx,sw,.34,.62,.1,bl),0,.26,0);put(sofa,box(ctx,sw,.55,.18,.08,bl),0,.5,-.28);[-1,1].forEach(s=>put(sofa,box(ctx,.17,.46,.64,.07,nv),s*sw/2,.32,0));add(sofa,-w/2+sw/2+.35,.02,-d/2+.5,.35);
 const lamp=new T.Group();put(lamp,cyl(ctx,.16,.05,nv),0,.05,0);put(lamp,cyl(ctx,.025,1.2,nv,8),0,.62,0);const sh=new T.Mesh(new T.CylinderGeometry(.14,.25,.3,24),new T.MeshBasicMaterial({color:'#6FD0FF'}));put(lamp,sh,0,1.3,0);add(lamp,w/2-.32,.02,-d/2+.38,.42);
 if(o.big){const tb=new T.Group();put(tb,cyl(ctx,.42,.07,bl),0,.42,0);put(tb,cyl(ctx,.06,.4,nv,10),0,.2,0);add(tb,w/2-1.0,.02,-d/2+1.0,.46)}
 g.build=t=>{for(const[q,dl]of parts){const k=ctx.E.expoOut(ctx.prog(t,dl,dl+.5));q.visible=k>0;q.scale.setScalar(Math.max(.001,k))}};return g}
// سقوط شنطة مع ارتداد
export function fall(ctx,m,x,z,s,t,y0=0){const k=ctx.prog(t,s,s+.3),a=t-s-.3;m.visible=k>0;const b=a>0?Math.abs(Math.sin(a*11))*Math.exp(-a*6)*.55:0,q=a>0?Math.exp(-a*9)*Math.cos(a*24)*.16:0;m.position.set(x,y0+.05+3.4*(1-k*k)+b,z);m.scale.set(1+q,1-q,1+q);m.rotation.set(0,.35+(1-k)*2.4,0)}
export const COL=[BLUE,NAVY,'#FFFFFF','#6FD0FF'];
export function iso(st,az,el,d,ty=1){st.camera.position.set(d*Math.cos(el)*Math.sin(az),ty+d*Math.sin(el),d*Math.cos(el)*Math.cos(az));st.camera.lookAt(0,ty,0)}
export function count(ctx,n,since,y,size,color){if(n<1)return;const X=ctx.X,p=1+.35*Math.exp(-since*9);X.save();X.translate(540,y);X.scale(p,p);ctx.text(X,String(n),0,size*.36,{family:'Cairo',weight:900,size,color,align:'center'});X.restore()}
export function doors(ctx,k){const X=ctx.X;if(k<=0)return;const w=545*k;[0,1].forEach(s=>{const x=s?1080-w:w-545,g=X.createLinearGradient(x,0,x+545,0);g.addColorStop(0,s?'#3A4690':'#1A2048');g.addColorStop(.5,'#2C3673');g.addColorStop(1,s?'#1A2048':'#3A4690');X.fillStyle=g;X.fillRect(x,0,545,1920);X.fillStyle='rgba(255,255,255,.07)';X.fillRect(x+70,120,405,1680);X.fillStyle=BLUE;X.fillRect(s?x:x+533,0,12,1920)})}
export function tag(ctx){const T=ctx.THREE,g=new T.Group(),s=new T.Shape();s.moveTo(-.75,-1);s.lineTo(.75,-1);s.lineTo(.75,.55);s.lineTo(.35,1.05);s.lineTo(-.35,1.05);s.lineTo(-.75,.55);s.closePath();const h=new T.Path();h.absellipse(0,.72,.13,.13,0,6.2832);s.holes.push(h);const geo=new T.ExtrudeGeometry(s,{depth:.16,bevelEnabled:true,bevelSize:.04,bevelThickness:.04,bevelSegments:3});const m=new T.Mesh(geo,mat(ctx,BLUE));m.position.z=-.08;g.add(m);[1,-1].forEach(d=>{const c=new T.Mesh(new T.CircleGeometry(.14,28),new T.MeshBasicMaterial({color:NAVY}));c.position.set(0,.76,.135*d);if(d<0)c.rotation.y=Math.PI;g.add(c)});[1,-1].forEach(d=>{const q=ctx.textPlane('؟',{family:'Cairo',weight:900,size:260,height:2.3,color:'#FFFFFF'});q.position.set(0,-.22,.14*d);if(d<0)q.rotation.y=Math.PI;g.add(q)});return g}
export function tp(ctx,s,h,c){return ctx.textPlane(s,{family:'Cairo',weight:900,size:200,height:h,color:c})}
export function minar(ctx,h=3){const T=ctx.THREE,g=new T.Group(),w=mat(ctx,'#FFFFFF',{c:.2,r:.5}),b=mat(ctx,'#BFD9FF');put(g,box(ctx,.3*h/3,h,.3*h/3,.03,w),0,h/2,0);[.38,.68,1].forEach(k=>put(g,cyl(ctx,.24*h/3,.09,b,20),0,h*k,0));put(g,cyl(ctx,.1*h/3,h*.16,w,16),0,h*1.08,0);const c=new T.Mesh(new T.ConeGeometry(.13*h/3,h*.16,16),b);put(g,c,0,h*1.23,0);return g}

// بطاقة تكبير لجزء حقيقي من الصفحة
export function callout(ctx,img,[sx,sy,sw,sh],y,s,e,t,hl){const X=ctx.X,E=ctx.E,k=E.expoOut(ctx.prog(t,s,s+.5)),o=E.cubicIn(ctx.prog(t,e-.25,e));if(k<=0||o>=1)return;const w=880,h=w*sh/sw,p=22;X.save();X.globalAlpha=1-o;X.translate(520,y);const z=(.55+.45*k)*(1+.012*Math.sin(t*2.4))*(1-.15*o);X.scale(z,z);X.globalAlpha*=Math.min(1,k*1.5);X.shadowColor='rgba(8,12,36,.5)';X.shadowBlur=60;X.shadowOffsetY=24;X.fillStyle='#fff';X.beginPath();X.roundRect(-w/2-p,-h/2-p,w+2*p,h+2*p,44);X.fill();X.shadowColor='transparent';X.lineWidth=8;X.strokeStyle=BLUE;X.stroke();X.save();X.beginPath();X.roundRect(-w/2,-h/2,w,h,26);X.clip();X.drawImage(ctx.img(img),sx,sy,sw,sh,-w/2,-h/2,w,h);X.restore();
 if(hl){const q=E.cubicOut(ctx.prog(t,hl[4],hl[4]+.5)),f=w/sw,hx=-w/2+(hl[0]-sx)*f,hy=-h/2+(hl[1]-sy)*f,hw=hl[2]*f,hh=hl[3]*f;if(q>0){X.fillStyle='rgba(40,132,255,.2)';X.strokeStyle=BLUE;X.lineWidth=7;X.beginPath();X.roundRect(hx+hw*(1-q),hy,hw*q,hh,18);X.fill();X.stroke()}}X.restore()}

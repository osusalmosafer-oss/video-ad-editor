import {bg,line,pill,small,stage,mat,box,cyl,put,minar,tp,BLUE,NAVY,SKY,DEEP} from './lib.js';
const AN=[-6.4,.9],VO=[2.6,11.6],WALK=[[-5.6,.9],[-4.6,1.15],[-3.75,.75]],BUS=[[3.7,11.2],[5.5,9.4],[5.9,6.6],[5.9,1.5],[5.7,-3.4],[4.4,-5.9],[1.5,-6.1]],KUD=.42;
const Q=[0,3.5,8.5,13.5,17.5,22.5];
export function road(pts){const L=[0];for(let i=1;i<pts.length;i++)L.push(L[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));return{pts,L,T:L[L.length-1],at(k){const d=Math.max(0,Math.min(1,k))*this.T;let i=1;while(i<L.length-1&&L[i]<d)i++;const f=(d-L[i-1])/(L[i]-L[i-1]),a=pts[i-1],b=pts[i];return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,Math.atan2(b[0]-a[0],b[1]-a[1])]}}}
function smooth(p){for(let n=0;n<3;n++){const o=[p[0]];for(let i=0;i<p.length-1;i++){const a=p[i],b=p[i+1];o.push([a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25],[a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75])}o.push(p[p.length-1]);p=o}return p}
MOTION.scene({id:'s2',start:3.5,end:26,setup(ctx){const T=ctx.THREE,st=this.st=stage(ctx,{fov:40,far:140,camera:[0,20,20]});st.scene.fog=new T.Fog('#141B4D',34,75);
 const ground=new T.Mesh(new T.PlaneGeometry(160,160),new T.MeshBasicMaterial({color:'#1B2458'}));ground.rotation.x=-Math.PI/2;st.add(ground);
 this.W=road(smooth(WALK));this.B=road(smooth(BUS));
 // الساحات والحرم
 const wh=mat(ctx,'#FFFFFF',{c:.1,r:.6}),bl=mat(ctx,BLUE);put(st.scene,box(ctx,7.5,.14,6.9,.06,mat(ctx,'#BFD9FF',{c:.1,r:.6})),0,.07,0);put(st.scene,box(ctx,7.7,.1,7.1,.04,new T.MeshBasicMaterial({color:SKY})),0,.03,0);
 const hr=this.hr=new T.Group();[[0,-1.75,4.6,.55],[0,1.75,4.6,.55],[-2.05,0,.55,3],[2.05,0,.55,3]].forEach(([x,z,w,d])=>{put(hr,box(ctx,w,.85,d,.05,wh),x,.55,z);put(hr,box(ctx,w+.05,.08,d+.05,.02,bl),x,1,z)});
 const am=new T.MeshBasicMaterial({color:NAVY});for(let i=0;i<9;i++)[2.03].forEach(z=>{put(hr,new T.Mesh(new T.PlaneGeometry(.24,.5),am),-1.95+i*.49,.42,z)});for(let i=0;i<6;i++){const q=new T.Mesh(new T.PlaneGeometry(.24,.5),am);q.rotation.y=-Math.PI/2;put(hr,q,-2.34,.42,-1.25+i*.5)}
 put(hr,box(ctx,3.6,.06,3,.02,wh),0,.17,0);[1.35,1,.68].forEach((r,i)=>{const q=new T.Mesh(new T.TorusGeometry(r,.018,6,60),new T.MeshBasicMaterial({color:'#8FC4FF'}));q.rotation.x=Math.PI/2;put(hr,q,0,.215,0)});
 put(hr,box(ctx,.62,.78,.7,.015,mat(ctx,'#0A0E26',{r:.8,c:0})),0,.6,0);put(hr,box(ctx,.635,.08,.715,.01,new T.MeshBasicMaterial({color:'#DCE8FA'})),0,.8,0);
 [[-2.05,-1.75],[2.05,-1.75],[-2.05,1.75],[2.05,1.75],[-.45,1.85],[.45,1.85]].forEach(([x,z])=>{const m=minar(ctx,2.3);m.position.set(x,.1,z);hr.add(m)});st.add(hr);
 // برج الساعة
 const tw=this.tw=new T.Group();put(tw,box(ctx,1.6,3.4,1.2,.06,wh),0,1.7,0);[-1.5,1.5].forEach(x=>put(tw,box(ctx,1.2,2.4,1.1,.06,wh),x,1.2,0));put(tw,box(ctx,1.25,1.25,1.25,.05,bl),0,4,0);const tc=[0,Math.PI,Math.PI/2,-Math.PI/2];tc.forEach(a=>{const f=new T.Group();put(f,new T.Mesh(new T.CircleGeometry(.5,36),new T.MeshBasicMaterial({color:'#FFFFFF'})),0,0,.64);put(f,box(ctx,.06,.36,.02,.01,am),0,.15,.66);const h=box(ctx,.06,.28,.02,.01,am);h.rotation.z=-1.9;put(f,h,.12,-.05,.66);f.position.y=4;f.rotation.y=a;tw.add(f)});const sp=new T.Mesh(new T.ConeGeometry(.55,1.5,4),wh);sp.rotation.y=Math.PI/4;put(tw,sp,0,5.35,0);for(let i=0;i<7;i++)put(tw,box(ctx,4.2,.05,1.22,.01,bl),0,.35+i*.3,0);tw.position.set(1.5,0,-4.6);st.add(tw);
 // الطرق
 const strip=(R,w,c,y)=>{const n=90,v=[],id=[];for(let i=0;i<=n;i++){const[a,b,r]=R.at(i/n),nx=Math.cos(r),nz=-Math.sin(r);v.push(a+nx*w,y,b+nz*w,a-nx*w,y,b-nz*w);if(i<n){const o=i*2;id.push(o,o+1,o+2,o+1,o+3,o+2)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(id);g.computeVertexNormals();const m=new T.Mesh(g,new T.MeshBasicMaterial({color:c,side:T.DoubleSide}));st.add(m);return m};
 strip(this.B,.5,'#33407F',.02);this.bl=strip(this.B,.09,SKY,.035);strip(this.W,.42,'#33407F',.02);
 // المباني
 const tex=n=>{const c=document.createElement('canvas');c.width=64;c.height=128;const x=c.getContext('2d');x.fillStyle='#2A3677';x.fillRect(0,0,64,128);for(let i=0;i<4;i++)for(let j=0;j<8;j++){x.fillStyle=ctx.hash01(i+n*7,j+n)>.45?'#8FD2FF':'#1D2760';x.fillRect(6+i*15,8+j*15,8,8)}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t};
 const near=(x,z)=>{let d=99;for(let i=0;i<=40;i++){const a=this.B.at(i/40),b=this.W.at(i/40);d=Math.min(d,Math.hypot(x-a[0],z-a[1])-.35,Math.hypot(x-b[0],z-b[1]))}return d};const cell=[];
 for(let i=-14;i<=14;i++)for(let j=-13;j<=14;j++){const x=i*1.25+(ctx.hash01(i,j)-.5)*.35,z=j*1.25+(ctx.hash01(j,i)-.5)*.35;if(Math.abs(x)<4.5&&Math.abs(z)<4.2)continue;if(near(x,z)<1||Math.hypot(x-AN[0],z-AN[1])<1.5||Math.hypot(x-VO[0],z-VO[1])<1.9||Math.hypot((x-1.5)*.6,z+4.6)<1.7)continue;if(ctx.hash01(i+3,j+8)<.12)continue;let h=.5+ctx.hash01(i+9,j)*1.5;if(x>-9&&x<-3&&z>1.5&&z<7)h=.35+h*.2;if(x>5&&z>-9)h=.3+h*.35;cell.push([x,z,h,Math.hypot(x,z)])}
 this.cell=cell;this.im=[0,1,2].map(n=>{const top=new T.MeshBasicMaterial({color:'#3C4A92'}),sd=new T.MeshBasicMaterial({map:tex(n)});const m=new T.InstancedMesh(new T.BoxGeometry(.95,1,.95),[sd,sd,top,top,sd,sd],Math.ceil(cell.length/3));st.add(m);return m});this.d=new T.Object3D();
 // الفنادق
 const hotel=(p,w,h,nm)=>{const g=new T.Group();put(g,box(ctx,w,h,1.3,.06,wh),0,h/2,0);for(let i=0;i<Math.floor(h/.34)-1;i++){put(g,box(ctx,w*.84,.13,1.34,.01,bl),0,.4+i*.34,0);put(g,box(ctx,w+.04,.13,1.05,.01,bl),0,.4+i*.34,0)}put(g,box(ctx,w+.1,.12,1.4,.04,bl),0,h,0);g.position.set(p[0],0,p[1]);st.add(g);return g};
 this.an=hotel(AN,1.4,2.5);this.vo=hotel(VO,1.7,2.1);
 // شريط القياس
 this.tape=new T.Group();this.tb=box(ctx,1,.07,.4,.01,new T.MeshBasicMaterial({color:'#FFFFFF'}));this.tape.add(this.tb);this.tk=[...Array(14)].map((_,i)=>{const m=box(ctx,.03,.075,i%2?.18:.32,.005,am);this.tape.add(m);return m});this.case=box(ctx,.55,.5,.55,.12,bl);this.tape.add(this.case);st.add(this.tape);
 // خطوات
 this.ft=[...Array(10)].map((_,i)=>{const g=new T.Group(),m=new T.MeshBasicMaterial({color:'#FFFFFF'});const a=new T.Mesh(new T.CircleGeometry(.085,18),m);a.scale.y=1.6;const b=new T.Mesh(new T.CircleGeometry(.06,16),m);b.position.y=-.2;g.add(a,b);g.rotation.order='YXZ';const[x,z,r]=this.W.at((i+.5)/10),s=i%2?.13:-.13;g.position.set(x+Math.cos(r)*s,.05,z-Math.sin(r)*s);g.rotation.set(-Math.PI/2,r+Math.PI,0);st.add(g);return g});
 // الباص
 const u=this.bus=new T.Group();put(u,box(ctx,.62,.62,1.6,.1,wh),0,.46,0);put(u,box(ctx,.64,.12,1.62,.03,bl),0,.27,0);for(let i=0;i<4;i++)put(u,box(ctx,.64,.22,.28,.03,am),0,.56,-.54+i*.36);put(u,box(ctx,.48,.3,.04,.02,am),0,.55,.8);[[-.3,.5],[.3,.5],[-.3,-.5],[.3,-.5]].forEach(([x,z])=>{const w=cyl(ctx,.14,.08,am,18);w.rotation.z=Math.PI/2;put(u,w,x,.14,z)});[-.2,.2].forEach(x=>put(u,box(ctx,.12,.08,.03,.01,new T.MeshBasicMaterial({color:'#DFF5FF'})),x,.27,.82));u.scale.setScalar(1.15);st.add(u);
 this.v=new T.Vector3()},
draw(t,lt,ctx){const{X,E,prog}=ctx,L=ctx.lerp;bg(ctx,'navy',t);
 const bk=L(0,KUD,E.cubicInOut(prog(lt,18,19.6)))+(1-KUD)*E.cubicInOut(prog(lt,20.1,21.9)),dem=E.cubicInOut(prog(lt,9.2,13.2)),bp=lt<13.5?dem*.55:bk,[bx,bz,br]=this.B.at(bp);
 // الكاميرا
 const K=[[-.3,[0,40,18],[0,0,.5]],[1.6,[9,24,29],[0,.5,1.5]],[3.2,[7,23,29],[0,.5,1.5]],[4.2,[-9,12.5,14.5],[-3.7,1.5,-.2]],[8.2,[-6.5,13,15],[-3.7,1.5,-.2]],[9.3,[6,27,33],[-.1,.5,2.2]],[13.2,[3,27,33],[-.1,.5,2.2]],[14.2,[-11,7.8,9.5],[-4.9,1.5,.1]],[17.2,[-8.5,9,11.3],[-5,1.5,.1]],[18.2,null],[20.6,null],[21.7,[13,10,-13.5],[1.2,2.3,-5.6]],[23,[11.5,10,-14.5],[1.2,2.3,-5.6]]];
 const fol=[[bx+7.5,8.5,bz+8.5],[bx-.3,1.6,bz]];let i=0;while(i<K.length-2&&K[i+1][0]<lt)i++;const a=K[i],b=K[i+1],q=E.cubicInOut(prog(lt,a[0],b[0])),A=a[1]?[a[1],a[2]]:fol,B=b[1]?[b[1],b[2]]:fol,P=[0,1,2].map(n=>L(A[0][n],B[0][n],q)),G=[0,1,2].map(n=>L(A[1][n],B[1][n],q)),cam=this.st.camera;cam.position.set(...P);cam.lookAt(...G);
 // نمو المدينة
 const n=[0,0,0];this.cell.forEach(([x,z,h,r],j)=>{const k=E.expoOut(prog(lt,-.1+r*.05,.6+r*.05)),m=j%3;this.d.position.set(x,h*k/2,z);this.d.scale.set(1,Math.max(.001,h*k),1);this.d.updateMatrix();this.im[m].setMatrixAt(n[m]++,this.d.matrix)});this.im.forEach((m,j)=>{m.count=n[j];m.instanceMatrix.needsUpdate=true});
 [this.an,this.vo,this.tw].forEach((g,j)=>g.scale.set(1,Math.max(.001,E.expoOut(prog(lt,.5+j*.15,1.2+j*.15))),1));
 // الشريط: يتوقف عند حافة الساحات
 {const x0=AN[0]+.75,x1=-3.75,k=lt>4.6&&lt<8.7?E.cubicInOut(prog(lt,4.7,6)):0,h=lt-6,o=h>0?Math.exp(-h*7)*Math.sin(h*28)*.12:0,e=L(x0,x1,k)+o,w=Math.max(.01,e-x0);this.tape.visible=lt>4.4&&lt<8.7;this.tb.scale.x=w;this.tb.position.set(x0+w/2,.2,.9);this.tk.forEach((m,j)=>{const x=x0+.12+j*.18;m.visible=x<e-.05;m.position.set(x,.205,.9)});this.case.position.set(x0-.1,.28,.9)}
 const fk=lt<13.5?prog(lt,9.2,12.6):prog(lt,14.3,16.3);this.ft.forEach((g,j)=>{const k=E.expoOut(prog(fk,j/11,j/11+.08));g.visible=lt>9&&lt<18&&k>0;g.scale.setScalar(Math.max(.001,k*1.25))});
 this.bus.visible=lt>8.6;this.bus.position.set(bx,.04+Math.abs(Math.sin(lt*16))*.012,bz);this.bus.rotation.y=br;
 this.st.draw(X);
 const g=X.createLinearGradient(0,0,0,860);g.addColorStop(0,DEEP);g.addColorStop(.55,'rgba(14,20,54,.86)');g.addColorStop(1,'rgba(14,20,54,0)');X.fillStyle=g;X.fillRect(0,0,1080,860);
 const lab=(s,p,s0,s1,c,f,sz=50)=>{const k=E.expoOut(prog(lt,s0,s0+.4)),o=1-prog(lt,s1-.2,s1);if(k<=0||o<=0)return;this.v.set(...p).project(cam);let x=540+this.v.x*540,y=960-this.v.y*960;X.save();X.globalAlpha=o;X.font=ctx.font('Cairo',900,sz);X.direction='rtl';const w=X.measureText(s).width+sz*1.1,h=sz*1.65;x=ctx.clamp(x,w/2+40,1040-w/2);X.translate(x,y);X.scale(k,k);X.fillStyle=c;X.beginPath();X.moveTo(-16,-24);X.lineTo(16,-24);X.lineTo(0,0);X.fill();X.beginPath();X.roundRect(-w/2,-24-h,w,h,h/2);X.fill();ctx.text(X,s,0,-24-h/2+sz*.35,{family:'Cairo',weight:900,size:sz,color:f,align:'center'});X.restore()};
 // 2
 line(ctx,'كل فندق يقول',340,120,.25,lt,{color:'#fff',out:3.1});line(ctx,'قريب',500,170,.6,lt,{color:SKY,out:3.1});
 [[AN[0],2.7,AN[1]],[VO[0],2.3,VO[1]],[-7.5,1.6,8],[7.8,1,-1.5],[7.6,1.2,5.4]].forEach((p,j)=>lab('قريب',p,1.05+j*.2,3.2,j%2?BLUE:'#fff',j%2?'#fff':NAVY,46));small(ctx,'رسم توضيحي',640,40,1.2,lt,'#BFD9FF',3.1);
 // 3
 pill(ctx,'السؤال 1',255,56,3.75,lt,{bg:'#fff',fg:NAVY,out:8.3});line(ctx,'إلى الساحات',435,124,3.9,lt,{color:'#fff',out:8.3});line(ctx,'ولا إلى الكعبة؟',575,112,4.4,lt,{color:SKY,out:8.3});
 lab('بداية الساحات',[-3.7,.4,.9],6.05,8.4,BLUE,'#fff',54);lab('الكعبة',[0,1.1,0],6.7,8.4,'#fff',NAVY,48);lab('الفندق',[AN[0],2.6,AN[1]],4.5,6,'#fff',NAVY,46);
 // 4
 pill(ctx,'السؤال 2',255,56,8.85,lt,{bg:'#fff',fg:NAVY,out:13.1});line(ctx,'مشي ولا باص؟',445,138,9,lt,{color:'#fff',out:13.1});
 lab('مشي',[-4.6,.3,1],10,13.3,'#fff',NAVY,56);lab('باص',[bx,1.1,bz],10.5,13.3,BLUE,'#fff',56);
 // 5
 line(ctx,'فندق أنجم',330,124,13.75,lt,{color:'#fff',out:17.2});{const s=prog(lt,14.3,16.3),v=Math.min(3,Math.floor(s*3+.001)),k=E.expoOut(prog(lt,14,14.4)),o=1-prog(lt,17.1,17.3);if(k>0&&o>0){X.save();X.globalAlpha=o;X.translate(540,560);X.scale(k,k);X.fillStyle='#fff';X.beginPath();X.arc(0,0,138,0,6.3);X.fill();X.fillRect(-20,-172,40,36);X.lineWidth=20;X.strokeStyle='#CFE3FF';X.beginPath();X.arc(0,0,112,0,6.3);X.stroke();X.strokeStyle=BLUE;X.lineCap='round';X.beginPath();X.arc(0,0,112,-Math.PI/2,-Math.PI/2+6.283*s);X.stroke();ctx.text(X,String(v),0,48,{family:'Cairo',weight:900,size:140,color:NAVY,align:'center'});X.restore()}}
 pill(ctx,'3 دقائق مشياً',790,84,16.3,lt,{out:17.25});lab('بداية ساحات الحرم',[-3.6,.4,.75],14.5,17.3,'#fff',NAVY,46);
 // 6
 line(ctx,'فندق فوكو',330,124,17.75,lt,{color:'#fff',out:22.3});pill(ctx,'باص مجاني 24 ساعة',480,84,18.3,lt,{out:22.3});small(ctx,'المسافة 1.3 كم',615,60,19,lt,'#fff',22.3);
 {const[kx,kz]=this.B.at(KUD);lab('مواقف كدي',[kx,1.2,kz],19.4,20.6,'#fff',NAVY,50)}lab('ينزلك خلف برج الساعة',[1.5,1.2,-6.1],21.75,22.5,'#fff',NAVY,50)}});

import {mp} from './map.js';
import {stage,BLUE,NAVY,SKY} from './lib.js';
import {phone} from './phone.js';
import {tx,glass,pop,title} from './ui.js';
const TT=[0,3.65,6.25,10.85,13.4,17.15,21.35,24.3,26.68,28.95],SP=[2,3,4,5,7,8],CY=790;
MOTION.scene({id:'m',start:0,end:36.3,setup(ctx){const s=this.st=stage(ctx,{exposure:.95});this.p=phone(ctx);s.add(this.p);const T=ctx.THREE,r=new T.DirectionalLight('#6FD0FF',5);r.position.set(5,1,-4);s.add(r);const w=new T.DirectionalLight('#FFE2B8',2.2);w.position.set(-5,-2,-2);s.add(w);
 const R=ctx.rng('g');this.dots=[...Array(420)].map((_,i)=>{const y=1-2*(i+.5)/420,a=i*2.39996,q=Math.sqrt(1-y*y);return[Math.cos(a)*q,y,Math.sin(a)*q,.5+R()]})},
draw(t,lt,ctx){lt=mp(t)-0;const{X,E,prog,lerp}=ctx;let n=0;while(n<8&&lt>=TT[n+1])n++;const u=lt-TT[n],P=(a,b)=>E.cubicInOut(prog(u,a,b)),H=a=>E.cubicOut(prog(u,a,a+.45)),C=i=>TT[i+1]-.12;
 // هالة ضوء الشاشة على المكان
 const hit=TT.reduce((m,s,i)=>i>0&&i<9&&lt>=s?Math.exp(-(lt-s)*3.2):m,0);if(lt>3.42){const g=X.createRadialGradient(540,CY,120,540,CY,900);g.addColorStop(0,`rgba(140,200,255,${.34+.3*hit})`);g.addColorStop(.45,`rgba(60,120,230,${.13+.14*hit})`);g.addColorStop(1,'rgba(40,90,200,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920)}
 // الجوال
 const S=[()=>({img:'Lhome',y:0}),()=>({img:'Lhome',y:0}),()=>({img:'Llive',y:430*P(.5,1.2)+2330*P(2.7,3.45)}),()=>({img:'home',y:0,hl:[[165,390,222,72,H(.7)]]}),()=>({img:'lessons',y:800*P(.7,2.6)}),()=>u<2.25?{img:'Lhome',y:250*P(.4,1)}:{img:'Lmt',y:520*P(2.5,3.3)},()=>({img:'Lmt',y:520+520*P(0,.7),hl:[[36,1594,773,128,H(.75)]]}),()=>({img:'Llesson',y:1645,hl:[[418,1774,190,56,H(.6)]]}),()=>({img:'home',y:0,hl:[[150,237,84,88,H(.6)]]})][n]();this.p.screen(S);
 let sp=0;for(const i of SP)sp+=E.cubicInOut(prog(lt,TT[i]-.28,TT[i]+.28));const mv=Math.sin((sp-Math.floor(sp))*Math.PI),z0=1,ent=E.expoOut(prog(lt,3.42,4.25));
 this.p.scale.setScalar(2.86*(1-.1*mv)*z0*(1+.022*hit));this.p.position.set(0,(960-CY)/279+.02*Math.sin(lt*1.3)-7.5*(1-ent),0);this.p.rotation.set(-.03+.02*Math.sin(lt*.8),(n%2?.2:-.2)*(1-.0*mv)+.09*Math.sin(lt*.9)+sp*6.2832-(1-ent)*5,.012*Math.sin(lt*.7));
 if(lt>3.95){const g=X.createRadialGradient(540,CY+620,10,540,CY+620,420);g.addColorStop(0,'rgba(2,5,18,.6)');g.addColorStop(1,'rgba(2,5,18,0)');X.save();X.translate(0,(CY+620)*.86);X.scale(1,.14);X.fillStyle=g;X.fillRect(0,-2000,1080,8000);X.restore()}
 if(lt>3.38)this.st.draw(X);
 const g=(w,h,o)=>glass(ctx,0,0,w,h,44,1,o),A=(i,a,b,x,y,fn,o)=>pop(ctx,lt,TT[i]+a,TT[i]+b,x,y,fn,o),D=i=>TT[i+1]-TT[i]-.15;
 const T0=(a,y,z,col,d)=>{const q=E.cubicIn(prog(lt,3.33,3.62)),L=ctx.text.layout(X,a,{family:'Cairo',weight:900,size:z,maxWidth:1010});if(q>=1)return;X.save();X.globalAlpha=1-q;X.shadowColor='rgba(6,12,40,.55)';X.shadowBlur=34;X.shadowOffsetY=6;ctx.text.drawLayout(X,L,540,y-q*80,{color:col,perWord:i=>{const k=E.expoOut(prog(lt,d+i*.09,d+i*.09+.6));return{clipUp:1,dy:(1-k)*170,alpha:k>0?1:0,color:col}}});X.restore()};
 if(lt<3.64){const g=X.createLinearGradient(0,0,0,1000),k=1-prog(lt,3.33,3.62);g.addColorStop(0,`rgba(14,24,66,${.78*k})`);g.addColorStop(.55,`rgba(14,24,66,${.5*k})`);g.addColorStop(1,'rgba(14,24,66,0)');X.fillStyle=g;X.fillRect(0,0,1080,1000);T0('كيف تحضر',440,112,'#fff',-.6);T0('دروس الحرمين',600,146,SKY,-.5);T0('من أي مكان بالعالم؟',750,102,'#fff',.3)}
 // جدول الدروس
 A(2,1.42,2.75,540,985,k=>{g(900,300);tx(ctx,'شرح كتاب الصيام',395,-52,56,{w:800,a:'right'});tx(ctx,'بعد العصر',-395,-52,42,{w:700,a:'left',c:SKY});X.fillStyle='rgba(255,255,255,.16)';X.fillRect(-395,-16,790,2);tx(ctx,'تفسير سورة الفاتحة',395,74,56,{w:800,a:'right'});tx(ctx,'بعد المغرب',-395,74,42,{w:700,a:'left',c:SKY})});
 A(2,3.55,D(2),540,985,k=>{g(900,300);tx(ctx,'شرح كتاب التوحيد',395,-52,56,{w:800,a:'right'});tx(ctx,'بعد العصر',-395,-52,42,{w:700,a:'left',c:SKY});X.fillStyle='rgba(255,255,255,.16)';X.fillRect(-395,-16,790,2);tx(ctx,'العقيدة الواسطية',395,74,56,{w:800,a:'right'});tx(ctx,'بعد المغرب',-395,74,42,{w:700,a:'left',c:SKY})});
 A(3,1.35,D(3),540,1010,k=>{g(520,170);const p=.5+.5*Math.sin(u*6);X.fillStyle=`rgba(111,208,255,${.25+.3*p})`;X.beginPath();X.arc(150,0,30+14*p,0,6.3);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(150,0,18,0,6.3);X.fill();tx(ctx,'مباشر الآن',85,24,66,{w:900,a:'right'})});
 // البحث
 A(5,.35,3.0,540,820,k=>{g(860,150);const w='المواريث',m=Math.min(8,Math.max(0,Math.floor((lt-TT[5]-1.15)/.12)));X.strokeStyle=SKY;X.lineWidth=7;X.beginPath();X.arc(355,-6,24,0,6.3);X.moveTo(338,12);X.lineTo(320,30);X.stroke();if(m)tx(ctx,w.slice(0,m),285,24,66,{w:800,a:'right'});if(Math.floor(lt*2.6)%2)X.fillRect(0,0,0,0)});
 A(5,2.3,4.1,540,1050,k=>{g(700,240);tx(ctx,String(Math.round(158*E.cubicOut(prog(lt,TT[5]+2.35,TT[5]+3.2)))),0,34,140,{w:900,d:'ltr'});tx(ctx,'تسجيل فيه الموضوع',0,92,42,{w:700,c:SKY})});
 A(6,1.3,D(6),540,1085,k=>{g(560,210);tx(ctx,'عند الدقيقة',0,-32,44,{w:700,c:SKY});tx(ctx,'1:56',0,74,120,{w:900,d:'ltr'})});
 A(7,.95,D(7),540,930,k=>{g(880,270);const s=1+.0*u,sec=116+Math.floor(Math.max(0,u-1.35)),pl=u>1.35;X.fillStyle='#fff';X.beginPath();X.arc(340,-30,56,0,6.3);X.fill();X.fillStyle='#1F2449';if(pl){X.fillRect(320,-54,14,48);X.fillRect(346,-54,14,48)}else{X.beginPath();X.moveTo(324,-58);X.lineTo(324,-2);X.lineTo(368,-30);X.fill()}tx(ctx,'كتاب المواريث',250,-14,54,{w:800,a:'right'});tx(ctx,Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0'),-390,-12,54,{w:800,a:'left',d:'ltr',c:SKY});X.fillStyle='rgba(255,255,255,.2)';X.beginPath();X.roundRect(-390,62,780,14,7);X.fill();const w=40+Math.max(0,u-1.35)*16;X.fillStyle=SKY;X.beginPath();X.roundRect(-390,62,w,14,7);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(-390+w,69,17,0,6.3);X.fill()});
 const N=(to,s,d=.9)=>'+'+Math.round(to*E.cubicOut(prog(lt,s,s+d))).toLocaleString('en-US');
 const num=(to,b,s,e)=>{const q=E.cubicIn(prog(lt,e-.25,e)),k=E.expoOut(prog(lt,s,s+.6));if(lt<s||q>=1)return;X.save();X.globalAlpha=k*(1-q);tx(ctx,N(to,s),540,1535+(1-k)*60,170,{w:900,d:'ltr'});tx(ctx,b,540,1615,54,{w:700,c:SKY});X.restore()};
 title(ctx,'منصة حرمين','التطبيق الرسمي، مجاناً',TT[1]+.25,C(1),lt,{z:140});title(ctx,'جدول دروس مكة','كل درس ووقته',TT[2]+.15,TT[2]+2.78,lt);title(ctx,'والمدينة','بنفس الصفحة',TT[2]+2.82,C(2),lt);
 title(ctx,'وقت الدرس','اللي ينبث منها تشوفه مباشر',TT[3]+.15,C(3),lt);title(ctx,'فاتك درس؟','ارجع له وقت ما تبغى',TT[4]+.15,TT[4]+1.3,lt);num(10000,'درس مسجل',TT[4]+1.35,C(4));
 title(ctx,'اكتب أي موضوع','ويطلع لك وين تكلموا عنه',TT[5]+.15,C(5),lt);title(ctx,'مو بس الدرس','يعطيك الدقيقة نفسها',TT[6]+.05,C(6),lt);title(ctx,'وتسمع من عندها','بدون ما تدور في التسجيل',TT[7]+.15,C(7),lt);
 num(80,'لغة، لأي مسلم بالعالم',TT[8]+.15,C(8))}});

import {stage,BLUE,NAVY,SKY} from './lib.js';
import {phone} from './phone.js';
import {tx,glass,pop,title} from './ui.js';
const TT=[0,3.6,6.8,9.4,14.4,18.4,21.4,25.8,28.8,32.4,35.8,39.6],CY=790;
MOTION.scene({id:'m',start:0,end:39.6,setup(ctx){const s=this.st=stage(ctx,{exposure:.95});this.p=phone(ctx);s.add(this.p);const T=ctx.THREE,r=new T.DirectionalLight('#6FD0FF',5);r.position.set(5,1,-4);s.add(r);const w=new T.DirectionalLight('#FFE2B8',2.2);w.position.set(-5,-2,-2);s.add(w);
 const R=ctx.rng('g');this.dots=[...Array(420)].map((_,i)=>{const y=1-2*(i+.5)/420,a=i*2.39996,q=Math.sqrt(1-y*y);return[Math.cos(a)*q,y,Math.sin(a)*q,.5+R()]})},
draw(t,lt,ctx){const{X,E,prog,lerp}=ctx;let n=0;while(n<10&&lt>=TT[n+1])n++;const u=lt-TT[n],P=(a,b)=>E.cubicInOut(prog(u,a,b)),H=a=>E.cubicOut(prog(u,a,a+.45)),C=i=>TT[i+1]-.12;
 // هالة ضوء الشاشة على المكان
 const hit=TT.reduce((m,s,i)=>i<11&&lt>=s?Math.exp(-(lt-s)*3.2):m,0);{const g=X.createRadialGradient(540,CY,120,540,CY,900);g.addColorStop(0,`rgba(140,200,255,${.34+.3*hit})`);g.addColorStop(.45,`rgba(60,120,230,${.13+.14*hit})`);g.addColorStop(1,'rgba(40,90,200,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920)}
 // خلف الجوال: موجات ضوء
 const back=(i,fn)=>{const v=lt-TT[i],d=TT[i+1]-TT[i],k=E.cubicOut(prog(v,.2,.8))*(1-prog(v,d-.35,d-.05));if(k>0){X.save();X.globalAlpha=k;fn(v,k);X.restore()}};
 const wave=(v,k)=>{for(let j=0;j<61;j++){const x=540+(j-30)*18.5,e=Math.exp(-Math.pow((j-30)/22,2)),h=(26+330*e*Math.abs(Math.sin(v*4.2+j*.42)*Math.sin(v*1.7+j*.17)))*k,g=X.createLinearGradient(0,CY-h,0,CY+h);g.addColorStop(0,'rgba(111,208,255,0)');g.addColorStop(.3,'rgba(200,232,255,.85)');g.addColorStop(.5,'#fff');g.addColorStop(.7,'rgba(200,232,255,.85)');g.addColorStop(1,'rgba(111,208,255,0)');X.fillStyle=g;X.beginPath();X.roundRect(x-4.5,CY-h,9,2*h,4.5);X.fill()}};
 back(2,wave);
 back(5,(v,k)=>{for(let j=0;j<4;j++){const q=((v*.55+j/4)%1);X.strokeStyle=`rgba(190,228,255,${.55*(1-q)})`;X.lineWidth=3;X.beginPath();X.ellipse(540,CY,330+q*420,640+q*420,0,0,6.3);X.stroke()}});
 back(9,(v,k)=>{const c=Math.cos(v*.7),s=Math.sin(v*.7);this.dots.forEach(([x,y,z,w])=>{const a=x*c+z*s,b=z*c-x*s,f=1/(1.9-b*.55),r=(b+1.25)*1.9*w*f*2.9;X.fillStyle=`rgba(${b>0?'225,243,255':'111,190,255'},${.25+.7*(b+1)/2})`;X.beginPath();X.arc(540+a*830*f*k,CY+y*830*f*k,Math.max(.8,r),0,6.3);X.fill()})});
 const rings=Math.min(1,(lt)/.9);if(lt<.95){X.strokeStyle=`rgba(200,230,255,${.8*(1-rings)})`;X.lineWidth=5*(1-rings)+1;X.beginPath();X.ellipse(540,CY,300+rings*700,600+rings*700,0,0,6.3);X.stroke()}
 // الجوال
 const S=[()=>({img:'home',y:0}),()=>({img:'home',y:120*P(.4,2.4)}),()=>({img:'tilawat',y:620*P(.6,2.2)}),()=>({img:'azan',y:900*P(.5,1.1)+1130*P(2.5,3.3)}),()=>u<2?{img:'speeches',y:900*P(.6,1.8)}:{img:'lessons',y:800*E.cubicInOut(prog(u,2.4,3.7))},()=>({img:'home',y:0,hl:[[165,390,222,72,H(.7)]]}),()=>({img:'live',y:760+840*P(.5,1.3)}),()=>({img:'hajj',y:560*P(1,2.5)}),()=>({img:'memory',y:760*P(.6,2.9)}),()=>({img:'home',y:0,hl:[[150,237,84,88,H(.7)]]}),()=>({img:'search',y:420*P(1.9,3.2)})][n]();this.p.screen(S);
 let sp=0;for(let i=1;i<11;i++)sp+=E.cubicInOut(prog(lt,TT[i]-.28,TT[i]+.28));const mv=Math.sin((sp-Math.floor(sp))*Math.PI),z0=1-.17*Math.exp(-lt*4.5);
 this.p.scale.setScalar(2.86*(1-.1*mv)*z0*(1+.022*hit));this.p.position.set(0,(960-CY)/279+.02*Math.sin(lt*1.3)+(1-z0)*1.9,0);this.p.rotation.set(-.03+.02*Math.sin(lt*.8),(n%2?.2:-.2)*(1-.0*mv)+.09*Math.sin(lt*.9)+sp*6.2832,.012*Math.sin(lt*.7));
 {const g=X.createRadialGradient(540,CY+620,10,540,CY+620,420);g.addColorStop(0,'rgba(2,5,18,.6)');g.addColorStop(1,'rgba(2,5,18,0)');X.save();X.translate(0,(CY+620)*.86);X.scale(1,.14);X.fillStyle=g;X.fillRect(0,-2000,1080,8000);X.restore()}
 this.st.draw(X);
 const g=(w,h,o)=>glass(ctx,0,0,w,h,44,1,o),A=(i,a,b,x,y,fn,o)=>pop(ctx,lt,TT[i]+a,TT[i]+b,x,y,fn,o),D=i=>TT[i+1]-TT[i]-.15;
 // 3 المواقيت ثم الإمام
 A(3,.95,2.5,540,1010,k=>{g(930,210);[['العشاء','7:16'],['المغرب','5:46'],['العصر','3:25'],['الظهر','12:21'],['الفجر','5:34']].forEach(([a,b],i)=>{const x=-360+i*180;if(i===4){X.fillStyle='rgba(40,132,255,.9)';X.beginPath();X.roundRect(x-80,-78,160,156,30);X.fill()}tx(ctx,a,x,-14,38,{w:700,c:i===4?'#fff':'#BFD9FF'});tx(ctx,b,x,46,46,{w:900,d:'ltr'})})});
 A(3,2.95,D(3),540,985,k=>{g(880,330);tx(ctx,'الفجر',390,-88,60,{w:900,a:'right'});tx(ctx,'5:34 ص',-390,-88,46,{w:800,a:'left',c:SKY});X.fillStyle='rgba(255,255,255,.16)';X.fillRect(-390,-54,780,2);[['الإمام','عبدالله بن عواد الجهني',18],['المؤذن','سامي بن عبدالرحيم ريس',104]].forEach(([a,b,y])=>{tx(ctx,a,390,y,40,{w:700,a:'right',c:'#BFD9FF'});tx(ctx,b,250,y,50,{w:800,a:'right'})})});
 // 4 خطب ودروس: عناوين حقيقية
 [['أحكام الصيام','خطبة',.55,1.95,700,640,40],['فضل الصيام','خطبة',.75,1.95,380,1030,-40],['كتاب الصيام','درس',2.3,3.85,700,680,40],['شرح صحيح مسلم','درس',2.5,3.85,390,1060,-40]].forEach(([a,b,s,e,x,y,dx])=>A(4,s,e,x,y,k=>{g(560,150,{});tx(ctx,a,240,12,50,{w:800,a:'right',m:350});X.fillStyle='rgba(40,132,255,.9)';X.beginPath();X.roundRect(-250,-36,130,72,36);X.fill();tx(ctx,b,-185,14,36,{w:800})},{dx:dx*4,dy:0}));
 // 5 مباشر
 A(5,.75,D(5),540,1010,k=>{g(520,170);const p=.5+.5*Math.sin(u*6);X.fillStyle=`rgba(111,208,255,${.25+.3*p})`;X.beginPath();X.arc(150,0,30+14*p,0,6.3);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(150,0,18,0,6.3);X.fill();tx(ctx,'مباشر الآن',85,24,66,{w:900,a:'right'})});
 // 6 الكرسي والباب
 A(6,1.2,D(6),540,960,k=>{g(900,420);tx(ctx,'شرح كتاب الصيام',395,-112,54,{w:800,a:'right'});tx(ctx,'بعد العصر',-395,-112,40,{w:700,a:'left',c:SKY});[['كرسي رقم',1,212],['مقابل باب رقم',90,-212]].forEach(([a,b,x])=>{X.fillStyle='rgba(255,255,255,.08)';X.beginPath();X.roundRect(x-195,-66,390,240,34);X.fill();tx(ctx,a,x,-8,40,{w:700,c:'#BFD9FF'});tx(ctx,String(Math.round(b*E.cubicOut(prog(lt,TT[6]+1.4,TT[6]+2.3)))||1),x,138,150,{w:900,d:'ltr'})})});
 // 7 الحج والعمرة
 ['دروس','خطب','كتب'].forEach((a,i)=>A(7,.6+i*.16,D(7),820-i*280,1040,k=>{g(250,140);tx(ctx,a,0,22,62,{w:900})}));
 // 8 صور الذاكرة
 [['old0',215,560,-.07,.5],['old1',868,760,.06,.75],['old2',235,1060,.05,1]].forEach(([im,x,y,r,s],i)=>A(8,s,D(8),x,y,k=>{const w=330,h=358,I=ctx.img(im);X.shadowColor='rgba(2,5,20,.7)';X.shadowBlur=60;X.shadowOffsetY=30;X.fillStyle='#F4F1EA';X.beginPath();X.roundRect(-w/2-12,-h/2-12,w+24,h+24,14);X.fill();X.shadowColor='transparent';X.drawImage(I,-w/2,-h/2,w,h)},{r,dx:(i%2?1:-1)*260,dy:0}));
 // 10 البحث
 A(10,.35,D(10),540,820,k=>{g(860,150);const w='الصيام',m=Math.min(6,Math.max(0,Math.floor((lt-TT[10]-.7)/.13)));X.strokeStyle=SKY;X.lineWidth=7;X.beginPath();X.arc(355,-6,24,0,6.3);X.moveTo(338,12);X.lineTo(320,30);X.stroke();if(m)tx(ctx,w.slice(0,m),285,24,66,{w:800,a:'right'})});
 A(10,1.75,D(10),540,1050,k=>{g(700,240);tx(ctx,Math.round(2984*E.cubicOut(prog(lt,TT[10]+1.8,TT[10]+2.7))).toLocaleString('en-US'),0,34,140,{w:900,d:'ltr'});tx(ctx,'نتيجة داخل التسجيلات',0,92,42,{w:700,c:SKY})});
 const N=(to,s,d=.9)=>'+'+Math.round(to*E.cubicOut(prog(lt,s,s+d))).toLocaleString('en-US');
 const num=(to,b,s,e)=>{const q=E.cubicIn(prog(lt,e-.25,e)),k=E.expoOut(prog(lt,s,s+.6));if(lt<s||q>=1)return;X.save();X.globalAlpha=k*(1-q);tx(ctx,N(to,s),540,1535+(1-k)*60,170,{w:900,d:'ltr'});tx(ctx,b,540,1615,54,{w:700,c:SKY});X.restore()};
 title(ctx,'منصة حرمين','نزلت رسمياً',-.35,3.45,lt,{z:140});title(ctx,'كل محتوى الحرمين','بمكان واحد، رسمي ومجاني',TT[1]+.15,C(1),lt);num(15000,'تلاوة',TT[2]+.15,C(2));
 title(ctx,'مواقيت الصلاة','للمسجد الحرام والمسجد النبوي',TT[3]+.15,TT[3]+2.55,lt);title(ctx,'إمام كل صلاة','ومؤذنها، يوم بيوم',TT[3]+2.6,C(3),lt);num(3000,'خطبة',TT[4]+.15,TT[4]+1.98);num(10000,'درس',TT[4]+2.05,C(4));
 title(ctx,'بث مباشر','الصلوات والدروس من الحرمين',TT[5]+.15,C(5),lt);title(ctx,'جدول الدروس','رقم الكرسي وأقرب باب للدرس',TT[6]+.15,C(6),lt);title(ctx,'الحج والعمرة','في قسم واحد',TT[7]+.15,C(7),lt);
 title(ctx,'ذاكرة الحرمين','نوادر من عام '+Math.round(1448-91*E.cubicInOut(prog(lt,TT[8]+.6,TT[8]+2)))+'هـ',TT[8]+.15,C(8),lt);num(80,'لغة',TT[9]+.15,TT[9]+1.8);title(ctx,'16 لغة','بترجمة صوتية',TT[9]+1.85,C(9),lt,{z:140});title(ctx,'ابحث بأي كلمة','داخل التسجيلات نفسها',TT[10]+.15,C(10),lt)}});

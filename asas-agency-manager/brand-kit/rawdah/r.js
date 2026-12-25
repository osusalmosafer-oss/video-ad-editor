import {SKY,NAVY} from './lib.js';import {tx,glass,pop} from './ui.js';
const F='Cairo';
MOTION.scene({id:'r',start:0,end:43,draw(t,lt,ctx){const{X,E,prog}=ctx;
 const P=(a,b)=>E.cubicInOut(prog(lt,a,b));
 // سطر كبير بكشف الكلمات
 const L=(s,y,z,col,a,b,o={})=>{const q=E.cubicIn(prog(lt,b-.28,b));if(lt<a||q>=1)return;const l=ctx.text.layout(X,s,{family:F,weight:o.w||900,size:z,maxWidth:o.m||1500,lineHeight:o.h||1.35});X.save();X.globalAlpha=1-q;X.shadowColor='rgba(5,10,34,.7)';X.shadowBlur=36;X.shadowOffsetY=6;ctx.text.drawLayout(X,l,540,y-q*50,{color:col,perWord:i=>{const k=E.expoOut(prog(lt,a+i*(o.g??.08),a+i*(o.g??.08)+.6));return{clipUp:1,dy:(1-k)*z*1.4,alpha:k>0?1:0,color:col}}});X.restore()};
 const C=(a,b,x,y,w,h,fn,o)=>pop(ctx,lt,a,b,x,y,k=>{glass(ctx,0,0,w,h,48,1);fn(k)},o);
 // 1 الهوك
 L('كيف تحجز',590,120,'#fff',-.6,3.55);L('الروضة الشريفة؟',755,128,SKY,-.5,3.55);
 // 2 الجواب
 L('لك طريقتان',600,132,'#fff',3.75,6.55);L('والثانية لا يعرفها كثير',765,86,SKY,4.45,6.55);
 // 3 الحديث
 L('قال رسول الله ﷺ',620,64,SKY,6.85,12.35,{w:700});
 L('«ما بين بيتي ومنبري',800,96,'#fff',7.3,12.35,{g:.22});L('روضةٌ من رياض الجنة»',950,96,'#fff',8.5,12.35,{g:.22});
 L('متفق عليه',1090,46,'#D5E6FF',9.9,12.35,{w:600});
 // 4 الحجز المعتاد
 L('الحجز المعتاد',620,92,'#fff',12.65,17.35);
 C(12.95,17.35,540,960,760,470,k=>{const n=Math.max(1,Math.round(365*E.cubicOut(prog(lt,13.1,14.5))));X.save();X.lineCap='round';X.lineWidth=16;X.strokeStyle='rgba(255,255,255,.14)';X.beginPath();X.moveTo(-300,165);X.lineTo(300,165);X.stroke();X.strokeStyle=SKY;X.beginPath();X.moveTo(300,165);X.lineTo(300-600*n/365,165);X.stroke();X.restore();tx(ctx,String(n),0,90,230,{w:900,d:'ltr'});tx(ctx,'يوماً بين زيارة وأخرى',0,-135,54,{w:700,c:SKY})});
 L('من تطبيق نسك، مجاناً',1320,56,'#fff',14.6,17.35,{w:700});
 // 5 المسار الفوري
 L('المسار الفوري',560,132,SKY,17.65,24.35);
 [['لمن كان قرب المسجد النبوي',18.1],['تكرّر الزيارة إذا توفّر موعد',19.6]].forEach(([s,a],i)=>C(a,24.35,540,790+i*170,860,140,k=>{X.fillStyle='rgba(40,132,255,.95)';X.beginPath();X.arc(355,0,40,0,6.3);X.fill();X.strokeStyle='#fff';X.lineWidth=9;X.lineCap='round';X.lineJoin='round';const q=E.cubicOut(prog(lt,a+.25,a+.55));X.beginPath();X.moveTo(337,2);X.lineTo(350,15);if(q>.2)X.lineTo(350+24*q,15-30*q);X.stroke();tx(ctx,s,285,19,53,{w:800,a:'right'})},{dx:(i%2?-1:1)*180,dy:0}));
 C(21.2,24.35,540,1210,860,300,k=>{const n=Math.round(20*E.cubicOut(prog(lt,21.4,22.2)));const a=P(21.4,23.9)*6.283;X.lineWidth=16;X.strokeStyle='rgba(255,255,255,.14)';X.beginPath();X.arc(270,0,100,0,6.3);X.stroke();X.strokeStyle=SKY;X.lineCap='round';X.beginPath();X.arc(270,0,100,-1.571,-1.571+Math.max(.01,a));X.stroke();tx(ctx,String(n),270,38,110,{w:900,d:'ltr'});tx(ctx,'كل 20 دقيقة',125,-14,66,{w:900,a:'right'});tx(ctx,'تتجدد المواعيد',125,66,54,{w:700,a:'right',c:SKY})});
 // 6 الخطوات
 L('خطوات المسار الفوري',560,92,'#fff',24.65,29.85);
 [['1','افتح تطبيق نسك',25.0],['2','اختر الروضة الشريفة',26.2],['3','اختر المسار الفوري',27.4]].forEach(([n,s,a],i)=>{const on=lt>a&&(i==2||lt<a+1.2);C(a,29.85,540,800+i*190,860,150,k=>{X.fillStyle=on?SKY:'rgba(255,255,255,.16)';X.beginPath();X.roundRect(300,-46,92,92,28);X.fill();tx(ctx,n,346,23,64,{w:900,c:on?NAVY:'#fff',d:'ltr'});tx(ctx,s,265,22,62,{w:800,a:'right'})},{dx:160,dy:0})});
 // 7 الأوقات
 L('أوقات الزيارة',470,104,'#fff',30.15,35.55);
 const T=(a,y,h,r1,r2)=>C(a,35.55,540,y,920,330,k=>{tx(ctx,h,410,-88,58,{w:900,a:'right',c:SKY});X.fillStyle='rgba(255,255,255,.16)';X.fillRect(-410,-58,820,2);tx(ctx,r1,410,22,50,{w:800,a:'right'});tx(ctx,r2,410,108,50,{w:800,a:'right'})});
 T(30.5,740,'الرجال','من 2 صباحاً إلى الفجر','ومن 11:20 صباحاً إلى العشاء');T(31.7,1100,'النساء','من بعد الفجر إلى 11 صباحاً','ومن بعد العشاء إلى 2 صباحاً');
 L('تختلف الأوقات يوم الجمعة',1340,50,'#D5E6FF',32.9,35.55,{w:700});
 // 8 قبل الموعد
 L('إذا حجزت مسبقاً',540,104,'#fff',35.8,39.4);
 C(36.05,39.4,540,800,900,230,k=>{tx(ctx,'أكّد زيارتك في نسك',0,-14,64,{w:900});tx(ctx,'خلال 48 ساعة قبل الموعد، حتى لا يُلغى',0,68,46,{w:700,c:SKY})},{dx:180,dy:0});
 C(37.4,39.4,540,1065,900,230,k=>{tx(ctx,'رمز الدخول في نسك',0,-14,64,{w:900});tx(ctx,'يظهر قبل الموعد بساعتين',0,68,50,{w:700,c:SKY})},{dx:-180,dy:0});
 // 9 الختام
 {const im=ctx.img('logo'),w=360,h=w*im.height/im.width;pop(ctx,lt,39.6,99,540,480,()=>X.drawImage(im,-w/2,-h/2,w,h));
 pop(ctx,lt,39.85,99,540,880,()=>{tx(ctx,'أرسلها لكل مشتاق للمدينة',0,0,80,{w:900});tx(ctx,'ولحجز فندقك في مكة راسلنا على الواتساب',0,84,44,{w:600,c:'#D5E6FF'})},{dy:50});
 pop(ctx,lt,40.2,99,540,1110,()=>{X.fillStyle='#fff';X.beginPath();X.roundRect(-390,-68,780,136,68);X.fill();tx(ctx,'+966 56 640 3938',0,28,78,{w:900,c:NAVY,d:'ltr'})},{dy:50});
 pop(ctx,lt,40.6,99,540,1270,()=>tx(ctx,'الرابط في البايو',0,0,50,{w:700,c:SKY}),{dy:30})}
}});

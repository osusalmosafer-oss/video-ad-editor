import {SKY,NAVY} from './lib.js';import {tx,glass,pop} from './ui.js';
// الروضة بالإنجليزي: الإنجليزي كبير، والعربي صغير تحته. التوقيت على صوت George (voice-en)
MOTION.scene({id:'r',start:0,end:51.6,draw(t,lt,ctx){const{X,E,prog}=ctx;
 const P=(a,b)=>E.cubicInOut(prog(lt,a,b));
 const L=(s,y,z,col,a,b,o={})=>{const q=E.cubicIn(prog(lt,b-.28,b));if(lt<a||q>=1)return;const W=s.split(' ');X.save();X.font=`${o.w||900} ${z}px Cairo`;const sp=z*.26,ws=W.map(w=>X.measureText(w).width),tot=ws.reduce((p,c)=>p+c,0)+sp*(W.length-1);const k0=Math.min(1,(o.m||960)/tot),Z=z*k0;X.globalAlpha=1-q;X.shadowColor='rgba(5,10,34,.7)';X.shadowBlur=36;X.shadowOffsetY=6;let x=540-tot*k0/2;W.forEach((w,i)=>{const k=E.expoOut(prog(lt,a+i*(o.g??.08),a+i*(o.g??.08)+.6));if(k>0){X.save();X.beginPath();X.rect(x-20,y-q*50-Z*1.05,ws[i]*k0+40,Z*1.5);X.clip();ctx.text(X,w,x,y-q*50+(1-k)*Z*1.4,{family:'Cairo',weight:o.w||900,size:Z,color:col,align:'left',dir:'ltr'});X.restore()}x+=(ws[i]+sp)*k0});X.restore()};
 const A=(s,y,a,b,z=46)=>{const k=E.cubicOut(prog(lt,a,a+.5)),q=E.cubicIn(prog(lt,b-.28,b));if(k<=0||q>=1)return;X.save();X.shadowColor='rgba(5,10,34,.8)';X.shadowBlur=24;tx(ctx,s,540,y+(1-k)*20-q*40,z,{w:700,c:'#D5E6FF',k:k*(1-q),m:960});X.restore()};
 const C=(a,b,x,y,w,h,fn,o)=>pop(ctx,lt,a,b,x,y,k=>{glass(ctx,0,0,w,h,48,1);fn(k)},o);
 // 1 الهوك
 L('How do you book',590,112,'#fff',-.6,3.05);L('the Noble Rawdah?',745,116,SKY,-.5,3.05);A('كيف تحجز الروضة الشريفة؟',845,-.6,3.05,54);
 // 2
 L('There are 2 ways',610,122,'#fff',3.25,6.55);L("Many people don't know the second",745,60,SKY,4.5,6.55,{w:800});A('لك طريقتان، والثانية لا يعرفها كثير',835,4.6,6.55);
 // 3 الحديث
 L('The Prophet ﷺ said',600,64,SKY,6.95,13.7,{w:700});
 L('“Between my house',760,92,'#fff',9.2,13.7,{g:.3});L('and my pulpit is a garden',885,78,'#fff',10.35,13.7,{g:.3});L('from the gardens of Paradise”',1000,72,'#fff',12.2,13.7,{g:.22});
 A('«ما بين بيتي ومنبري روضةٌ من رياض الجنة»',1115,9.2,13.7,50);A('Agreed upon · متفق عليه',1190,11,13.7,40);
 // 4 الحجز المعتاد
 L('Regular booking',610,98,'#fff',13.95,20.0);A('الحجز المعتاد',690,14.1,20.0);
 C(15.2,20.0,540,970,780,450,k=>{const n=Math.max(1,Math.round(365*E.cubicOut(prog(lt,15.7,16.8))));X.save();X.lineCap='round';X.lineWidth=16;X.strokeStyle='rgba(255,255,255,.14)';X.beginPath();X.moveTo(-300,160);X.lineTo(300,160);X.stroke();X.strokeStyle=SKY;X.beginPath();X.moveTo(-300,160);X.lineTo(-300+600*n/365,160);X.stroke();X.restore();tx(ctx,String(n),0,90,220,{w:900,d:'ltr'});tx(ctx,'days between visits',0,-130,56,{w:700,c:SKY,d:'ltr'})});
 L('Free, on the Nusuk app',1310,64,'#fff',18.2,20.0,{w:800});A('مجاناً من تطبيق نسك',1385,18.3,20.0,44);
 // 5 المسار الفوري
 L('Instant Track',560,130,SKY,20.6,28.45);A('المسار الفوري',645,20.8,28.45,52);
 [["Near the Prophet's Mosque",'لمن كان قرب المسجد النبوي',22.1],['Visit again within the year','تكرّر الزيارة خلال السنة',24.1]].forEach(([s,r,a],i)=>C(a,28.45,540,800+i*195,900,170,k=>{X.fillStyle='rgba(40,132,255,.95)';X.beginPath();X.arc(-370,0,42,0,6.3);X.fill();X.strokeStyle='#fff';X.lineWidth=9;X.lineCap='round';X.lineJoin='round';const q=E.cubicOut(prog(lt,a+.25,a+.55));X.beginPath();X.moveTo(-388,2);X.lineTo(-375,15);if(q>.2)X.lineTo(-375+24*q,15-30*q);X.stroke();tx(ctx,s,-300,2,53,{w:800,a:'left',d:'ltr',m:720});tx(ctx,r,-300,58,38,{w:600,a:'left',c:'#D5E6FF',m:720})},{dx:(i%2?1:-1)*180,dy:0}));
 C(26.2,28.45,540,1240,900,280,k=>{const n=Math.round(20*E.cubicOut(prog(lt,26.4,27.3)));const a=P(26.5,28.2)*6.283;X.lineWidth=16;X.strokeStyle='rgba(255,255,255,.14)';X.beginPath();X.arc(-300,0,98,0,6.3);X.stroke();X.strokeStyle=SKY;X.lineCap='round';X.beginPath();X.arc(-300,0,98,-1.571,-1.571+Math.max(.01,a));X.stroke();tx(ctx,String(n),-300,38,108,{w:900,d:'ltr'});tx(ctx,'New slots open',-160,-20,58,{w:900,a:'left',d:'ltr'});tx(ctx,'every 20 minutes',-160,46,54,{w:700,a:'left',c:SKY,d:'ltr'});tx(ctx,'كل 20 دقيقة تتجدد المواعيد',-160,102,36,{w:600,a:'left',c:'#D5E6FF'})});
 // 6 الخطوات
 L('How to book it',520,104,'#fff',28.5,34.95);A('خطوات المسار الفوري',600,28.6,34.95);
 [['1','Open the Nusuk app','افتح تطبيق نسك',28.75,30.3],['2','Tap Rawdah','اختر الروضة',30.3,31.6],['3','Men or women','رجال أو نساء',31.6,33.4],['4','Instant Track','المسار الفوري',33.4,99]].forEach(([n,s,r,a,z],i)=>{const on=lt>a&&lt<z;C(a,34.95,540,760+i*185,900,162,k=>{X.fillStyle=on?SKY:'rgba(255,255,255,.16)';X.beginPath();X.roundRect(-405,-46,92,92,28);X.fill();tx(ctx,n,-359,23,64,{w:900,c:on?NAVY:'#fff',d:'ltr'});tx(ctx,s,-275,4,58,{w:800,a:'left',d:'ltr',m:680});tx(ctx,r,-275,56,36,{w:600,a:'left',c:'#D5E6FF'})},{dx:-160,dy:0})});
 // 7 الأوقات
 L('Visiting times',470,110,'#fff',35.05,40.75);A('أوقات الزيارة',550,35.1,40.75);
 const T=(a,y,h,ar,r1,r2)=>C(a,40.75,540,y,920,320,k=>{tx(ctx,h,-410,-82,60,{w:900,a:'left',c:SKY,d:'ltr'});tx(ctx,ar,410,-82,46,{w:700,a:'right',c:'#D5E6FF'});X.fillStyle='rgba(255,255,255,.16)';X.fillRect(-410,-52,820,2);tx(ctx,r1,-410,26,54,{w:800,a:'left',d:'ltr'});tx(ctx,r2,-410,108,54,{w:800,a:'left',d:'ltr'})});
 T(35.45,780,'Men','الرجال','2:00 AM to Fajr','11:20 AM to Isha');T(36.75,1130,'Women','النساء','After Fajr to 11:00 AM','After Isha to 2:00 AM');
 L('Friday times are different',1375,58,'#fff',38.1,40.75,{w:800});A('تختلف الأوقات يوم الجمعة',1445,38.2,40.75,42);
 // 8
 L('Booked in advance?',560,100,'#fff',40.95,44.55);A('إذا حجزت مسبقاً',640,41.0,44.55);
 C(42.1,44.55,540,860,920,270,k=>{tx(ctx,'Confirm your visit in Nusuk',0,-38,62,{w:900,d:'ltr',m:860});tx(ctx,'or it will be cancelled',0,34,50,{w:700,c:SKY,d:'ltr'});tx(ctx,'أكّد زيارتك في نسك حتى لا تُلغى',0,98,40,{w:600,c:'#D5E6FF'})},{dx:180,dy:0});
 // 9 الختام
 {const im=ctx.img('logo'),w=360,h=w*im.height/im.width;pop(ctx,lt,44.75,99,540,470,()=>X.drawImage(im,-w/2,-h/2,w,h));
 pop(ctx,lt,44.9,99,540,850,()=>{tx(ctx,'Share it with someone',0,-30,76,{w:900,d:'ltr'});tx(ctx,'who misses Madinah',0,62,76,{w:900,d:'ltr',c:SKY});tx(ctx,'أرسلها لكل مشتاق للمدينة',0,140,46,{w:600,c:'#D5E6FF'})},{dy:50});
 pop(ctx,lt,47.4,99,540,1110,()=>tx(ctx,'To book your hotel in Makkah, message us',0,0,46,{w:700,d:'ltr',m:960}),{dy:30});
 pop(ctx,lt,48.2,99,540,1225,()=>{X.fillStyle='#fff';X.beginPath();X.roundRect(-390,-68,780,136,68);X.fill();tx(ctx,'+966 56 640 3938',0,28,78,{w:900,c:NAVY,d:'ltr'})},{dy:50});
 pop(ctx,lt,48.9,99,540,1375,()=>tx(ctx,'Link in bio · الرابط في البايو',0,0,46,{w:700,c:SKY}),{dy:30})}
}});

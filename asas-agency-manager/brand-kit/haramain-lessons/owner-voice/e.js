import {mp} from './map.js';
import {SKY,NAVY} from './lib.js';import {tx,glass,pop} from './ui.js';
MOTION.scene({id:'e',start:40.45,end:47.4,draw(t,lt,ctx){lt=mp(t)-32.6;const{X,E,prog}=ctx,im=ctx.img('logo'),w=400,h=w*im.height/im.width;pop(ctx,lt,-.05,9,540,520,()=>X.drawImage(im,-w/2,-h/2,w,h));
 pop(ctx,lt,.35,9,540,900,()=>{tx(ctx,'أرسلها للي يحب دروس الحرم',0,0,78,{w:900});tx(ctx,'ولحجز فندقك في مكة راسلنا على الواتساب',0,84,44,{w:600,c:'#D5E6FF'})},{dy:50});
 pop(ctx,lt,1.9,9,540,1130,()=>{const p=1+.02*ctx.beatPulse(t,5,2);X.scale(p,p);X.fillStyle='#fff';X.beginPath();X.roundRect(-390,-68,780,136,68);X.fill();tx(ctx,'+966 56 640 3938',0,28,78,{w:900,c:NAVY,d:'ltr'})},{dy:50});
 pop(ctx,lt,2.6,9,540,1290,()=>{tx(ctx,'الرابط في البايو',0,0,50,{w:700,c:SKY});tx(ctx,'شرح من أسس المسافر، والمعلومات من منصة حرمين الرسمية',0,250,34,{w:500,c:'#BFD9FF'})},{dy:30})}});

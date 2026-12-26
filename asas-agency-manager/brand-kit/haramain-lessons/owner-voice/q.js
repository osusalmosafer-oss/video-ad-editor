import {mp} from './map.js';
import {SKY} from './lib.js';import {tx,glass,pop,title} from './ui.js';
MOTION.scene({id:'q',start:36.3,end:40.45,draw(t,lt,ctx){lt=mp(t)-28.95;const{X,E,prog}=ctx,g=X.createRadialGradient(540,780,100,540,780,900);g.addColorStop(0,'rgba(140,200,255,.34)');g.addColorStop(1,'rgba(40,90,200,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 pop(ctx,lt,-.05,9,540,850,k=>{glass(ctx,0,0,800,980,64,1);X.fillStyle='#fff';X.beginPath();X.roundRect(-330,-420,660,660,40);X.fill();X.imageSmoothingEnabled=false;X.drawImage(ctx.img('qr'),-318,-408,636,636);X.imageSmoothingEnabled=true;tx(ctx,'haramain.prh.gov.sa',0,330,62,{w:800,d:'ltr'});tx(ctx,'App Store   ·   Google Play   ·   AppGallery',0,418,36,{w:600,d:'ltr',c:'#BFD9FF'})});
 title(ctx,'حمّله مجاناً','صوّر الشاشة وارجع لها',.2,9,lt,{z:130})}});

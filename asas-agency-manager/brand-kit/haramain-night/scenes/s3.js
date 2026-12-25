import {bg,line,pill,stage,shadow,callout,BLUE,NAVY,SKY} from './lib.js';
import {phone} from './phone.js';
MOTION.scene({id:'s3',start:35.8,end:39.6,setup(ctx){this.st=stage(ctx);this.p=phone(ctx);this.st.add(this.p)},
draw(t,lt,ctx){const{X,E,prog}=ctx;bg(ctx,'white',t);const k=E.expoOut(prog(lt,-.1,.7)),H=a=>E.cubicOut(prog(lt,a,a+.45));shadow(ctx,540,1880,330*k,.35);this.p.screen({img:'search',y:420*E.cubicInOut(prog(lt,1.9,3.2)),hl:[[45,645,752,95,H(.5)*(1-prog(lt,1.7,1.95))],[560,820,225,150,H(1.15)*(1-prog(lt,1.9,2.2))]]});this.p.scale.setScalar(3.02);this.p.position.set(0,-1.02-(1-k)*5,0);this.p.rotation.set(-.03,-.2+.09*lt,0);this.st.draw(X);
 callout(ctx,'search',[40,640,765,330],940,.95,3.75,lt,[572,900,236,62,1.7]);
 line(ctx,'ابحث بأي كلمة',355,136,.12,lt,{color:'#fff',accent:[0],acol:SKY});pill(ctx,'يبحث داخل التسجيلات نفسها',505,66,.55,lt,{bg:'#fff',fg:NAVY})}});

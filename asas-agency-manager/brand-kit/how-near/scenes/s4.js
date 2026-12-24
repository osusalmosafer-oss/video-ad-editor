import {bg,line,stage,shadow,SKY} from './lib.js';
import {phone} from './phone.js';
MOTION.scene({id:'s4',start:30,end:33.6,setup(ctx){this.st=stage(ctx);this.p=phone(ctx);this.st.add(this.p)},
draw(t,lt,ctx){const{X,E,prog}=ctx;bg(ctx,'blue',t);const k=E.expoOut(prog(lt,-.1,.8));shadow(ctx,540,1770,300*k,.4);this.p.screen(lt);this.p.scale.setScalar(3.35);this.p.position.set(0,-.6-(1-k)*5,0);this.p.rotation.set(-.03,-.25+.12*lt+(1-k)*3,.01);this.st.draw(X);line(ctx,'احفظ الأسئلة الأربعة',330,100,.15,lt,{color:'#fff'})}});

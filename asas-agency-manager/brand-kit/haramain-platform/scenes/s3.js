import {bg,line,pill,stage,shadow,BLUE,NAVY,SKY} from './lib.js';
import {phone} from './phone.js';
MOTION.scene({id:'s3',start:33.6,end:41.6,setup(ctx){this.st=stage(ctx);this.p=phone(ctx);this.st.add(this.p)},
draw(t,lt,ctx){const{X,E,prog}=ctx;bg(ctx,'navy',t);const k=E.expoOut(prog(lt,-.1,.8)),f=E.cubicInOut(prog(lt,2.8,3.5));shadow(ctx,540,1800,300*k,.5);this.p.screen(lt<3.15?lt:lt-3.2,lt<3.15?1:2);this.p.scale.setScalar(3.2);this.p.position.set(0,-.78-(1-k)*5,0);this.p.rotation.set(-.03,.2-.05*lt+(1-k)*-3+f*6.2832,0);this.st.draw(X);
 const S=[['حمّلها مجاناً',0,2.75],['اكتب أي كلمة',3.15,5.85],['واحفظها بالمفضلة',6.05,99]];S.forEach(([a,s,o],i)=>{pill(ctx,'الخطوة '+(i+1),228,54,s+.05,lt,{bg:BLUE,out:o});line(ctx,a,418,i===2?108:138,s+.15,lt,{color:'#fff',out:o})})}});

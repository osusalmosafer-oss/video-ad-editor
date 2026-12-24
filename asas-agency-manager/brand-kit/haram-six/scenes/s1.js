import {bg,line,pill,stage,NAVY,SKY,shadow} from './lib.js';
MOTION.scene({id:'s1',start:0,end:3,setup(ctx){this.st=stage(ctx);this.n=ctx.extrudedText('6',{family:'Cairo',weight:900,size:460,height:4.6,depth:.95,layers:26,color:'#FFFFFF',sideColor:'#9CCBFF',sideColor2:NAVY});this.st.add(this.n);
 this.p=ctx.particles3D({count:150,seed:4,geometry:'rounded',color:SKY,spawn:(i,r)=>{const a=r()*6.283,v=r.range(3,8);return{p:[0,-.6,0],v:[Math.cos(a)*v*.6,Math.sin(a)*v,r.range(-2,3)],s:r.range(.05,.16),delay:.32,life:r.range(.9,2),color:r.pick(['#ffffff',SKY,NAVY])}},gravity:-5});this.st.add(this.p.mesh)},
draw(t,lt,ctx){const{X,at,E}=ctx;bg(ctx,'blue',t);const k=at(lt,0,.36,'expoIn'),z=9.2*(1-k),sq=lt>.36?Math.exp(-(lt-.36)*9)*Math.sin((lt-.36)*34)*.09:0;
 X.save();const sh=lt>.36?Math.exp(-(lt-.36)*7)*22:0;X.translate(Math.sin(lt*90)*sh,Math.cos(lt*77)*sh);
 shadow(ctx,540,1500,430*k,.4);this.n.position.set(0,-.75,z);this.n.scale.set(1.75*(1+sq),1.75*(1-sq),1.5);this.n.rotation.y=.55*(1-k)-.34+.3*Math.sin(lt*1.3);this.n.rotation.x=.06;this.p.update(lt);this.st.orbit(.0,.03,12-.5*lt,[0,0,0]);this.st.draw(X);X.restore();
 line(ctx,'لا تدخل الحرم',400,148,.02,lt+.25,{color:'#fff'});pill(ctx,'قبل ما تعرف هذي الستة',560,74,.75,lt,{bg:NAVY})}});

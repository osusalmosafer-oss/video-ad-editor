import {bg,head,line,pill,small,stage,mat,box,cyl,put,shadow,BLUE,NAVY,SKY} from './lib.js';
MOTION.scene({id:'s2',start:3,end:9,setup(ctx){const st=this.st=stage(ctx),T=ctx.THREE,g=this.g=new T.Group(),b=mat(ctx,BLUE),n=mat(ctx,NAVY),s=mat(ctx,'#DCE8FA',{m:.6,r:.25});
 put(g,box(ctx,1.9,2.5,.95,.2,b),0,0,0);for(let i=-3;i<=3;i++)put(g,box(ctx,.1,2.1,.06,.03,mat(ctx,'#1B62C9')),i*.24,0,.48);
 [[-1,1],[1,1],[-1,-1],[1,-1]].forEach(([x,y])=>put(g,box(ctx,.34,.34,1,.12,n),x*.83,y*1.13,0));
 [-.45,.45].forEach(x=>put(g,cyl(ctx,.045,1.1,s),x,1.75,-.2));put(g,box(ctx,1.1,.16,.18,.07,n),0,2.3,-.2);this.w=[[-.7,.3],[.7,.3],[-.7,-.3],[.7,-.3]].map(([x,z])=>{const m=cyl(ctx,.17,.13,n);m.rotation.z=Math.PI/2;return put(g,m,x,-1.42,z)});
 put(g,box(ctx,.5,.3,.05,.05,mat(ctx,'#ffffff')),0,.8,.52);st.add(g)},
draw(t,lt,ctx){const{X,at,H}=ctx,c=ctx.prog(lt,3.45,3.85),kc=ctx.E.expoInOut(c);bg(ctx,'white',t);
 if(kc>0){X.save();X.beginPath();X.arc(540,1010,2300*kc,0,6.3);X.clip();bg(ctx,'navy',t);X.restore()}
 head(ctx,lt,1,kc<.6);const k=at(lt,-.1,.9,'expoOut'),hop=lt>1.45&&lt<2.05?Math.sin((lt-1.45)/.6*Math.PI):0;shadow(ctx,540+(1-k)*900,1548,300*(1-hop*.3),.32*(1-kc));
 // hour ring
 if(kc>0){const r=430,hrs=4*at(lt,3.9,5.1,'cubicInOut');X.save();X.lineCap='round';for(let i=0;i<4;i++){const a0=-Math.PI/2+i*Math.PI/2+.07,a1=a0+Math.PI/2-.14,f=ctx.clamp(hrs-i,0,1);X.lineWidth=40;X.strokeStyle='rgba(255,255,255,.14)';X.beginPath();X.arc(540,1010,r*kc,a0,a1);X.stroke();if(f>0){X.strokeStyle=i%2?SKY:BLUE;X.beginPath();X.arc(540,1010,r,a0,a0+(a1-a0)*f);X.stroke()}}X.restore()}
 this.g.position.set((1-k)*6,-.85+hop*.6+kc*.5,0);this.g.rotation.set(.1,-.5+(1-k)*2.4+hop*6.283*.5*0+.35*Math.sin(lt*1.4)+(lt>1.45?ctx.E.expoInOut(ctx.prog(lt,1.45,2.05))*6.283:0),(1-k)*-.35);this.g.scale.setScalar(.8-.2*kc);this.w.forEach(m=>m.rotation.x=lt*8*(1-k));this.st.draw(X);
 line(ctx,'شنطتك معك؟',430,128,.15,lt,{out:1.4,accent:[0]});line(ctx,'احفظها في الحرم',360,104,1.55,lt,{out:3.4});
 pill(ctx,'مجاناً',535,132,1.85,lt,{out:3.4});
 line(ctx,'لمدة 4 ساعات',400,142,3.75,lt,{color:'#fff',accent:[1,2],acol:SKY});small(ctx,'وبعدها تنتقل للمستودع الرئيسي',1545,52,4.6,lt,'#fff')}});

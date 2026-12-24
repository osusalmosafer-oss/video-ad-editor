import {bg,line,small,BLUE,NAVY,SKY} from './lib.js';
const R=[['ثنائية',2],['ثلاثية',3],['رباعية',4],['جناح بغرفة',2],['جناح بغرفتين',4]];
function cs(X,x,y,c){X.fillStyle=c;X.beginPath();X.roundRect(x-17,y-22,34,46,8);X.fill();X.strokeStyle=c;X.lineWidth=5;X.beginPath();X.moveTo(x-8,y-22);X.lineTo(x-8,y-36);X.lineTo(x+8,y-36);X.lineTo(x+8,y-22);X.stroke()}
MOTION.scene({id:'s8',start:29,end:33,draw(t,lt,ctx){const{X,E,prog}=ctx;bg(ctx,'white',t);line(ctx,'غرفتك تكفي كم؟',360,104,.05,lt,{accent:[2]});
 R.forEach((r,i)=>{const s=.25+i*.15,k=E.expoOut(prog(lt,s,s+.5));if(k<=0)return;const y=555+i*182,dk=i>2;X.save();X.translate(520+(1-k)*(i%2?-700:700),y);X.scale(1,Math.max(.05,Math.sin(k*Math.PI/2)));
  X.shadowColor='rgba(31,36,73,.22)';X.shadowBlur=26;X.shadowOffsetY=12;X.fillStyle=dk?NAVY:BLUE;X.beginPath();X.roundRect(-410,-78,820,156,40);X.fill();X.shadowColor='transparent';
  X.fillStyle='#fff';X.beginPath();X.arc(-325,0,56,0,6.3);X.fill();ctx.text(X,String(r[1]),-325,31,{family:'Cairo',weight:900,size:88,color:dk?NAVY:BLUE,align:'center'});
  for(let n=0;n<r[1];n++){const q=E.backOut?E.backOut(prog(lt,s+.35+n*.07,s+.6+n*.07)):prog(lt,s+.35+n*.07,s+.6+n*.07);if(q>0){X.save();X.translate(-225+n*48,4);X.scale(q,q);cs(X,0,0,dk?SKY:'#fff');X.restore()}}
  ctx.text(X,r[0],370,24,{family:'Cairo',weight:900,size:66,color:'#fff',align:'right',maxWidth:400});X.restore()});
 small(ctx,'وقد تختلف في بعض الفنادق',1465,48,1.5,lt,NAVY)}});

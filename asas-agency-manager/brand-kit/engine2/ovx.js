
// دخول الكتابة: rise الأصلي، slam ضربة، blur تركيز، box صندوق أزرق، side من الجنب، drop من فوق، flip قلبة
function wordsK(p,y,z,ws,o={}){const K=o.k;if(!K||K=='rise')return words(p,y,z,ws);const d=el(p,'a',`top:${y}px;font-size:${z}px;line-height:1.5`);
ws.forEach(([t,at,c],i)=>{const n=document.createElement('span');n.textContent=t;n.style.cssText='display:inline-block;will-change:transform;'+(c?`color:${c};`:'');if(K=='box'&&c)n.style.cssText+='background:#2884FF;color:#fff;border-radius:.18em;padding:0 .2em .06em;line-height:1.32;text-shadow:none;transform-origin:100% 50%;';if(K=='flip')n.style.transformOrigin='50% 100%';d.append(n);if(i<ws.length-1)d.append(' ');
an.push(t=>{const q=t-at,k=bk(q/.3),e=eo(q/.36);let T='',op=q<0?0:1,f='';
if(K=='slam'){const s=q<0?2.7:1+1.7*Math.pow(1-cl(q/.17),2)+(q>.17?.05*Math.exp(-(q-.17)*14)*Math.cos((q-.17)*60):0);T=`scale(${s})`;op=cl(q/.06)}
else if(K=='blur'){const u=eo(q/.7);f=`blur(${(1-u)*26}px)`;T=`scale(${1.22-.22*u})`;op=cl(q/.35)}
else if(K=='box'){T=c?`scaleX(${eo(q/.3)})`:`translateY(${(1-e)*60}px)`;op=q<0?0:cl(q/.1)}
else if(K=='side'){T=`translateX(${(1-e)*(i%2?-420:420)}px) skewX(${(1-e)*(i%2?18:-18)}deg)`;op=cl(q/.12)}
else if(K=='drop'){T=`translateY(${(k-1)*320}px) rotate(${(1-k)*(i%2?7:-7)}deg)`;op=cl(q/.08)}
else if(K=='flip'){T=`perspective(900px) rotateX(${(1-k)*-95}deg)`;op=cl(q/.08)}
n.style.transform=T;n.style.opacity=op;n.style.filter=f||'none'})});return d}

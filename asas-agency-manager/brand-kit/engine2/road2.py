# road2.py : مسار مزار بالصور. باص يمشي على الخط ويقف عند كل محطة، ومع الضربة تنفتح صورة المكان الحقيقية
import base64,json,cv2,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# النوع: 2 نقطة انطلاق، 1 ينزلك، 0 تمر عليه. آخر رقم في fx للقص الأفقي، وfy للرأسي
ST2=[('فيرمونت برج الساعة',2,'fair',.5,'الانطلاق 2:30 م'),('فندق أنجم',2,'anjum',.42,'الانطلاق 3:00 م'),('متحف السيرة النبوية',0,'seera',.95,''),('بئر طوى',0,'tuwa',.5,''),('مسجد الجن',0,'jinn',.5,''),('الجمرات',0,'jam2',.5,''),('منى',0,'mina',.5,''),('مزدلفة',0,'muz',.62,''),('جبل الرحمة',1,'rahma',.5,''),('مسجد نمرة',0,'nam',.8,''),('مسجد البيعة',1,'bay5',.5,''),('حي حراء الثقافي',1,'nour',.5,'عند جبل النور')]
FY={'fair':.9}
CW,CH_=610,450;GAP=790;CY=880;TV=.6
def times():
    a=.35;T=[]
    for i,s in enumerate(ST2):T.append(round(a,3));a+=(1.45 if s[1] else 1.0)+TV
    return T,round(a-TV+.1,2)
def img(k,fx):
    m=cv2.imread(f'{B}mzr/ph/{k}.jpg')
    if m is None:print('⚠ صورة ناقصة',k);m=cv2.imread(f'{B}mzr/ph/clock.jpg')
    h,w=m.shape[:2];r=CW/CH_
    if w/h>r:q=int(h*r);x=int((w-q)*fx);m=m[:,x:x+q]
    else:q=int(w/r);y=int((h-q)*FY.get(k,.5));m=m[y:y+q]
    m=cv2.resize(m,(CW*3//2,CH_*3//2),interpolation=cv2.INTER_AREA);return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',m,[1,90])[1]).decode()
def ROAD2():
    n=len(ST2);X=lambda i:265 if i%2 else 815;A,D=times()
    P=[(X(i),i*GAP) for i in range(n)]
    path='M%d %d'%P[0]+''.join(' C%d %d %d %d %d %d'%(P[i-1][0],P[i-1][1]+GAP*.52,x,y-GAP*.52,x,y) for i,(x,y) in list(enumerate(P))[1:])
    full='M%d -900 L%d %d'%(P[0][0],*P[0])+path[path.index(' C') if ' C' in path else 0:]+' L%d %d'%(P[-1][0],P[-1][1]+1200)
    H=n*GAP+1300;Y=''.join
    pins=Y(f'<div class="pn" style="position:absolute;left:{x-54}px;top:{y-54}px;width:108px;height:108px;border-radius:50%;background:{"#2884FF" if s[1] else "#fff"};border:14px solid {"#fff" if s[1] else "#6FD0FF"};box-sizing:border-box"></div>' for (x,y),s in zip(P,ST2))
    cards=''
    for i,((x,y),s) in enumerate(zip(P,ST2)):
        cx=350 if x>540 else 730;nm,k,ph,fx,sub=s
        cards+=f'<div class="cd" style="position:absolute;left:{cx-CW//2}px;top:{y-CH_//2-70}px;width:{CW}px;opacity:0"><div style="width:{CW}px;height:{CH_}px;border-radius:44px;border:11px solid {"#2884FF" if k else "#fff"};box-sizing:border-box;overflow:hidden;box-shadow:0 30px 80px rgba(3,8,30,.75);background:#000"><img src="{img(ph,fx)}" style="width:100%;height:100%;object-fit:cover;display:block"></div><div style="text-align:center;direction:rtl;font-weight:900;font-size:{92 if len(nm)<13 else 78 if len(nm)<17 else 66}px;line-height:1.3;margin-top:12px;white-space:nowrap;color:#fff;text-shadow:0 6px 24px rgba(5,10,35,.9)">{nm}</div><div style="text-align:center;direction:rtl"><span style="display:inline-block;font-size:50px;font-weight:800;line-height:1.3;color:{"#fff" if k else "#6FD0FF"};background:{"#2884FF" if k else "transparent"};border-radius:28px;padding:{"2px 34px 12px" if k else "0"}">{sub if k==2 else ("ينزلك هنا" if k else "تمر عليه") if not sub else "ينزلك هنا، "+sub}</span></div></div>'
    W=lambda cx:f'<g class="wh" style="transform-origin:{cx}px 104px"><circle cx="{cx}" cy="104" r="20" fill="#1F2449" stroke="#fff" stroke-width="6"/><path d="M{cx} 90V118M{cx-14} 104H{cx+14}" stroke="#6FD0FF" stroke-width="5"/></g>'
    win=Y(f'<rect x="{x}" y="22" width="32" height="32" rx="7" fill="#1F2449"/>' for x in (18,56,94))
    bus='<svg width="230" height="130" viewBox="0 0 230 130" style="overflow:visible"><g class="lt" opacity=".9"><path d="M218 78L330 50V112Z" fill="url(#hl)"/></g><defs><linearGradient id="hl"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><g class="pf">'+Y(f'<circle class="p{q}" cx="0" cy="104" r="12" fill="#CFE0FF" opacity="0"/>' for q in range(4))+'</g><g class="bd" style="transform-origin:115px 104px"><rect x="6" y="8" width="216" height="94" rx="22" fill="#fff"/><path d="M6 66H222V84A18 18 0 0 1 204 102H24A18 18 0 0 1 6 84Z" fill="#2884FF"/>'+win+'<rect x="134" y="22" width="34" height="70" rx="6" fill="#6FD0FF"/><rect class="dr" x="134" y="22" width="34" height="70" rx="6" fill="#1F2449" stroke="#fff" stroke-width="3"/><path d="M176 22H204A14 14 0 0 1 218 36V62H176Z" fill="#1F2449"/><rect class="bk" x="3" y="72" width="9" height="18" rx="4" fill="#fff"/><rect x="214" y="72" width="9" height="16" rx="4" fill="#CFE0FF"/></g>'+W(56)+W(190)+'</svg>'
    return f"""{{const d=el(s,'t','left:0;top:0;width:1080px;height:1920px;background:rgba(16,22,56,.8)');s.prepend(d);const o=el(s,'t','left:0;top:0;width:1080px;height:1920px;overflow:hidden;-webkit-mask-image:linear-gradient(transparent 370px,#000 500px)','<div style="position:absolute;left:0;top:0;width:1080px;height:{H}px"><svg width="1080" height="{H}" style="position:absolute;left:0;top:0;overflow:visible"><path d="{full}" fill="none" stroke="#33407F" stroke-width="64" stroke-linecap="round"/><path class="ln" d="{path}" fill="none" stroke="#2884FF" stroke-width="64" stroke-linecap="round"/><path d="{full}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="7" stroke-dasharray="34 30"/></svg>{pins}<div class="bs" style="position:absolute;left:0;top:0;width:230px;height:130px;filter:drop-shadow(0 10px 18px rgba(3,8,30,.7))">{bus}</div>{cards}</div>');
const g=o.firstElementChild,ln=g.querySelector('.ln'),L=ln.getTotalLength(),bs=g.querySelector('.bs'),C2=[...g.querySelectorAll('.cd')],PN=[...g.querySelectorAll('.pn')],AT={json.dumps(A)},TV={TV},K=s.style,Q=c=>bs.querySelector(c),WH=[...bs.querySelectorAll('.wh')],KD={json.dumps([1 if s[1] else 0 for s in ST2])};
const LEN=[];{{const N=1200;let j=0;for(let k=0;k<=N;k++){{const l=L*k/N,p=ln.getPointAtLength(l);while(j<{n}&&p.y>=j*{GAP}-1.5){{LEN.push(l);j++}}}}while(LEN.length<{n})LEN.push(L)}}ln.style.strokeDasharray=L+' '+L;
an.push(t=>{{const u=t-R(0);let i=0;while(i<AT.length-1&&u>=AT[i+1]-TV)i++;let l,y;if(i==0){{l=LEN[0];y=0}}else{{const q=cl((u-AT[i]+TV)/TV),e=q<.5?4*q*q*q:1-Math.pow(-2*q+2,3)/2;l=LEN[i-1]+(LEN[i]-LEN[i-1])*e;y=((i-1)+e)*{GAP}}}
ln.style.strokeDashoffset=L-l;const p=ln.getPointAtLength(l),qq=i?cl((u-AT[i]+TV)/TV):1,mv=qq<1?Math.sin(Math.PI*qq):0,dir=i%2?-1:1,pd=i?-dir:1,tn=cl((qq-.02)/.14),fc=i?(pd+(dir-pd)*tn):1,st=u-AT[i],hop=mv*Math.abs(Math.sin(u*19))*7,pit=(qq<1&&i?(qq<.5?-7*Math.sin(Math.PI*2*qq):-9*Math.sin(Math.PI*2*qq)):0)+(st>=0&&i?-8*Math.exp(-st*6)*Math.cos(st*20):0),lean=mv*13;
bs.style.transform='translate('+(p.x-115)+'px,'+(p.y-150)+'px) scaleX('+(Math.abs(fc)<.12?.12:fc)+') rotate('+lean+'deg)';
Q('.bd').style.transform='translateY('+(-hop+(mv<.05?Math.sin(t*30)*.8:0))+'px) rotate('+pit+'deg)';WH.forEach(w=>w.style.transform='rotate('+(l/20*57.3)+'deg)');
Q('.dr').style.transform='translateX('+(-32*(KD[i]&&st>0?cl((st-.12)/.18)*(1-cl((st-1.12)/.2)):0))+'px)';Q('.bk').setAttribute('fill',qq>.55&&st<.5?'#6FD0FF':'#fff');Q('.lt').style.opacity=.45+.5*mv;
for(let z=0;z<4;z++){{const f=(u*3.2+z/4)%1;const c=Q('.p'+z);c.setAttribute('cx',-10-90*f);c.setAttribute('cy',100-26*f);c.setAttribute('r',8+20*f);c.setAttribute('opacity',mv*.55*(1-f))}}g.style.transform='translateY('+({CY}-y)+'px)';
C2.forEach((c,k)=>{{const w=u-AT[k]+.04,m=cl(w/.16),z=w<0?1.7:1+.7*Math.pow(1-m,2)+(w>.16?.045*Math.exp(-(w-.16)*13)*Math.cos((w-.16)*55):0);c.style.opacity=(w<0?0:cl(w/.05))*(k<AT.length-1?1-cl((u-AT[k+1]+TV-.06)/.2):1);c.style.transform='scale('+z+') rotate('+((k%2?1.6:-1.6)*(1+1.8*Math.pow(1-m,2)))+'deg)';const pz=w<0?1:1+.5*Math.exp(-w*7);PN[k].style.transform='scale('+pz+')'}})}})}}"""
if __name__=='__main__':print(times())

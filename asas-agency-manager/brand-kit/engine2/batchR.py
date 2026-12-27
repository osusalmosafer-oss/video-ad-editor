import sys;sys.path.insert(0,'kit')
# 172 الطريق كامل لجبل عمر، نسخة الشرح الطويلة لصوت المالك (27 ديسمبر 2026): من وين تدخل، الدوار يمين للعنوان، وثالث مخرج يسار لباقي الفنادق
exec(open('kit/batchJC.py').read().split('# 159 وصلت')[0])
RB_="""{const u0=R(%s),card=el(s,'t','%s','<svg viewBox="0 0 400 400" width="%d" height="%d"><g fill="none" stroke="#D5DEEF" stroke-width="54"><path d="M200 400V280M400 200H280M200 0V120M0 200H120"/><circle cx="200" cy="200" r="80"/></g><g fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 9"><path d="M200 400V292M400 200H292M200 0V108M0 200H108"/></g><circle cx="200" cy="200" r="50" fill="#BFE3FB"/>%s<path class="rt" d="%s" fill="none" stroke="#2884FF" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><g class="car"><circle r="19" fill="#1F2449"/><path d="M-8 -8L11 0L-8 8Z" fill="#fff"/></g></svg>');
const p=card.querySelector('.rt'),c=card.querySelector('.car'),L=p.getTotalLength(),K=%s;p.style.strokeDasharray=L;const nb=[...card.querySelectorAll('.nb')];
an.push(t=>{const v=t-u0;card.style.opacity=v<0?0:1;let q=K[0][1];for(let i=0;i<K.length-1;i++){const a=K[i],b=K[i+1];if(v>=a[0])q=a[1]+(b[1]-a[1])*cl((v-a[0])/(b[0]-a[0]))}
p.style.strokeDashoffset=L*(1-q);const A=p.getPointAtLength(L*q),B0=p.getPointAtLength(Math.max(0,L*q-3)),B1=p.getPointAtLength(Math.min(L,L*q+3));c.setAttribute('transform','translate('+A.x+' '+A.y+') rotate('+Math.atan2(B1.y-B0.y,B1.x-B0.x)*180/Math.PI+')');
nb.forEach(e=>{const h=+e.dataset.q,on=q>=h&&%s;e.setAttribute('transform',e.dataset.p+' scale('+(on?1.25:1)+')');e.querySelector('circle').setAttribute('fill',on?'#2884FF':'#1F2449')})})}"""
PR="M212 398L212 285Q214 279 222 277A80 80 0 0 0 277 222Q279 214 286 212L370 212"
PL="M212 398L212 285Q214 279 222 277A80 80 0 1 0 123 178Q121 186 114 188L30 188"
NB=lambda qs:''.join(f'<g class="nb" data-q="{q}" data-p="translate({x} {y})"><circle r="21"/><text y="10" text-anchor="middle" font-size="29" font-weight="900" fill="#fff" font-family="Cairo">{n}</text></g>' for n,(x,y),q in zip((1,2,3),((330,166),(236,64),(66,234)),qs))
def MAP(path,K,size=460,css=None,t0=0,nb=(9,9,9),on='1'):
    return RB_%(t0,css or f'left:44px;top:250px;width:{size}px;height:{size}px;border-radius:44px;background:rgba(255,255,255,.95);box-shadow:0 18px 50px rgba(5,10,35,.35);overflow:hidden',size,size,NB(nb).replace("'","\\'"),path,json.dumps(K),on)
def V(d,n,a,l1,l2=None,q=(),tr='f',dd=None,js='',tx='side',**k):
    k.setdefault('z1',165);k.setdefault('z2',130);k.setdefault('at',.2)
    if l2 and k['z1']+k['z2']>325:r=325/(k['z1']+k['z2']);k['z1']=round(k['z1']*r);k['z2']=round(k['z2']*r)
    return (X(S(d,(R_(n),a,dd or round(d+.53,2)),l1,l2,js=js,room='cn_street',tr=tr,z=(1,1.0),**k),tx,mv='none'),list(q) or [['tog',.12,.45]])
BIGC='left:90px;top:300px;width:900px;height:900px;border-radius:70px;background:rgba(255,255,255,.96);box-shadow:0 26px 80px rgba(5,10,35,.4);overflow:hidden'
LB=lambda t,x,y,w,a,c='#1F2449':f"{{const d=el(s,'t','left:{x}px;top:{y}px;width:{w}px;height:92px;border-radius:46px;background:{c};text-align:center;font-size:{47 if len(t)>9 else 54}px;line-height:84px;font-weight:900;color:#fff;white-space:nowrap','{t}');an.push(t=>{{const u=t-R({a});d.style.opacity=u<0?0:cl(u/.08);d.style.transform='scale('+(u<0?1.4:1+.35*Math.exp(-u*9))+')'}})}}"

# رسمة الطريق كامل (رسم مبسط من عندنا، والاتجاهات متحقق منها على OpenStreetMap)
MAIN="M850 1105L520 985Q450 960 450 890L450 585Q452 566 470 561A62 62 0 1 0 419 451C395 465 325 470 325 395L325 100"
SIDE="M470 561A62 62 0 0 0 511 516Q516 506 530 505L820 505"
def FULL(d):
    L=[('ماريوت',60,790,300,1.5,0),('دبل تري',545,790,300,1.9,0),('النفق',545,690,220,2.4,1),('الدوار',160,560,220,3.0,1),('فندق العنوان',560,588,310,3.9,0),('أجنحة هيلتون',14,390,280,4.9,0),('حياة ريجنسي',14,285,280,5.3,0),('روتانا',375,285,220,5.6,0),('كونراد',14,180,280,5.9,0),('جميرا',14,75,280,6.3,0),('سوفيتيل',375,75,240,6.7,0)]
    h="""{const u0=R(0),card=el(s,'t','left:90px;top:235px;width:900px;height:1130px;border-radius:70px;background:rgba(255,255,255,.96);box-shadow:0 26px 80px rgba(5,10,35,.4);overflow:hidden','<svg viewBox="0 0 900 1130" width="900" height="1130"><g fill="none" stroke="#D5DEEF" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"><path d="M880 1118L20 800"/><path d="M450 960L450 585"/><circle cx="450" cy="505" r="62"/><path d="M512 505L880 505"/><path d="M400 468C375 478 325 465 325 395L325 60"/></g><path d="M450 745V620" stroke="#1F2449" stroke-width="58" opacity=".22"/><circle cx="450" cy="505" r="38" fill="#BFE3FB"/><text x="640" y="1100" font-size="0">.</text><path class="b" d="%s" fill="none" stroke="#6FD0FF" stroke-width="15" stroke-linecap="round"/><path class="a" d="%s" fill="none" stroke="#2884FF" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><g class="car"><circle r="22" fill="#1F2449"/><path d="M-9 -9L13 0L-9 9Z" fill="#fff"/></g></svg>');
const p=card.querySelector('.a'),q=card.querySelector('.b'),c=card.querySelector('.car'),L=p.getTotalLength(),Q=q.getTotalLength();p.style.strokeDasharray=L;q.style.strokeDasharray=Q;
const K=[[0,0],[.5,0],[3.0,.42],[3.9,.5],[4.6,.68],[6.9,1]];an.push(t=>{const v=t-u0;let k=0;for(let i=0;i<K.length-1;i++)if(v>=K[i][0])k=K[i][1]+(K[i+1][1]-K[i][1])*cl((v-K[i][0])/(K[i+1][0]-K[i][0]));p.style.strokeDashoffset=L*(1-k);q.style.strokeDashoffset=Q*(1-cl((v-3.3)/.6));q.style.opacity=v>3.3?1:0;const A=p.getPointAtLength(L*k),a=p.getPointAtLength(Math.max(0,L*k-3)),b=p.getPointAtLength(Math.min(L,L*k+3));c.setAttribute('transform','translate('+A.x+' '+A.y+') rotate('+Math.atan2(b.y-a.y,b.x-a.x)*180/Math.PI+')')})}"""%(SIDE,MAIN)
    for t,x,y,w,a,g in L:h+=LBS(t,90+x,235+y-37,w,a,'#2884FF' if g else '#1F2449')
    h+=LBS('طريق أم القرى',90+505,235+1010,0,.3,'')
    return h
def LBS(t,x,y,w,a,c):
    st=f"width:{w}px;height:78px;border-radius:39px;background:{c};text-align:center;font-size:{40 if len(t)>9 and w<300 else 46}px;line-height:70px;color:#fff" if c else "width:380px;text-align:right;font-size:40px;color:#1F2449"
    if not c:x,y=130,235+1010
    return f"{{const d=el(s,'t','left:{x}px;top:{y}px;{st};font-weight:900;white-space:nowrap','{t}');an.push(t=>{{const u=t-R({a});d.style.opacity=u<0?0:cl(u/.08);d.style.transform='scale('+(u<0?1.4:1+.35*Math.exp(-u*9))+')'}})}}"
SC=[
 V(6.4,27,6.4,'من وين *تدخل؟','لوحة جبل عمر',[['boomcin',.12,.8],['hit',1.0,.5]],tr='h',z1=150,z2=140),
 V(8.6,11,.6,None,None,q=[['whlow',.1,.4]]+[['tap',a,.45] for a in(1.5,1.9,2.4,4.9,5.3,5.6,5.9,6.3)]+[['hit',3.0,.6],['hit',3.9,.6],['hit',6.7,.7]],tr='d',js=FULL(8.6)+WK(1480,132,[['هذا',.2],['طريقك',.4,1],['كامل',.6]],'side')),
 V(4.6,27,19.6,'خلك *يمين','مع اللوحة',js=AW(680,.3,-1)),
 V(4.2,27,31.5,'أول فندق','*ماريوت',js=AW(100,.3,1),z1=135,z2=190),
 V(4.0,26,5.3,'على يمينك','*دبل *تري',js=AW(680,.3,-1,800),z1=135,z2=175,y=330),
 V(4.9,26,12.0,'على يسارك','*ماريوت',js=AW(100,.3,1),z1=135,z2=190,tr='f'),
 V(5.6,26,27.4,'ادخل *النفق',None,z1=190),
 V(4.4,25,2.2,'آخر النفق','*الدوار',[['ris1',1.2,.35]],z1=140,z2=200),
 V(9.4,21,.2,None,None,q=[['whlow',.1,.4],['tap',.5,.5],['hit',2.8,.6],['whlow',4.6,.4],['tap',6.2,.45],['tap',7.2,.45],['hit',8.2,.7]],tr='d',js=MAP(PR,[[.7,0],[2.9,1]],900,BIGC,nb=(.6,9,9))+MAP(PL,[[.3,0],[3.9,1]],900,BIGC,t0=4.5,nb=(.36,.52,.76))+LB('أنت هنا',630,1085,240,.4,'#2884FF')+LB('العنوان',742,850,220,2.8)+LB('باقي الفنادق',100,935,322,8.2)+WK(1330,150,[['الدوار',.2,1],['فيه',.4],['طريقين',.6]],'side')),
 V(7.4,25,7.0,'يمين مع *الدوار','لفندق العنوان',js=MAP(PR,[[0,.1],[2.4,.34],[6,.78],[7.4,1]],nb=(.6,9,9)),z1=150,z2=140,tr='f',q=[['tog',.12,.5],['hit',4.0,.6]]),
 V(3.4,24,.2,'اطلع مع','*الطلعة',js=AW(680,.3,-1),z1=140,z2=185),
 V(9.0,24,11.0,'*العنوان','قدامك',dd=13.1,z1=200,z2=140),
 V(4.0,23,1.6,'وصلت','*العنوان',[['boommetal',.15,.65]],z1=140,z2=200),
 V(6.4,6,11.4,'لباقي الفنادق','لا تطلع *يمين',[['swup',.05,.4],['hit',.3,.6]],tr='u',js=MAP(PL,[[0,.06],[6.4,.22]]),z1=140,z2=140),
 V(9.0,6,19.4,'كمل مع *الدوار',None,[['tog',.12,.5],['tap',2.2,.5],['tap',5.4,.5]],dd=13.4,js=MAP(PL,[[0,.24],[2.2,.36],[5.4,.52],[9,.68]],nb=(.36,.52,9)),z1=150),
 V(5.6,6,33.0,'ثالث *مخرج','على اليسار',[['hit',.12,.7],['hit',1.4,.6]],tr='f',js=MAP(PL,[[0,.7],[1.6,.78],[5.6,1]],nb=(.36,.52,.76)),z1=175,z2=145),
 V(8.6,21,17.6,'أجنحة *هيلتون','على يسارك',dd=9.3,js=AW(100,.3,1),z1=155,z2=135),
 V(5.2,20,8.2,'حياة *ريجنسي','على يسارك',js=AW(100,.3,1),z1=155,z2=135),
 V(3.9,5,1.2,'*روتانا','مقابله على اليمين',js=AW(680,.3,-1,800),y=330,z1=200,z2=112),
 V(8.0,20,33.2,'*كونراد','على يسارك',js=AW(100,.3,1),z1=200,z2=135),
 V(5.2,18,9.0,'بعده','*جميرا',z1=140,z2=210),
 V(4.4,1,.5,'وآخر *واحد',None,z1=170,y=330,q=[['ris1',1.6,.3]]),
 V(4.2,17,6.9,'*سوفيتيل','قدامك',y=330,z1=200,z2=140)]
G('172',SC,('وين *فندقك؟','أرسل لنا تاريخك'),(9,2.4,'كيف توصل','فنادق جبل عمر؟',165,140,1180),blur=(16,17,19,20))
KC={11:[(.79,0)],27:[(.72,1),(.78,0),(.78,0)],26:[(.67,.8),(.93,.3),(.79,0)],25:[(.77,0),(.73,0)],24:[(.70,0),(.71,0)],23:[None],6:[(.72,0),(.92,0),(.92,0)],21:[(.78,0),(.83,0)],20:[(.93,0),(.86,0)],5:[(.66,1)],18:[None],1:[(.83,.5)],17:[(.73,.63)]};o=[]
for l in open('f172/cuts.txt'):
    x=l.split()
    if x[1].startswith('jcx'):
        q=KC[int(x[1][4:6])].pop(0)
        if q:w,h=round(720*q[0]/2)*2,round(1280*q[0]/2)*2;o.append(f'{x[5]} crop={w}:{h}:{round((720-w)*q[1])}:0')
open('f172/crop.txt','w').write('\n'.join(o)+'\n')

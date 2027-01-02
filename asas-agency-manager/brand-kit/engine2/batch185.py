import sys;sys.path[:0]=['kit','aer']
# 185 وين فندقك حول الحرم؟ (2 يناير 2027). فكرة «خريطة فنادق حول الحرم» (4.6 مليون عند منافس، الموضوع فقط). المالك طلب لقطة أعلى وأوضح توضح كل الفنادق
# صورة Esri حقيقية، الأسماء من بوكينج، والمواقع من OpenStreetMap وبوكينج وفُحصت على سطح كل مبنى. الوصف يذكر «الصور الجوية: Esri, Maxar»
_l=open('kit/batchL4.py').read();exec(_l[:_l.index('\nif __name__')])
import cam185 as G
# المفتاح، عربي، إنجليزي، مركز الشارة على الشاشة، العرض
HA=[('raffles','رافلز','Raffles',400,675,210),('marwa','المروة ريحان','Al Marwa Rayhaan',880,800,300),('safwah','أبراج الصفوة','Al Safwah Towers',800,560,310),('mtowers','أبراج مكة','Makkah Towers',160,670,260),('kinda','إيلاف كندة','Elaf Kinda',162,922,260),('pullman','بولمان زمزم','Pullman ZamZam',440,895,300),('hajar','موفنبيك هاجر','Mövenpick Hajar',770,930,310),('maqam','سويس أوتيل المقام','Swissôtel Al Maqam',250,1125,440),('qibla','سويس أوتيل مكة','Swissôtel Makkah',866,1150,380),('fairmont','فيرمونت برج الساعة','Fairmont Clock Tower',560,1300,455)]
HB=[('tawhid','دار التوحيد','Dar Al Tawhid',850,480,290),('hsuites','هيلتون الأجنحة','Hilton Suites',300,510,340),('hyatt','حياة ريجنسي','Hyatt Regency',870,790,310),('rotana','روتانا جبل عمر','Rotana Jabal Omar',212,800,350),('conrad','كونراد','Conrad',900,1010,220),('jumeirah','جميرا','Jumeirah',930,1215,220),('sofitel','سوفيتيل جبل عمر','Sofitel Jabal Omar',215,1330,360)]
HC=[('sheraton','شيراتون','Sheraton',440,470,260),('anjum','أنجم','Anjum',920,640,210),('marriott','ماريوت','Marriott',640,900,230),('hconv','هيلتون المؤتمرات','Hilton Convention',790,1400,425),('dtree','دبل تري','DoubleTree',190,1010,250),('address','العنوان','Address',370,1535,230)]
HG=[(HA,G.A0,G.A1,'جهة أبراج الساعة','Clock Towers side'),(HB,G.B0,G.B1,'شارع إبراهيم الخليل','Ibrahim Al Khalil Street'),(HC,G.C0,G.C1,'جبل الكعبة وجبل عمر','Jabal Al Kaaba & Jabal Omar')]
fx=[('boomcin',.12,.85),('hit',.55,.6),('hit',1.35,.5)]
for g,a,b,_,_ in HG:
    fx.append(('boombig',a-.3,.6))
    for i in range(len(g)):fx.append(('tap' if i%2 else 'tog',a+i*G.ST,.6))
fx+=[('boomcin',G.Q-.2,.75),('hit',G.Q+.8,.5),('tap',G.Q+1.6,.5),('tog',G.Q+2.15,.5),('tap',G.Q+2.7,.5),('hit',G.Q+3.1,.4)]
MK('185',[C(G.D,('aer/base2.mp4',0),'أ',None,(.1,),'x',mv='none',tr='h',room='haram',fx=fx)],('احفظها','*لعمرتك'),'Save it for your Umrah',(0,.6,'وين فندقك','حول الحرم؟',170,170,330),V42,blur=())
def done():
    p='f185/ov.html';h=open(p).read();i=h.index('two(S[0]');e=h.index('\n',i);h=h[:i]+h[e+1:]
    cs=[[round(v,1) for v in G.cam(n/30)] for n in range(int((G.D+.5)*30)+2)]
    SH="text-shadow:0 3px 16px rgba(5,10,35,.95)"
    js="const CM="+json.dumps(cs,separators=(',',':'))+""";const cm=t=>{const f=Math.max(0,Math.min(CM.length-1.001,t*30)),i=Math.floor(f),u=f-i;return [0,1,2].map(j=>CM[i][j]*(1-u)+CM[i+1][j]*u)};const sc=(x,y,t)=>{const c=cm(t),k=1080/c[2];return [(x-c[0])*k+540,(y-c[1])*k+960]};
const DT=(x,y,a,b,q0,q1)=>{const d=el(FX,'t','left:0;top:0;width:30px;height:30px;border-radius:15px;background:#2884FF;border:6px solid #fff;box-sizing:border-box;box-shadow:0 2px 12px rgba(5,12,40,.8)');an.push(t=>{const p=sc(x,y,t),on=t>=a&&t<b||t>=q0&&t<q1;d.style.opacity=on?1:0;const s0=t>=q0?q0:a;d.style.transform=`translate(${p[0]-15}px,${p[1]-15}px) scale(${1+.9*Math.exp(-(t-s0)*8)})`})};
const PL=(x,y,a,b,ar,en,px,py,w,st)=>{const ln=el(FX,'t','left:0;top:0;height:6px;background:#fff;transform-origin:0 50%;box-shadow:0 2px 8px rgba(5,12,40,.6)'),d=el(FX,'t',`left:0;top:0;width:${w}px;height:112px;border-radius:30px;color:#fff;text-align:center;box-shadow:0 12px 34px rgba(5,12,40,.55)`,`<div style="font-weight:900;font-size:${/^(سويس|سوفيتيل)/.test(ar)?41:46}px;line-height:66px;direction:rtl;white-space:nowrap">${ar}</div><div style="font-weight:700;font-size:30px;line-height:32px;direction:ltr;white-space:nowrap;color:#E6F0FF">${en}</div>`);
an.push(t=>{const q=sc(x,y,t),o=t<a||t>=b?0:cl((t-a)/.08)*cl((b-t)/.1),on=t<a+st,k=bk((t-a)/.3);d.style.opacity=o;ln.style.opacity=o;d.style.background=on?'#2884FF':'rgba(31,36,73,.92)';d.style.zIndex=on?9:2;ln.style.zIndex=1;const s=(1.45-.45*k)*(on?1.1:.9+.2*Math.exp(-(t-a-st)*9));d.style.transform=`translate(${px-w/2}px,${py-56}px) scale(${s})`;const L=Math.hypot(q[0]-px,q[1]-py);ln.style.width=L+'px';ln.style.transform=`translate(${px}px,${py-3}px) rotate(${Math.atan2(q[1]-py,q[0]-px)}rad)`})};
"""
    js+="for(const [a,b] of [[0,2.5],[%.2f,%.2f]]){const g=el(FX,'t','left:0;top:0;width:1080px;height:960px;z-index:0;background:linear-gradient(rgba(10,18,48,.72),rgba(10,18,48,.6) 70%%,rgba(10,18,48,0))');an.push(t=>{g.style.opacity=t>=a&&t<b?(a?cl((t-a)/.2):1)*(b<4?cl((b-t)/.25):1):0})}\n"%(G.Q-.2,G.D)
    js+="{const g=el(FX,'t','left:0;top:0;width:1080px;height:430px;z-index:0;background:linear-gradient(rgba(10,18,48,.75),rgba(10,18,48,.5) 65%%,rgba(10,18,48,0))');an.push(t=>{g.style.opacity=t>2.6&&t<%.2f?1:0})}\n"%(G.Q-.5)
    for g,a,b,ar,en in HG:
        for i,(k,n,e,x,y,wd) in enumerate(g):
            X,Y=G.P[k];t=round(a+i*G.ST,2)
            js+=f"PL({X:.1f},{Y:.1f},{t},{b+.1:.2f},{json.dumps(n,ensure_ascii=False)},{json.dumps(e,ensure_ascii=False)},{x},{y},{wd},{G.ST});DT({X:.1f},{Y:.1f},{t},{b+.1:.2f},{G.Q-.1:.2f},{G.D});\n"
        js+=f"life(el(FX,'a','top:205px;left:30px;width:810px;font-weight:900;font-size:64px;line-height:90px;color:#fff;{SH}','{ar}<div style=\"font-weight:700;font-size:36px;line-height:44px;direction:ltr\">{en}</div>'),{a-.25:.2f},{b+.1:.2f});\n"
    js+=f"life(words(FX,330,160,[['وين',.12],['فندقك',.5,B]]),.1,2.5);life(words(FX,520,160,[['حول',.95],['الحرم؟',1.3]]),.9,2.5);life(el(FX,'a','top:775px;font-weight:700;font-size:56px;color:#fff;direction:ltr;{SH}','Hotels around the Haram'),.15,2.5);\n"
    q=G.Q;js+=f"life(words(FX,300,150,[['أي',{q:.2f}],['واحد',{q+.2:.2f}]]),{q:.2f},{G.D});life(words(FX,470,150,[['سكنت',{q+.45:.2f},B],['فيه؟',{q+.7:.2f},B]]),{q:.2f},{G.D});life(el(FX,'a','top:688px;font-weight:700;font-size:54px;color:#fff;direction:ltr;{SH}','Which one have you stayed in?'),{q:.2f},{G.D});\n"
    j=h.index('end(S[1]');open(p,'w').write(h[:j]+js+h[j:])
if __name__=='__main__':
    E=json.load(open('kit/en_185.json'));E['lines']=[l for l in E['lines'] if l[0]!='x'];json.dump(E,open('kit/en_185.json','w'),ensure_ascii=False,indent=0)
    import subprocess;subprocess.run(['python3','kit/en.py','185'],check=True);done();print({k:round(getattr(G,k),2) for k in('A0','A1','B0','B1','C0','C1','Q','D')})

import sys;sys.path[:0]=['kit','aer']
# 185 فنادق حول الحرم (2 يناير 2027). المالك: صورة ثابتة للحرم، ومعلومة واضحة سريعة بـ18 ثانية. كل الأسماء ظاهرة من أول لحظة ولا حركة كاميرا
# الصورة: Saudipics من Wikimedia Commons برخصة CC BY-SA 4.0، والوصف يذكرها. كل مبنى طوبق مع مواقع OpenStreetMap وبوكينج (fit2.py)
_l=open('kit/batchL4.py').read();exec(_l[:_l.index('\nif __name__')])
import lay185 as Y
DD=18.3;END=18 # يُقص عند 18 بلا لقطة ختام: المالك «أهم شيء تعلق المشاهد إلى آخر ثانية»، والإعلان في النهاية يخرّجه
# سؤال بأول لحظة، واستبعاد مجموعة بعد مجموعة، والجواب في آخر ثانيتين. شذا مكة صار «تلال جبل الكعبة» (Trip.com وExpedia)
G1=['fairmont','raffles','marwa','pullman','hajar','maqam','qibla'];G2=['conrad','hyatt','hsuites','jumeirah','address','hconv','dtree','marriott'];G4=['safwah','mtowers','raffles','tawhid','anjum','tilal','sheraton']
T=[0,3.6,7.6,11.8,16]
GR=[('فندق شذا تغيّر اسمه.. وينه؟','Shaza hotel has a new name. Find it',56),('أبراج الساعة 7 فنادق، مو منها','Clock Towers: 7 hotels. Not here',54),('وجبل عمر 10 فنادق، ولا منها','Jabal Omar: 10 hotels. Not here',56),('باقي 7 فنادق.. عرفته؟','7 hotels left. Found it?',64),('شذا صار اسمه تلال','Shaza is now Tilal',66)]
OR=['fairmont','raffles','marwa','pullman','hajar','maqam','qibla','safwah','mtowers','jumeirah','conrad','hyatt','hsuites','tawhid','address','hconv','dtree','marriott','anjum','tilal','sheraton']
BH={'raffles':('إيلاف كندة','Elaf Kinda'),'conrad':('سوفيتيل','Sofitel'),'hyatt':('روتانا','Rotana')}
fx=[]
MK('185',[C(DD,('aer/base3.mp4',0),'أ',None,(.1,),'x',mv='none',tr='h',room='haram',fx=fx)],('احفظها','*لعمرتك'),'Save it for your Umrah',(0,.6,'فنادق','حول الحرم',170,170,330),V42,blur=())
def JS():
    P=json.load(open('aer/lay185.json'));SH='text-shadow:0 3px 14px rgba(5,10,35,.55)'
    js="""const LN=(x,y,px,py)=>{const L=Math.hypot(x-px,y-py);el(FX,'t',`left:${px}px;top:${py-2}px;width:${L}px;height:4px;background:#fff;transform-origin:0 50%;transform:rotate(${Math.atan2(y-py,x-px)}rad);box-shadow:0 0 6px rgba(5,12,40,.85);z-index:1`)};
const PL=(x,y,px,py,w,h,ar,en,a,b2,z,n)=>{const q=(n,e,t,k,z)=>`<div style="position:absolute;left:0;top:${t}px;width:100%;text-align:center"><div style="font-weight:900;font-size:${z}px;line-height:51px;direction:rtl;white-space:nowrap">${k?'<span style="line-height:0;font-size:24px;font-weight:700;color:#9DD9FF">وخلفه </span>':''}${n}</div><div style="font-weight:700;font-size:20px;line-height:21px;direction:ltr;white-space:nowrap;color:#D5E6FF">${k?'behind it: ':''}${e}</div></div>`;
const d=el(FX,'t',`left:${px-w/2}px;top:${py-h/2}px;width:${w}px;height:${h}px;border-radius:22px;background:rgba(31,36,73,.95);border:2px solid rgba(255,255,255,.85);z-index:3;box-shadow:0 6px 18px rgba(5,12,40,.45)`,q(ar,en,-1,0,z)+(b2?'<div style="position:absolute;left:18px;right:18px;top:75px;height:2px;background:rgba(255,255,255,.3)"></div>'+q(b2[0],b2[1],73,1,z):'')),o=el(FX,'t',`left:${x-11}px;top:${y-11}px;width:22px;height:22px;border-radius:11px;background:#2884FF;border:4px solid #fff;box-shadow:0 0 8px rgba(5,12,40,.9);z-index:2`);
const H=b2&&n=='raffles',LB=(st)=>{const u=el(d,'t','left:0;width:100%;background:#2884FF;z-index:-1;opacity:0;'+st);d.style.isolation='isolate';return u},R='border-radius:20px;top:0;height:'+(h-4)+'px';
const A=H?LB('top:0;height:76px;border-radius:20px 20px 0 0'):LB(R),Z=H?LB('top:76px;height:72px;border-radius:0 0 20px 20px'):A;const w1=(t,a,b)=>io((t-a)/.35)*(1-io((t-b)/.35));
an.push(t=>{const g1=a&1?w1(t,T1,T2):0,g2=a&2?w1(t,T2,T3):0,g4=a&4?w1(t,T3,n=='tilal'?99:T4):0,f=n=='tilal'?io((t-T4)/.35):0;
if(H){A.style.opacity=g1;Z.style.opacity=g4}else A.style.opacity=Math.max(g1,g2,g4);d.style.transform=`scale(${1+.16*f})`;if(f)d.style.zIndex=8;o.style.transform=`scale(${1+.35*Math.max(g1,g2,g4)+.5*f})`})};
"""
    for q in (4,3,2,1):js=js.replace(f'T{q}',str(T[q]))
    for k in OR:
        n,e,_,_,w,_=Y.H[k];p=P[k];x,y=Y.D[k];ax,ay=Y.anchor(k,p);J=lambda v:json.dumps(v,ensure_ascii=False)
        js+=f"LN({x:.0f},{y:.0f},{ax:.0f},{ay:.0f});PL({x:.0f},{y:.0f},{p[0]},{p[1]},{w},{Y.HT[k]},{J(n)},{J(e)},{(k in G1)+2*(k in G2)+4*(k in G4)},{J(BH.get(k,0))},{Y.SM.get(k,36)},'{k}');\n"
    for q,(ar,en,z) in enumerate(GR):
        a=T[q];b=T[q+1] if q<4 else 99
        js+=f"{{const g=el(FX,'t','left:36px;top:150px;width:762px;height:180px;border-radius:40px;background:#1F2449;border:3px solid #fff;text-align:center;box-shadow:0 12px 34px rgba(5,12,40,.35)','<div style=\"font-weight:900;font-size:{z}px;line-height:98px;margin-top:7px;direction:rtl;white-space:nowrap\">{ar}</div><div style=\"font-weight:700;font-size:35px;line-height:46px;direction:ltr;color:#9DD9FF\">{en}</div>');an.push(t=>{{g.style.opacity={'1' if q==0 else f'cl((t-{a})/.15)'}*(1-cl((t-{b}-.1)/.1))}})}}\n"
    import base64;B6=base64.b64encode(open('real/capr/badge.png','rb').read()).decode()
    js+=f"{{const b=el(FX,'t','left:822px;top:122px','<img src=\"data:image/png;base64,{B6}\">');an.push(t=>{{b.style.opacity=t<1.25?1:0}})}}\n" # الشعار ثابت من أول إطار
    return js
def done():
    p='f185/ov.html';h=open(p).read();i=h.index('two(S[0]');e=h.index('\n',i);h=h[:i]+h[e+1:];j=h.index('end(S[1]')
    w=f"{{const _f=FX,k=_f.children.length;{JS()}const g=el(FX,'t','inset:0');[..._f.children].slice(k,-1).forEach(c=>g.append(c));an.push(t=>{{g.style.visibility=t<{DD}?'visible':'hidden'}})}}\n"
    open(p,'w').write(h[:j]+w+h[j:])
if __name__=='__main__':
    E=json.load(open('kit/en_185.json'));E['lines']=[];json.dump(E,open('kit/en_185.json','w'),ensure_ascii=False,indent=0)
    import subprocess;subprocess.run(['python3','kit/en.py','185'],check=True);done();g=open('f185/cfg.py').read();assert "'n', 1, 1.05" in g;open('f185/cfg.py','w').write(g.replace("'n', 1, 1.05","'n', 1, 1"));c=json.load(open('f185/conf.json'));c['hits']=[];c['vo']=[];c['ambg']=1.0;json.dump(c,open('f185/conf.json','w'));print(json.load(open('f185/conf.json'))['D'])

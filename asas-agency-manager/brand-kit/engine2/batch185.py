import sys;sys.path[:0]=['kit','aer']
# 185 فنادق حول الحرم (2 يناير 2027). المالك: صورة ثابتة للحرم، ومعلومة واضحة سريعة بـ18 ثانية. كل الأسماء ظاهرة من أول لحظة ولا حركة كاميرا
# الصورة: Saudipics من Wikimedia Commons برخصة CC BY-SA 4.0، والوصف يذكرها. كل مبنى طوبق مع مواقع OpenStreetMap وبوكينج (fit2.py)
_l=open('kit/batchL4.py').read();exec(_l[:_l.index('\nif __name__')])
import lay185 as Y
DD=13.6;Q=11.6;ST=.5;A0=1.5
OR=['fairmont','raffles','marwa','pullman','hajar','maqam','qibla','safwah','mtowers','jumeirah','conrad','hyatt','hsuites','tawhid','address','hconv','dtree','marriott','anjum','sheraton']
BH={'raffles':('إيلاف كندة','Elaf Kinda'),'conrad':('سوفيتيل','Sofitel'),'hyatt':('روتانا','Rotana')}
fx=[('boomcin',.05,.85),('hit',.5,.5)]+[('tap' if i%2 else 'tog',A0+i*ST,.55) for i in range(len(OR))]+[('hit',Q,.6)]
MK('185',[C(DD,('aer/base3.mp4',0),'أ',None,(.1,),'x',mv='none',tr='h',room='haram',fx=fx)],('احفظها','*لعمرتك'),'Save it for your Umrah',(0,.6,'فنادق','حول الحرم',170,170,330),V42,blur=())
def JS():
    P=json.load(open('aer/lay185.json'));SH='text-shadow:0 3px 14px rgba(5,10,35,.55)'
    js="""const LN=(x,y,px,py)=>{const L=Math.hypot(x-px,y-py);el(FX,'t',`left:${px}px;top:${py-2}px;width:${L}px;height:4px;background:#fff;transform-origin:0 50%;transform:rotate(${Math.atan2(y-py,x-px)}rad);box-shadow:0 0 6px rgba(5,12,40,.85);z-index:1`)};
const PL=(x,y,px,py,w,h,ar,en,a,b2,z)=>{const q=(n,e,t,k,z)=>`<div style="position:absolute;left:0;top:${t}px;width:100%;text-align:center"><div style="font-weight:900;font-size:${z}px;line-height:51px;direction:rtl;white-space:nowrap">${k?'<span style="line-height:0;font-size:24px;font-weight:700;color:#9DD9FF">وخلفه </span>':''}${n}</div><div style="font-weight:700;font-size:20px;line-height:21px;direction:ltr;white-space:nowrap;color:#D5E6FF">${k?'behind it: ':''}${e}</div></div>`;
const d=el(FX,'t',`left:${px-w/2}px;top:${py-h/2}px;width:${w}px;height:${h}px;border-radius:22px;background:rgba(31,36,73,.95);border:2px solid rgba(255,255,255,.85);z-index:3;box-shadow:0 6px 18px rgba(5,12,40,.45)`,q(ar,en,-1,0,z)+(b2?'<div style="position:absolute;left:18px;right:18px;top:75px;height:2px;background:rgba(255,255,255,.3)"></div>'+q(b2[0],b2[1],73,1,z):'')),o=el(FX,'t',`left:${x-11}px;top:${y-11}px;width:22px;height:22px;border-radius:11px;background:#2884FF;border:4px solid #fff;box-shadow:0 0 8px rgba(5,12,40,.9);z-index:2`);
an.push(t=>{const on=t>=a&&t<a+ST,k=on?1+.09*Math.sin(Math.PI*cl((t-a)/ST)):1;d.style.transform=`scale(${k})`;d.style.background=on?'#2884FF':'rgba(31,36,73,.95)';d.style.zIndex=on?6:3;o.style.transform=`scale(${on?1.6:1})`})};
""".replace('ST',str(ST))
    for i,k in enumerate(OR):
        n,e,_,_,w,_=Y.H[k];p=P[k];x,y=Y.D[k];ax,ay=Y.anchor(k,p);J=lambda v:json.dumps(v,ensure_ascii=False)
        js+=f"LN({x:.0f},{y:.0f},{ax:.0f},{ay:.0f});PL({x:.0f},{y:.0f},{p[0]},{p[1]},{w},{Y.HT[k]},{J(n)},{J(e)},{A0+i*ST:.2f},{J(BH.get(k,0))},{Y.SM.get(k,36)});\n"
    js+=f"el(FX,'a','top:172px;width:860px;font-weight:900;font-size:76px;line-height:104px;color:#fff;{SH}','فنادق حول الحرم');el(FX,'a','top:274px;width:860px;font-weight:700;font-size:36px;line-height:44px;color:#fff;direction:ltr;{SH}','Hotels around the Haram');\n"
    return js
def done():
    p='f185/ov.html';h=open(p).read();i=h.index('two(S[0]');e=h.index('\n',i);h=h[:i]+h[e+1:];j=h.index('end(S[1]')
    w=f"{{const _f=FX,k=_f.children.length;{JS()}const g=el(FX,'t','inset:0');[..._f.children].slice(k,-1).forEach(c=>g.append(c));an.push(t=>{{g.style.visibility=t<{DD}?'visible':'hidden'}})}}\n"
    open(p,'w').write(h[:j]+w+h[j:])
if __name__=='__main__':
    E=json.load(open('kit/en_185.json'));E['lines']=[];json.dump(E,open('kit/en_185.json','w'),ensure_ascii=False,indent=0)
    import subprocess;subprocess.run(['python3','kit/en.py','185'],check=True);done();print(json.load(open('f185/conf.json'))['D'])

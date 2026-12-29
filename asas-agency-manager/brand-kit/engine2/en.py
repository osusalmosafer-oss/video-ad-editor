# en.py film : كابشن إنجليزي تحت العربي، جملة كاملة ثابتة (العربي كلمة كلمة). النصوص في kit/en_<film>.json
import json,re,sys
f=sys.argv[1];E=json.load(open(f'kit/en_{f}.json'));p=f'f{f}/ov.html';h=open(p).read()
def lim(m): # الكلمة لا تبقى معلقة في السكوت: 2.2 ثانية بعد بداية آخر كلمة
    ws=json.loads(m[1]);return f"cap({m[1]},{min(float(m[2]),round(ws[-1][1]+2.2,2))},108,1362);"
h=re.sub(r'cap\((\[\[.*?\]\]),([\d.]+),112,1440\);',lim,h)
js="const enT=(s,x,a,b,y,z,o={})=>{const d=el(s,'a',`top:${y}px;font-weight:700;font-size:${z}px;line-height:1.35;color:${o.c||'#D5E6FF'};direction:ltr;text-shadow:0 3px 14px rgba(5,10,35,.9),0 1px 3px rgba(5,10,35,.8)`,x);if(o.cx){d.style.width='700px';d.style.left=(o.cx-350)+'px'}an.push(t=>{d.style.opacity=cl((t-a)/.16)*(1-cl((t-b+.12)/.12))})};\n"
js+=''.join(f"enT(FX,{json.dumps(l[0])},{l[1]},{l[2]},{l[3] if len(l)>3 else 1526},{l[4] if len(l)>4 else 54});\n" for l in E['lines'])+''.join(f"enT(FX,{json.dumps(x)},{a},{b},312,42,{{cx:{cx},c:'#fff'}});\n" for x,a,b,cx,*_ in E['names'])
js+=''.join(f"chip(FX,196,{json.dumps(n[4])},{n[1]},{n[2]},{{w:{round(2*(838-n[3]))},h:108,z:60,blue:1,dx:{n[3]-540}}});\n" for n in E['names'] if len(n)>4)
i=h.find('scrimV(',h.index('const chip=')) # أفلام بلا كابشن صوتي: قبل أول مشهد
if i<0:i=min(k for k in(h.find('two(S[0]'),h.find('{const s=S[0]')) if k>=0)
h=h[:i]+js+h[i:]
if E.get("end"): # بطاقة الختام: مساحة للسطر الإنجليزي تحت كل سطر عربي
    h=h.replace('words(s,770,104,l1);words(s,915,112,l2)','words(s,690,104,l1);words(s,830,112,l2)').replace("top:1120px;font-weight:700;font-size:50px","top:1078px;font-weight:700;font-size:50px")
open(p,'w').write(h)

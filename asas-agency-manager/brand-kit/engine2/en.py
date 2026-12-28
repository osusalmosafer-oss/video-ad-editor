# en.py film : كابشن إنجليزي تحت العربي، جملة كاملة ثابتة (العربي كلمة كلمة). النصوص في kit/en_<film>.json
import json,re,sys
f=sys.argv[1];E=json.load(open(f'kit/en_{f}.json'));p=f'f{f}/ov.html';h=open(p).read()
def lim(m): # الكلمة لا تبقى معلقة في السكوت: 2.2 ثانية بعد بداية آخر كلمة
    ws=json.loads(m[1]);return f"cap({m[1]},{min(float(m[2]),round(ws[-1][1]+2.2,2))},108,1362);"
h=re.sub(r'cap\((\[\[.*?\]\]),([\d.]+),112,1440\);',lim,h)
js="const enT=(s,x,a,b,y,z,o={})=>{const d=el(s,'a',`top:${y}px;font-weight:700;font-size:${z}px;line-height:1.35;color:${o.c||'#D5E6FF'};direction:ltr;text-shadow:0 3px 14px rgba(5,10,35,.9),0 1px 3px rgba(5,10,35,.8)`,x);if(o.cx){d.style.width='700px';d.style.left=(o.cx-350)+'px'}an.push(t=>{d.style.opacity=cl((t-a)/.16)*(1-cl((t-b+.12)/.12))})};\n"
js+=''.join(f"enT(FX,{json.dumps(x)},{a},{b},1526,54);\n" for x,a,b in E['lines'])+''.join(f"enT(FX,{json.dumps(x)},{a},{b},312,42,{{cx:{cx},c:'#fff'}});\n" for x,a,b,cx in E['names'])
i=h.index('scrimV(',h.index('const chip='));h=h[:i]+js+h[i:];open(p,'w').write(h)

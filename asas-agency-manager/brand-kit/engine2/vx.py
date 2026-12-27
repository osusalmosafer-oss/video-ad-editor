# كلام ريان الجوار من ملفات asr إلى voice/all.json
import json,re,glob
V=json.load(open('voice/all.json'))
for f in sorted(glob.glob('rj/asr[0-9].txt')):
    for l in open(f):
        k,*w=l.split();W=[]
        for q in w:
            m=re.match(r'(.*)@(-?[\d.]+)-(-?[\d.]+)$',q)
            if m:W.append([m[1],max(0,float(m[2])),float(m[3])])
        if W:V[k]=[dict(a=W[0][1],b=W[-1][2],t=' '.join(x[0] for x in W),w=W)]
json.dump(V,open('voice/all.json','w'),ensure_ascii=False)

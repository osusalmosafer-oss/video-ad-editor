import json,re
P=json.load(open('jo.json'));p=P['pts'];R=[21.420362,39.821396];S=[21.419462,39.821272]
pts=p[:4]+[R,S]+p[4:];NM=['جميرا','كونراد','حياة ريجنسي','أجنحة هيلتون','روتانا','سوفتيل','العنوان','ماريوت','دبل تري','هيلتون المؤتمرات']
TS=[];t=2.95
for i in range(10):
    if i==6:t+=.35
    TS.append(round(t,2));t+=1.3
END=round(t,2);A=[0,4,2,-4,2,5,-10,-6,-2,4]
K=[[0,21.4212,39.8225,5200,-26],[2.5,21.42,39.8212,900,-8]]
for i,(la,lo) in enumerate(pts):K+=[[round(TS[i]+.25,2),la,lo,330,A[i]],[round(TS[i]+.72,2),la,lo,316,A[i]+.6]]
K+=[[round(END+.9,2),21.4212,39.8208,820,0],[round(END+3.8,2),21.4212,39.8208,740,-3]]
P.update(pts=pts,keys=K,D=round(END+3.45,2));json.dump(P,open('jo2.json','w'));json.dump(dict(NM=NM,TS=TS,END=END),open('jo2n.json','w'),ensure_ascii=False);print(TS,END,P['D'])

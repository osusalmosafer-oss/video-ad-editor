# نسخة 25 بصوت المالك: الدبابيس على توقيت كلامه (rec/a.wav)
import json
P=json.load(open('jo2.json'));n=json.load(open('jo2n.json'));pts=P['pts']
ON=[2.47,3.56,4.65,6.34,7.91,9.07,10.4,11.84,12.87,14.03];TS=[round(t-.22,2) for t in ON];END=15.5;D=23.95
A=[0,4,2,-4,2,5,-10,-6,-2,4]
K=[[0,21.4212,39.8225,5200,-26],[1.95,21.42,39.8212,900,-8]]
for i,(la,lo) in enumerate(pts):
    nx=(TS+[END])[i+1];K+=[[round(TS[i]+.25,2),la,lo,330,A[i]],[round(max(TS[i]+.45,nx-.38),2),la,lo,316,A[i]+.6]]
K+=[[END+.85,21.4212,39.8208,820,0],[D+.3,21.4212,39.8208,700,-4]]
P.update(keys=K,D=D);json.dump(P,open('jo25v.json','w'));json.dump(dict(NM=n['NM'],TS=TS,END=END,D=D),open('jo25vn.json','w'),ensure_ascii=False);print(TS)

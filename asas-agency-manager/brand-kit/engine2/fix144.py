# 144 أنتم خمسة: عربي + إنجليزي، واسم الفندق فوق (المالك، 29 ديسمبر). العبارات الدينية كاملة في سطر واحد. بعد batchZ.py: python3 kit/fix144.py
import re,json,subprocess
p='f144/ov.html';h=open(p).read()
if 'const enT' in h:raise SystemExit('شغّل batchZ.py أولاً')
C=[([['وهذه',.25],['الغرفة',.95],['الخماسية',1.35]],1.91),([['في',1.91],['هذا',2.09],['الفندق',2.43],['الفخم',2.91],['الجميل',3.25]],3.63),
([['ما',3.63],['شاء',3.79],['الله',4.15],['تبارك',4.41],['الله',4.91]],5.07),([['شوفوا',5.07],['سعة',5.41],['المكان',5.69]],6.13),
([['ما',6.13],['شاء',6.37],['الله',6.71],['تبارك',6.83],['الله',7.27]],7.41),([['هنا',7.41],['توجد',7.71],['خمس',8.31],['أسرّة',8.63]],8.97),([['اللهم',8.97],['بارك',10.01]],10.65)]
L=re.findall(r'cap\(\[\[.*?\]\],[\d.]+,112,1440\);',h);k=[i for i,l in enumerate(L) if 'اللهم' in l][0]
a=h.index(L[0]);b=h.index(L[k])+len(L[k]);h=h[:a]+'\n'.join(f"cap({json.dumps(w,ensure_ascii=False)},{e},112,1440);" for w,e in C)+h[b:]
open(p,'w').write(h)
json.dump(dict(lines=[["This is the five-bed room",.25,1.9],["In this beautiful, elegant hotel",1.91,3.62],["Masha'Allah, Tabarak Allah",3.63,5.06],["Look at the space",5.07,6.12],["Masha'Allah, Tabarak Allah",6.13,7.4],["There are five beds here",7.41,8.96],["May Allah bless it",8.97,10.6],["And this is the bathroom",10.65,12.25],["To book this hotel at the best rates",12.4,15.8],["Link in bio",15.82,18.4]],names=[["Rayan Al Jiwar Hotel",.2,12.3,628,"ريان الجوار"]]),open('kit/en_144.json','w'),ensure_ascii=False,indent=0)
subprocess.run(['python3','kit/en.py','144'],check=True)

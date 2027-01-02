# سلسلة صورة الفنادق: صورة ثابتة، سؤال بأول لحظة، والجواب بآخر ثانيتين. python3 kit/pic.py 186 … (بلا أرقام = الكل). still = لقطات فقط
import sys,json,subprocess,os,base64;sys.path[:0]=['aer'];import numpy as np,cv2,lay185 as Y
TW=['fairmont','raffles','marwa','pullman','hajar','maqam','qibla'];JO=['conrad','sofitel','hyatt','rotana','hsuites','jumeirah','address','hconv','dtree','marriott'];RE=['safwah','mtowers','kinda','tawhid','anjum','tilal','sheraton']
ALL=TW+JO+RE;NUM={k:i+1 for i,k in enumerate(ALL)};HALF={'kinda':('raffles','إيلاف كندة','Elaf Kinda'),'sofitel':('conrad','سوفيتيل','Sofitel'),'rotana':('hyatt','روتانا','Rotana')}
# (مدة، عربي، إنجليزي، أزرق، أكبر، أسماء مخفية، أرقام)
def S(d,ar,en,on=(),big=(),hide=(),num=()):return dict(d=d,ar=ar,en=en,on=list(on),big=list(big),hide=list(hide),num=list(num))
A2=['fairmont','raffles'];A4=A2+['pullman','hajar'];A6=A4+['qibla','maqam'];A7=A6+['sofitel'];H2=['hsuites','hconv'];H3=H2+['dtree'];SW=['qibla','maqam'];HD=['kinda','rotana','sofitel']
F={
'186':('akor','7 فنادق شركة وحدة',[S(3.6,'7 فنادق هنا شركتها وحدة.. وش هي؟','One company runs 7 of these. Who?'),S(3.1,'فيرمونت ورافلز.. اثنين','Fairmont and Raffles: 2',A2),S(3.1,'وبولمان وموفنبيك.. أربعة','Pullman and Mövenpick: 4',A4),S(3.1,'والسويس أوتيل الاثنين.. ستة','Both Swissôtels: 6',A6),S(3,'والسابع سوفيتيل.. عرفت الشركة؟','Sofitel is the 7th. Who runs them?',A7),S(2.1,'شركة أكور الفرنسية','Accor, from France',A7)]),
'187':('swissotel-ithnen','سويس أوتيل فيه اثنين',[S(3.2,'حجزت سويس أوتيل؟ أي واحد؟','Booked Swissôtel? Which one?'),S(3,'فيه اثنين بأبراج الساعة','There are two in the Clock Towers',SW),S(3,'هذا سويس أوتيل مكة','This is Swissôtel Makkah',['qibla'],['qibla']),S(3,'وهذا سويس أوتيل المقام','This is Swissôtel Al Maqam',['maqam'],['maqam']),S(2.8,'كل واحد ببرج غير الثاني','Each one is in a different tower',SW),S(2.6,'شوف حجزك: مكة ولا المقام؟','Check your booking: which one?',SW,SW)]),
'188':('3-makhfiya','3 فنادق مخفية',[S(3.2,'3 فنادق ما تبان بالصورة.. وينها؟','3 hotels are hidden here. Where?',hide=HD),S(2.4,'الأول خلف رافلز','The first is behind Raffles',['kinda'],hide=HD),S(2.2,'إيلاف كندة','Elaf Kinda',['kinda'],['raffles'],HD[1:]),S(2.4,'والثاني خلف حياة ريجنسي','The second is behind Hyatt Regency',['rotana'],hide=HD[1:]),S(2.2,'روتانا','Rotana',['rotana'],['hyatt'],['sofitel']),S(3,'والثالث خلف كونراد.. عرفته؟','The third is behind Conrad. Know it?',['sofitel'],hide=['sofitel']),S(2,'سوفيتيل','Sofitel',['sofitel'],['conrad'])]),
'189':('ailat-hilton','كم فندق من عائلة هيلتون',[S(3.4,'كم فندق هنا من عائلة هيلتون؟','How many of these are Hilton hotels?'),S(3.5,'الأجنحة والمؤتمرات.. اثنين','Suites and Convention: 2',H2),S(3.3,'والثالث دبل تري','DoubleTree is the third',H3,['dtree']),S(4,'باقي واحد، واسمه ما فيه هيلتون','One left. Its name does not say Hilton',H3),S(2.3,'الرابع كونراد','The fourth is Conrad',['conrad'],['conrad'])]),
'190':('taht-alsaa','الفندق اللي ببرج الساعة',[S(3.2,'وش اسم الفندق اللي ببرج الساعة؟','Which hotel is in the clock tower?'),S(3,'المجمع فيه 7 فنادق','The complex has 7 hotels',TW),S(3.2,'مو رافلز، ولا بولمان، ولا المروة','Not Raffles, Pullman or Al Marwa',['fairmont','hajar','qibla','maqam']),S(3,'ولا السويس أوتيل الاثنين','Not the two Swissôtels',['fairmont','hajar']),S(3,'موفنبيك ولا فيرمونت؟','Mövenpick or Fairmont?',['fairmont','hajar']),S(2.2,'فيرمونت','Fairmont',['fairmont'],['fairmont'])]),
'191':('dobletree-ithnen','دبل تري فيه اثنين',[S(3.3,'حجزت دبل تري بمكة؟ انتبه','Booked DoubleTree in Makkah? Careful'),S(3.3,'هذا دبل تري جبل عمر','This is DoubleTree Jabal Omar',['dtree'],['dtree']),S(3.2,'وفيه دبل تري ثاني بمكة','There is a second one in Makkah',['dtree']),S(3.4,'وما يبان بهذي الصورة.. وينه؟','It is not in this picture. Where?'),S(2.8,'الثاني بحي العزيزية','The other is in Al Aziziyah')]),
'192':('khammin','خمّن الأسماء',[S(3.4,'خمّن الأسماء قبل ما تطلع','Guess the names before they show',hide=ALL),S(3.4,'السهل: أبراج الساعة','Easy: the Clock Towers',TW,hide=JO+RE),S(3.4,'وهذي فنادق جبل عمر','Now the Jabal Omar hotels',JO,hide=RE),S(2.8,'وهذي اللي حولها','And the ones around',[k for k in RE if k!='tawhid'],hide=['tawhid']),S(3,'باقي واحد قبال الحرم.. وش هو؟','One left, facing the Haram. Know it?',['tawhid'],['tawhid'],['tawhid']),S(2,'دار التوحيد','Dar Al Tawhid',['tawhid'],['tawhid'])]),
'193':('raqam-fundoqak','وش رقم فندقك',[S(3.3,'كل فندق له رقم.. وش رقم فندقك؟','Every hotel has a number. Find yours'),S(3.2,'أبراج الساعة من 1 إلى 7','Clock Towers: 1 to 7',TW,num=TW),S(3.4,'وجبل عمر من 8 إلى 17','Jabal Omar: 8 to 17',JO,num=TW+JO),S(3.2,'والباقي من 18 إلى 24','The rest: 18 to 24',RE,num=ALL),S(2.5,'لقيت فندقك؟','Found your hotel?',num=ALL),S(2.4,'اكتب رقمه بالتعليقات','Write its number in the comments',ALL,num=ALL)]),
'194':('kan-hilton','فندق كان اسمه هيلتون',[S(3.6,'فندق هنا كان اسمه هيلتون.. وينه؟','One of these used to be a Hilton'),S(3.5,'مو الأجنحة، ولا المؤتمرات','Not Suites, not Convention',H2),S(3.3,'ولا من أبراج الساعة','Not in the Clock Towers',TW),S(3.4,'واحد من هذي الثلاثة.. عرفته؟','It is one of these three. Which?',['safwah','mtowers','tawhid']),S(2.5,'أبراج مكة، كان هيلتون تاورز','Makkah Towers, once Hilton Towers',['mtowers'],['mtowers'])]),
'195':('sora-2017','الصورة من 2017',[S(3.3,'هذي الصورة من 2017.. وش تغيّر؟','This photo is from 2017. What changed?'),S(3.1,'العنوان ما فتح إلا في 2023','Address opened in 2023',['address'],['address']),S(3,'وجميرا كان لسه ما فتح','Jumeirah was not open yet',['jumeirah'],['jumeirah']),S(2.9,'وروتانا كان لسه ما فتح','Rotana was not open yet',['rotana'],['hyatt']),S(3,'وأحدث واحد فيهم.. وش هو؟','And the newest one is?'),S(2.4,'سوفيتيل، فتح ديسمبر 2026','Sofitel, opened December 2026',['sofitel'],['conrad'])]),
}
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode();P=json.load(open('aer/lay185.json'))
def page(s):
    import math;h=[]
    col=lambda k:'#2884FF' if k in s['on'] else 'transparent'
    def nm(k,ar,en,z,w,pre=''):
        if k in s['hide']:return f'<div class=q>{pre and "<span class=p>وخلفه</span> "}؟</div>'
        m=f'<span class=n>{NUM[k]}</span> ' if k in s['num'] else ''
        return f'<div class=ar data-w={w-(30 if pre and m else 16)} style="font-size:{z}px"><span>{m}{pre and "<span class=p>وخلفه</span> "}{ar}</span></div><div class=en>{"behind it: " if pre else ""}{en}</div>'
    for k in Y.K:
        ar,en,_,_,w,dbl=Y.H[k];px,py=P[k];x,y=Y.D[k];ax,ay=Y.anchor(k,P[k]);H=Y.HT[k];b=next((q for q in HALF if HALF[q][0]==k),None);z=Y.SM.get(k,36)
        L=math.hypot(x-ax,y-ay);h.append(f'<div class=l style="left:{ax}px;top:{ay-2}px;width:{L}px;transform:rotate({math.atan2(y-ay,x-ax)}rad)"></div>')
        on=k in s['on'] or b in s['on'];h.append(f'<div class=d style="left:{x-11}px;top:{y-11}px;transform:scale({1.75 if k in s["big"] else 1.35 if on else 1})"></div>')
        sc=(1.16 if w<270 else 1.09) if k in s['big'] else 1
        cx=min(max(px,w*sc/2+10),1070-w*sc/2)
        i=f'<div class=h style="top:0;height:{74 if b else H-4}px;background:{col(k)}">{nm(k,ar,en,z,w)}</div>'
        if b:i+=f'<div class=h style="top:74px;height:{H-78}px;background:{col(b)};border-top:2px solid rgba(255,255,255,.3)">{nm(b,HALF[b][1],HALF[b][2],z,w,"1")}</div>'
        h.append(f'<div class=b style="left:{cx-w/2}px;top:{py-H/2}px;width:{w}px;height:{H}px;transform:scale({sc});z-index:{8 if sc>1 else 3}">{i}</div>')
    return ''.join(h)+f'<div class=hd><div class=ht data-w=724><span>{s["ar"]}</span></div><div class=he data-w=724><span>{s["en"]}</span></div></div>'
CSS='''@font-face{font-family:C;src:url(data:font/ttf;base64,%s);font-weight:200 1000}*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:C;color:#fff;background:url(data:image/png;base64,%s)}#r>*{position:absolute}
.l{height:4px;background:#fff;transform-origin:0 50%%;box-shadow:0 0 6px rgba(5,12,40,.85);z-index:1}.d{width:22px;height:22px;border-radius:11px;background:#2884FF;border:4px solid #fff;box-shadow:0 0 8px rgba(5,12,40,.9);z-index:2}
.b{border-radius:22px;background:rgba(31,36,73,.95);border:2px solid rgba(255,255,255,.85);box-shadow:0 6px 18px rgba(5,12,40,.45);overflow:hidden}.h{position:absolute;left:0;width:100%%;text-align:center}.ar{font-weight:900;line-height:50px;margin-top:-1px;direction:rtl;white-space:nowrap}.en{font-weight:700;font-size:20px;line-height:21px;white-space:nowrap;color:#E0ECFF}.p{font-size:.66em;line-height:0;font-weight:700;color:#9DD9FF}.q{font-weight:900;font-size:46px;line-height:70px;direction:rtl}.n{display:inline-block;background:#fff;color:#1F2449;border-radius:10px;padding:0 7px;line-height:36px;font-size:.86em;direction:ltr}
.hd{left:36px;top:150px;width:762px;height:180px;border-radius:40px;background:#1F2449;border:3px solid #fff;text-align:center;box-shadow:0 12px 34px rgba(5,12,40,.35);white-space:nowrap;z-index:9}.ht{font-weight:900;font-size:66px;line-height:98px;margin-top:7px;direction:rtl}.he{font-weight:700;font-size:35px;line-height:46px;color:#9DD9FF;direction:ltr}.lg{position:fixed;left:822px;top:122px;z-index:9}'''
def render(ids):
    css=CSS%(b64('mj/motion/fonts/Cairo-VF.ttf'),b64('aer/bg185.png'));jobs=[(f'pic/{i}_{n}.png',page(s)) for i in ids for n,s in enumerate(F[i][2])]
    json.dump(dict(css=css,logo=b64('real/capr/badge.png'),jobs=jobs),open(f'pic/j{ids[0]}.json','w'))
    subprocess.run(['node','-e','''const{chromium}=require('playwright'),J=JSON.parse(require('fs').readFileSync(process.argv[1]));(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(`<style>${J.css}</style><body><div id=r></div><img class=lg src="data:image/png;base64,${J.logo}">`);
for(const[f,h]of J.jobs){await p.evaluate(async h=>{r.innerHTML=h;await document.fonts.ready;document.querySelectorAll('[data-w]').forEach(e=>{const s=e.firstChild,w=s.getBoundingClientRect().width/(e.closest('.b')?parseFloat(e.closest('.b').style.transform.slice(6)):1),z=parseFloat(getComputedStyle(e).fontSize);if(w>+e.dataset.w)e.style.fontSize=z*e.dataset.w/w+'px'})},h);await p.screenshot({path:f})}await b.close()})()''',f'pic/j{ids[0]}.json'],check=True);os.remove(f'pic/j{ids[0]}.json')
def film(i):
    sl,_,ST=F[i];I=[cv2.imread(f'pic/{i}_{n}.png').astype(np.float32) for n in range(len(ST))];D=sum(s['d'] for s in ST);N=round(D*60);o=f'd4/{i}-{sl}.mp4'
    pr=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','pipe:0','-ss','0','-i','aer/am.wav','-vf','scale=out_color_matrix=bt709:out_range=tv','-af',f'atrim=0:{D},volume=17.5dB,alimiter=limit=0.7:level=false,afade=t=out:st={D-.15}:d=0.15','-c:v','libx264','-crf','13','-preset','veryfast','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-t',f'{D}','-movflags','+faststart',o],stdin=subprocess.PIPE)
    B=[x.astype(np.uint8).tobytes() for x in I];t0=0;E=[]
    for s in ST:E.append(t0);t0+=s['d']
    for f in range(N):
        t=f/60;q=max(j for j in range(len(E)) if t>=E[j]-1e-6);u=(t-E[q])/.28
        if q and u<1:
            u=max(0,u);u=u*u*(3-2*u);pr.stdin.write(np.clip(I[q-1]*(1-u)+I[q]*u+.5,0,255).astype(np.uint8).tobytes())
        else:pr.stdin.write(B[q])
    pr.stdin.close();pr.wait();print(i,o,round(D,1),os.path.getsize(o)>>20,'MB')
if __name__=='__main__':
    a=sys.argv[1:];st='still' in a;ids=[x for x in a if x in F] or list(F);render(ids)
    if not st:[film(i) for i in ids]

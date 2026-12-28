import json,os,re
PCS={};GP=.38 # السكتة الباقية: تُمرَّر فيها الصورة بسرعة بدل القص
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';J=lambda x:json.dumps(x,ensure_ascii=False)
def W(txt,at,step=.2):
    o=[];t=at
    for w in txt.split():
        c=w.startswith('*');o.append([w.strip('*'),round(t,2)]+(['#6FD0FF'] if c else []));t+=step+.012*len(w)
    return o
def S(d=None,src=None,l1=None,l2=None,at=.45,z1=150,z2=128,js='',room='dl_room',tr='h',g='n',vo=None,cap=True,z=(1,1.05),y=None,hits=(),gap=.12,sync=False):return dict(locals())
def V_(vo,**k):
    "مشهد بلقطة المالك نفسها متزامنة مع كلامه ويده ظاهرة"
    k.setdefault('z',(1,1.0));k.setdefault('g','q' if k.get('room')=='vo_room' else 's');return S(None,(vo[0],vo[1],1),vo=vo,sync=True,**k)
# ختام المالك بدل بطاقة الختام
BKG=('vo/raw/47.mp4',3.2,8.75);PCS[BKG]=[(3.2,4.98),(6.45,8.75)]      # وللحجز في فنادق مكة، الرابط في البايو
BKV=('vo/raw/47.mp4',3.21,8.75);PCS[BKV]=[(3.21,8.75)]                 # وللحجز في فندق فوكو أو غيره من فنادق مكة...
import wave as _w
VIS={'bk/rj.wav':('rj/raw/41.mp4',.2,'cn_street'),'bk/gen.wav':('real/px/35019531.mp4',2.0,'cn_street'),'bk/gen2.wav':('real/px/35019531.mp4',2.0,'cn_street'),'bk/cn.wav':('n3/raw/16.mp4',17.35,'cn_room'),'bk/dl.wav':('dl/raw/27.mp4',2.6,'dl_room'),'bk/dj.wav':('n9/raw/08.mp4',12.45,'dj_room')}
def BKN(k): # ختام داخل غرفة الفندق نفسه وباسمه
    f=f'bk/{k}.wav';D=_w.open(B+f).getnframes()/48000;vo=(f,0,round(D,3));PCS[vo]=[(0,round(D,3))];return BOOK(vo)
def BOOK(vo=None):
    "بلا اسم فندق: تسجيل المالك النظيف المتصل من دروس الحرمين (bk/gen.wav). القديم vo/raw/47 ملصوق من جملتين ومصور في الشارع (ملاحظة المالك 27 ديسمبر)"
    if vo is None:vo=('bk/gen2.wav',0,3.38);PCS[vo]=[(0,3.38)] # بلا فراغات داخل الجملة (المالك، 28 ديسمبر)
    if vo[0] in VIS:
        f,a,rm=VIS[vo[0]];s=dict(V_(vo,room=rm,tr='h',js='book(s,R(0))',hits=[.12,.7],gap=.45),bk=True);s['vis']=(f,a);return s
    return dict(V_(vo,room='crowd',tr='h',js='book(s,R(0))',hits=[.12,.7],gap=.45),bk=True)
VX=None
import functools
def tight(vo):
    k=tuple(vo)
    if k in PCS:
        P=PCS[k]
    else:P=[(p,q) for p,q,_ in _t(k)[0]]
    o=0;M=[]
    for i,(p,q) in enumerate(P):
        if i and p-P[i-1][1]>.35:o+=GP
        M.append((p,q,round(o,3)));o+=q-p
    return M,round(o,3)
@functools.lru_cache(None)
def _t(vo):
    global VX
    f,a,b=vo
    if VX is None:VX=json.load(open(B+'voice/all.json'))
    import subprocess,numpy as np
    from faster_whisper.vad import get_speech_timestamps,VadOptions
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',B+f,'-vn','-ac','1','-ar','16000','-af','highpass=f=120','-f','f32le','-'],capture_output=True).stdout,np.float32)
    g=[(q['start']/16000+a,q['end']/16000+a) for q in get_speech_timestamps(x,VadOptions(threshold=.5,min_silence_duration_ms=260,min_speech_duration_ms=120,speech_pad_ms=70))];P=[];st=a if not g or g[0][0]-a<.3 else g[0][0]-.05
    for u,v in zip(g,g[1:]):
        if v[0]-u[1]>.42:P.append([st,u[1]+.05]);st=v[0]-.05
    if g:b=min(b,g[-1][1]+.12)
    P.append([st,b]);o=0;M=[]
    for p,q in P:M.append((p,q,round(o,3)));o+=q-p
    return M,round(o,3)
def mp(M,t):
    for p,q,o in M:
        if t<q:return max(o,o+t-p)
    return M[-1][2]+t-M[-1][0]
def capw(vo,at,fix):
    LT=.9 if vo[0]=='hc/raw/03.mp4' else .05
    f,a,b=vo;M,Lt=tight(vo);R=VX.get(f,[]);ws=[[w[0],a+mp(M,w[1]),a+mp(M,w[2])] for q in R for w in q['w'] if w[1]>=a-.15 and w[2]<=b+.2 and (tuple(vo) not in PCS or any(p-LT<=(w[1]+w[2])/2<=q+LT for p,q in PCS[tuple(vo)]))];b=a+Lt;out=[];cur=[]
    BIND={'الله','التجاري','الملابس','المطاعم','السياحة','عنه','نجوم','بارك','الساعة','الحرام','الحرام؟','عمر','المؤتمرات','ريجنسي','تري','هيلتون','الأول','الأرضي','الخليل'}
    for q,w in enumerate(ws):
        cur.append(w);nx=re.sub('[،.]','',ws[q+1][0]) if q+1<len(ws) else ''
        if nx in BIND and not w[0].endswith('،'):continue
        T=' '.join(x[0] for x in cur)
        if len(T)>=15 or len(cur)>=4 or re.search('[،؟.!,]$',w[0]):out.append(cur);cur=[]
    if cur:
        if out and len(cur)==1 and len(' '.join(x[0] for x in out[-1]))<14:out[-1]+=cur
        else:out.append(cur)
    i=1
    while i<len(out):
        if len(out[i])==1 and len(' '.join(x[0] for x in out[i-1]))+len(out[i][0][0])<=27 and not out[i-1][-1][0].endswith('،'):out[i-1]+=out.pop(i)
        else:i+=1
    r=[]
    for i,c in enumerate(out):
        e=out[i+1][0][1] if i+1<len(out) else b+.12;L=[]
        for x in c:
            w=re.sub('[،.,]','',x[0]);w=fix.get(w,w)
            if w:L.append([w,round(max(0,x[1]-a)+at,2)])
        if L:r.append((L,round(e-a+at,2)))
    return r
def film(f,sc,end=('أرسل *لنا','تاريخ وصولك'),big=(),foley=(),cover=None,fix={},blur=(),endd=3.5,mark=(),ambg=1.25,capz=112,capy=1440,mz=(),endw=None,v4=None):
    d=B+f'f{f}/'
    for x in('cl','seg','ov','st'):os.makedirs(d+x,exist_ok=True)
    T=[0];hits=[];js='';vo=[];caps=[]
    i=0
    while i<len(sc):
        j=i+1
        if sc[i]['vo']:
            while j<len(sc) and not sc[j]['vo'] and not sc[j]['l1'] and sc[i]['d']:j+=1
            L=tight(sc[i]['vo'])[1]+sc[i]['gap']
            if not sc[i]['d']:sc[i]['d']=round(L,2)
            else:
                k=L/sum(x['d'] for x in sc[i:j])
                if .5<k<1.4:
                    for x in sc[i:j]:x['d']=round(x['d']*k,2)
        i=j
    for i,s in enumerate(sc):
        a=T[-1];dur=s['d'] or round(s['vo'][2]-s['vo'][1]+s['gap'],2)
        if s['vo']:
            M=tight(s['vo'])[0];vo+=[[s['vo'][0],round(p,3),round(q,3),round(a+.06+o,3)] for p,q,o in M];s['js']=re.sub(r'V\(([\d.]+)\)',lambda m:f'R({mp(M,float(m[1]))+.06:.2f})',s['js']);s['hits']=[mp(M,h[0])+.06 if isinstance(h,tuple) else h for h in s['hits']]
            if s['cap']:caps+=capw(s['vo'],a+.06,fix)
        b=round(a+dur,2);T.append(b);A=a+s['at']
        if s['l1']:
            l1=W(s['l1'],A);l2=W(s['l2'],l1[-1][1]+.38) if s['l2'] else 0
            if s.get('wt'):
                for w,t in zip(l1+(l2 or []),s['wt']):w[1]=round(a+t,2)
            hits.append(l1[0][1]);o=dict(z1=s['z1'],z2=s['z2'],d=round(s['z1']*1.43))
            if s.get('tx'):o['k']=s['tx']
            if not l2:o['y']=1430
            if s['y']:o['y']=s['y']
            if l2:hits.append(l2[0][1])
            js+=f"two(S[{i}],{a-.25 if i else -1},999,{J(l1)},{J(l2)},{J(o)});\n"
        if s['js']:js+='{const s=S[%d],R=x=>%s+x;%s}\n'%(i,a,s['js'])
        hits+=[round(a+h,2) for h in s['hits']]
    caps=[(l,min(e,caps[q+1][0][0][1]) if q+1<len(caps) else e) for q,(l,e) in enumerate(caps)] # clamp
    for x,y in zip(vo,vo[1:]):
        if x[3]+x[2]-x[1]>y[3]+.02:print(f,'⚠ تداخل صوت عند',y[3])
    if vo and vo[-1][3]+vo[-1][2]-vo[-1][1]>T[-1]+.05:print(f,'⚠ الصوت يتعدى الختام',T[-1],round(vo[-1][3]+vo[-1][2]-vo[-1][1],2))
    if vo and not mz:js+=f"scrimV({T[-1]-.2},{int(any(x['sync'] for x in sc))});"+''.join(f"cap({J(l)},{e},{capz},{capy});\n" for l,e in caps)
    for f_,a_,b_,i_,l_ in mz:vo.append([f_,a_,b_,round(T[i_]+l_,3)])
    e=T[-1];n=len(sc);BK=sc[-1].get('bk')
    if BK:hits+=[]
    else:
        T.append(round(e+endd,2));E1,E2=W(end[0],e+.15),W(end[1],e+.65)
        for w,t in zip(E1+E2,endw or ()):w[1]=round(e+t,2)
        js+=f"end(S[{n}],{e},{J(E1)},{J(E2)});\n"
        hits+=[round(e+.2,2),round(e+1.9,2)]
    H,two,F=json.load(open(B+'kit/ov2.json'));F=F.replace("else if(ed&&ki=='v')","else if(ed&&'wuxdsigfpk'.includes(ki)){const p=inn?(t-T[i]+TR)/(2*TR):(t-T[i+1]+TR)/(2*TR);d.style.transform='';if(ki=='x'||ki=='k'){if(t<T[i]||t>=T[i+1])d.style.visibility='hidden'}else d.style.opacity=inn?cl((p-.55)/.25):1-cl((p-.12)/.25)}else if(ed&&ki=='v')");two=two.replace('words(s,o.y||1330,o.z1||140,l1)','wordsK(s,o.y||1330,o.z1||140,l1,o)').replace('words(s,(o.y||1330)+(o.d||205),o.z2||120,l2)','wordsK(s,(o.y||1330)+(o.d||205),o.z2||120,l2,o)')+open(B+'kit/ovx.js').read();open(d+'ov.html','w').write(H+two+js+F)
    if v4 is not None and v4.get('light',1):
        _h=open(d+'ov.html').read();_h=re.sub(r'rgba\(10,18,48,(\.\d+)\)',lambda m:'rgba(10,18,48,%.2f)'%(float(m[1])*v4.get('lite',.42)),_h);open(d+'ov.html','w').write(_h)
    json.dump(dict(D=T[-1],cuts=T,hits=sorted(hits),big=list(big),foley=[list(x) for x in foley],vo=vo,amb=[],rooms=[s['room'] for s in sc]+([] if BK else ['dl_room']),tr=['h']+[s['tr'] for s in sc[1:]]+['h'],bk=bool(BK),hq=1,ambg=ambg,**(v4 or {}),v4=1 if v4 is not None else 0),open(d+'conf.json','w'),ensure_ascii=False)
    names=[f'c{i}' for i in range(n)];open(d+'cfg.py','w').write('S='+repr([(f'cl/c{i}.mp4',0,1,s['g'],*s['z']) for i,s in enumerate(sc)]+([] if BK else [('cl/end.png',0,0,'e',1.0,1.08)]))+'\nSTB={};TGT={};BLUR=();PH=[];PHT=(99,99);MV='+repr({i:s['mv'] for i,s in enumerate(sc) if s.get('mv')})+'\n')
    SY=[]
    with open(d+'cuts.txt','w') as o:
        for i,s in enumerate(sc):
            L_=T[i+1]-T[i]+(.24 if i==0 else .48)+.05
            if s['sync']:
                lead=.06 if i==0 else .30;SY.append(dict(c=i,file=s['vis'][0],P=[[s['vis'][1],s['vis'][1]+1,0]],lead=lead,L=round(L_,3)) if s.get('vis') else dict(c=i,file=s['vo'][0],P=[[p,q,o] for p,q,o in tight(s['vo'])[0]],lead=lead,L=round(L_,3)));o.write(f'{f} f{f}/cl/s{i}.mp4 0 {L_:.2f} 1.000 c{i}\n');continue
            p,a,dd=s['src'];L=T[i+1]-T[i]+(.24 if i==0 else .48)+.05;o.write(f'{f} {p} {a:.2f} {dd:.2f} {dd/L:.3f} c{i}\n')
    json.dump(SY,open(d+'sync.json','w'))
    open(d+'blur.txt','w').write('\n'.join(f'c{i}' for i in blur));cv=cover or (0,.5,'','',150,120,1120);json.dump(cv,open(d+'cover.json','w'),ensure_ascii=False);r_,s_=('r4','snd4') if v4 is not None else ('r2','snd3');os.system(f'cp {B}kit/{r_}.py {d}r.py;cp {B}vo/g/ov.js {d};cp {B}kit/{s_}.py {d}snd.py');print(f,'مدة',T[-1],'كابشن',len(caps))

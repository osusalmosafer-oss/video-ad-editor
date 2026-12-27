# lens.py films… : يكشف أي لقطة أطول من مصدرها (سبب «التعليق»)
import sys,subprocess,os,functools
@functools.lru_cache(None)
def L(f):
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration:format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split();return min(float(x.strip(',')) for x in r if x.strip(',').replace('.','').isdigit()) if r else 0
for n in sys.argv[1:]:
    p=f'f{n}/cuts.txt'
    if not os.path.exists(p):continue
    for l in open(p):
        x=l.split()
        if len(x)<6 or x[1].startswith(f'f{n}/'):continue
        d=L(x[1]) if os.path.exists(x[1]) else 0;e=float(x[2])+float(x[3])
        print('⚠' if d and e>d+.05 else '',end='')
        if d and e>d+.05:print(f' {n} {x[5]} {x[1]} يحتاج {e:.2f} والموجود {d:.2f} (وقفة {(e-d):.2f} ث، منها .53 احتياط)')
        elif not d:print(f'? {n} {x[5]} {x[1]} غير متاح')

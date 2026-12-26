# regen.py NN… : يعيد توليد أفلام محددة فقط بدون لمس الباقي
import sys,re,glob,os
want=sys.argv[1:]
for p in glob.glob('kit/batch*.py'):
    s=open(p).read();parts=re.split(r"(?m)^(?=film\(')",s)
    k=[x for x in parts[1:] if x[6:8] in want]
    if k:
        old={x[6:8]:open(f'f{x[6:8]}/blur.txt').read() for x in k}
        exec(compile(parts[0]+''.join(k),p,'exec'),{})
        for f,b in old.items():open(f'f{f}/blur.txt','w').write(b)

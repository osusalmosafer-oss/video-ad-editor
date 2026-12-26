# regen.py NN… : يعيد توليد أفلام محددة فقط بدون لمس الباقي
import sys,glob
sys.path.insert(0,'kit');import gen
want=sys.argv[1:];O=gen.film
def film(f,*a,**k):
    if f not in want:return
    b=open(f'f{f}/blur.txt').read();O(f,*a,**k);open(f'f{f}/blur.txt','w').write(b)
gen.film=film
for p in sorted(glob.glob('kit/batch*.py')):
    s=open(p).read()
    if any(f"film('{w}'" in s for w in want):exec(compile(s,p,'exec'),{})

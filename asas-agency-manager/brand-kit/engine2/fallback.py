# fallback.py NN : لو مقطع المصدر ما ينفتح، يأخذ نفس اللقطة من فيلم جاهز
import sys,os
M={('74','c4'):'f41/cl/c4.mp4',('74','c1'):'f33/cl/tub.mp4',('76','c0'):'f68/cl/c0.mp4',('76','c1'):'f68/cl/c2.mp4',('75','c0'):'f66/cl/c1.mp4',('78','c0'):'f56/cl/c2.mp4',('80','c3'):'f65/cl/c1.mp4',('81','c4'):'f41/cl/c3.mp4',('81','c2'):'f42/cl/c4.mp4',('82','c2'):'f44/cl/c1.mp4'}
f=sys.argv[1];o=[]
import subprocess
for l in open(f'f{f}/cuts.txt'):
    x=l.split()
    if len(x)<6:continue
    if os.path.islink(x[1]):
        k=M.get((f,x[5]))
        if k:
            D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',k],capture_output=True,text=True).stdout);need=float(x[3])/float(x[4]);d=min(D-.05,need*1.25);x=[x[0],k,'0',f'{d:.2f}',f'{d/need:.3f}',x[5]];print('بديل',f,x[5],k)
        elif os.path.exists(f'f{f}/cl/{x[5]}.mp4'):print('يبقى المقصوص السابق',f,x[5]);continue
        else:print('⚠ بلا بديل',f,x)
    o.append(' '.join(x))
open(f'f{f}/cuts.txt','w').write('\n'.join(o)+'\n')

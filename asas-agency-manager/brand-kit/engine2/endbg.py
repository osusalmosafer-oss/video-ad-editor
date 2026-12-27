# endbg.py film : قاعدة المالك (27 ديسمبر 2026): بطاقة الحجز لا تكون على لقطة من داخل المسجد. يستبدل خلفية الختام بمنظر من الخارج
import json,sys,subprocess
IN=('hk120','40124009','35170561','35189233','34683762','41070641','41070642','35073303','35155729','35155756','3309006','27411329','20710425','35189224','35189219','nc/raw/50','35374090','35146911')
MAD=('35374090','35146911','35940331')
f=sys.argv[1];i=json.load(open(f'f{f}/cover.json'))[0];s=next((l.split()[1] for l in open(f'f{f}/cuts.txt') if l.split()[5]==f'c{i}'),'')
if any(k in s for k in IN+MAD):
    b=('md/35266331.mp4',2) if any(k in s for k in MAD) else ('lib/px36503838.mp4',1)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(b[1]),'-i',b[0],'-frames:v','1','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920',f'f{f}/cl/end.png'],check=True);print('endbg',f,s,'->',b[0])

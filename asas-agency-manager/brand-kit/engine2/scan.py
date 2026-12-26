import sys,glob,subprocess,numpy as np,json,os
from faster_whisper import WhisperModel
try:m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2)
except Exception as e:print('fallback',e);m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2)
R=json.load(open('voice/all.json')) if os.path.exists('voice/all.json') else {}
P="تغطية الفنادق في مكة، فندق كونراد جبل عمر، هيلتون المؤتمرات، دبل تري، حياة ريجنسي، أجنحة هيلتون، سوق الخليل، ساحات المسجد الحرام، باب رقم 74، الدور الأول، البدروم، غرفة ثنائية وثلاثية ورباعية، جناح، دورة المياه، صالة، أسرّة منفصلة"
for d in sys.argv[1:]:
    for f in sorted(glob.glob(f'{d}/raw/*.mp4')):
        if f in R:continue
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        s,_=m.transcribe(x,language='ar',vad_filter=True,beam_size=2,word_timestamps=True,initial_prompt=P,condition_on_previous_text=False)
        R[f]=[dict(a=round(q.start,2),b=round(q.end,2),t=q.text.strip(),w=[[w.word.strip(),round(float(w.start),2),round(float(w.end),2)] for w in q.words]) for q in s];json.dump(R,open('voice/all.json','w'),ensure_ascii=False)
        if R[f]:print(f,' | '.join(f"{q['a']}-{q['b']} {q['t']}" for q in R[f]),flush=True)

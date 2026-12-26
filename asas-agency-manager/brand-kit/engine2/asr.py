import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2)
for a in sys.argv[1:]:
    p=a.split(':');c=['ffmpeg','-v','error']+(['-ss',p[1],'-t',str(float(p[2])-float(p[1]))] if len(p)>1 else [])+['-i',p[0],'-vn','-ac','1','-ar','16000','-f','f32le','-']
    x=np.concatenate([np.zeros(4800,np.float32),np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32),np.zeros(4800,np.float32)]);s,_=m.transcribe(x,language='ar',word_timestamps=True);print(a,' '.join(f'{w.word.strip()}@{w.start-.3+(float(p[1]) if len(p)>1 else 0):.2f}-{w.end-.3+(float(p[1]) if len(p)>1 else 0):.2f}' for q in s for w in q.words),flush=True)

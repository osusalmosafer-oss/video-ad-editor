# usage: voice-mix.py video.mp4 voice.mp3 cues.json out.mp4   cues: [[start,dur,at,tempo],...]
import subprocess,sys,json
V,A,C,O=sys.argv[1:5];T=json.load(open(C));D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V]))
n=len(T);f=[f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit={n}"+''.join(f'[s{i}]' for i in range(n))]
for i,(s,d,at,r) in enumerate(T):
    f.append(f"[s{i}]atrim={s}:{s+d},asetpts=PTS-STARTPTS,atempo={r},afade=t=in:d=0.015,afade=t=out:st={d/r-.03}:d=0.03,adelay={int(at*1000)}:all=1[a{i}]")
f.append(''.join(f'[a{i}]' for i in range(n))+f"amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur={D},highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,asplit[v][k]")
f.append(f"[0:a]aresample=48000,volume=1.0[x];[x][k]sidechaincompress=threshold=0.06:ratio=1.8:attack=20:release=140[d];[v][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.72:level=0,atrim=0:{D}[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-i',A,'-filter_complex',';'.join(f),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',O],check=True)

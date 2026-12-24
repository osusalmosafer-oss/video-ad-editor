import subprocess
T=[(0,3.36,0.05,1.1),(3.36,4.32,3.2,1.13),(7.68,.96,7.1,1),(8.64,1.04,8.75,1),(9.68,4.8,10.3,1),(14.48,2.64,16.15,1),(17.12,1.6,19.1,1),(18.72,3.76,20.8,1.12),(22.48,3.28,24.5,1),(25.76,1.92,29.3,1),(27.68,2.68,33.35,1)]
f=[];n=len(T);f.append(f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit={n}"+''.join(f'[s{i}]' for i in range(n)))
for i,(s,d,at,r) in enumerate(T):
    f.append(f"[s{i}]atrim={s}:{s+d},asetpts=PTS-STARTPTS,atempo={r},afade=t=in:d=0.015,afade=t=out:st={d/r-.03}:d=0.03,adelay={int(at*1000)}:all=1[a{i}]")
f.append(''.join(f'[a{i}]' for i in range(n))+f"amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur=37,highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,asplit[v][k]")
f.append("[0:a]aresample=48000,volume=0.5[x];[x][k]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=250[d];[v][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.72:level=0,atrim=0:37[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i','rooms-capacity.mp4','-i','vo3/v.mp3','-filter_complex',';'.join(f),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','video-3-voice.mp4'],check=True)

# nsh.sh NN اسم : يستبدل صوت الفيلم بالنشيد (nsh/map.json: الملف، البداية، وطول اختياري يقص بطاقة الختام ويخفت الصورة والصوت)، ويخرج نسخة بلا صوت
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; n=$1
read f a D cut <<< $(python3 - $n <<'P'
import json,sys,subprocess
n=sys.argv[1];m=json.load(open('nsh/map.json'))[n];d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'f{n}/{n}.mp4'],capture_output=True,text=True).stdout)
print(m[0],m[1]-.1,m[2] if len(m)>2 else d,1 if len(m)>2 else 0)
P
)
V="-c:v copy"; [ $cut = 1 ] && V="-vf fade=t=out:st=$(python3 -c "print($D-1.3)"):d=1.3 -c:v libx264 -crf 17 -preset medium -maxrate 16M -buffersize 24M -pix_fmt yuv420p"
FO=$(python3 -c "print(3.5 if $cut else 1.6)")
ffmpeg -nostdin -v error -y -i f$n/$n.mp4 -ss $a -t $D -i nsh/$f.wav -map 0:v -map 1:a -t $D $V -af "loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.35,afade=t=out:st=$(python3 -c "print($D-$FO)"):d=$FO" -ar 48000 -c:a aac -b:a 256k -movflags +faststart d4/$n-$2-بالنشيد.mp4
ffmpeg -nostdin -v error -y -i d4/$n-$2-بالنشيد.mp4 -an -c:v copy -movflags +faststart d4/$n-$2-بدون-صوت.mp4; ls -la d4/$n-*

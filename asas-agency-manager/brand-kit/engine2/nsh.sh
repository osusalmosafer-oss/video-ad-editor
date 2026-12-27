# nsh.sh NN : يستبدل صوت الفيلم النهائي بمقطع النشيد (من nsh/map.json) مع تلاشٍ، ويخرج نسخة بلا صوت
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; n=$1
read f a <<< $(python3 -c "import json;f,a=json.load(open('nsh/map.json'))['$n'];print(f,a)"); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 f$n/$n.mp4)
ffmpeg -nostdin -v error -y -i f$n/$n.mp4 -ss $(python3 -c "print($a-.1)") -t $D -i nsh/$f.wav -map 0:v -map 1:a -c:v copy -af "afade=t=in:d=0.35,afade=t=out:st=$(python3 -c "print($D-1.6)"):d=1.6,loudnorm=I=-14:TP=-1.5" -ar 48000 -c:a aac -b:a 256k d4/$n-$2-بالنشيد.mp4
ffmpeg -nostdin -v error -y -i f$n/$n.mp4 -an -c:v copy d4/$n-$2-بدون-صوت.mp4; ls -la d4/$n-*

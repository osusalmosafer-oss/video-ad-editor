# cut.sh film raw ss dur speed name  : جودة عالية. توليد الإطارات فقط عند الإبطاء الشديد
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
case $2 in f*/cl/s[0-9]*.mp4|rm/g4.mp4|rm/rs2.mp4|rm/in2.mp4|rm/hy.mp4|rm/hy3.mp4|rm/hs.mp4|rm/dt.mp4|rm/ph.mp4|rm/js.mp4|rm/tm.mp4|rm/ms.mp4|lib/f90.mp4|lib/f91.mp4|nc/hr.mp4|nc/sg.mp4|nc/tk.mp4|nc/tk2.mp4|wr/[a-z]*.mp4|im/*.mp4|w2/*.mp4) cp $2 f$1/cl/$6.mp4 && echo ok $1 $6; exit;; esac
read r w c <<< $(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate,width,codec_name -of default=nk=1:nw=1 $2 | head -3 | tr '\n' ' ' | awk '{print $3,$2,$1}')
F=$(python3 -c "a,b=map(float,'$r'.split('/'));f=a/b*$5;print('M' if f<21 else 'N')")
S='unsharp=5:5:0.55,unsharp=3:3:0.35'; [ "$w" -ge 1900 ] && S='unsharp=3:3:0.2'; D=''; [ $c = h264 ] && [ "$w" -le 1280 ] && [[ $2 == */raw/* ]] && D='deblock=filter=weak:block=8,hqdn3d=1:1:3:3,'
C=$(awk -v n=$6 '$1==n{print $2}' f$1/crop.txt 2>/dev/null); [ -n "$C" ] && D="$C,$D"
if [ $F = N ]; then V="setpts=(PTS-STARTPTS)/$5,${D}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos+accurate_rnd,crop=1080:1920,$S,fps=60,setsar=1"; else V="setpts=(PTS-STARTPTS)/$5,${D}scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me=hexbs,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7,setsar=1"; fi
ffmpeg -v error -y -ss $3 -t $4 -i $2 -an -threads 1 -vf "$V" -c:v libx264 -crf 11 -preset veryfast -pix_fmt yuv420p f$1/cl/$6.mp4 </dev/null && echo ok $1 $6 $F

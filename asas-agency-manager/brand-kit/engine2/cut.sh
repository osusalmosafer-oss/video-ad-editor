# cut.sh film raw ss dur speed name  : لو السرعة عالية بلا توليد إطارات
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
case $2 in f*/cl/s[0-9]*.mp4) cp $2 f$1/cl/$6.mp4 && echo ok $1 $6; exit;; esac
r=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 $2 | tr -d ',' | head -1)
I=$(python3 -c "a,b=map(float,'$r'.split('/'));print('fps=60' if a/b*$5>=54 else 'fps=30,minterpolate=fps=60:mi_mode=mci:mc_mode=obmc:me=hexbs' if a/b*$5>=33 else 'minterpolate=fps=60:mi_mode=mci:mc_mode=obmc:me=hexbs')")
if [ "$I" = "fps=60" ]; then V="setpts=(PTS-STARTPTS)/$5,fps=60,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.4,setsar=1"; else V="setpts=(PTS-STARTPTS)/$5,scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,$I,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1"; fi
ffmpeg -v error -y -ss $3 -t $4 -i $2 -an -threads 1 -vf "$V" -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p f$1/cl/$6.mp4 </dev/null && echo ok $1 $6

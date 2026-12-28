# fin2.sh NN name "سطر1" "سطر2" z1 z2 top "English" : إخراج كامل + غلاف بالإنجليزي + ضغط مناسب + فحص
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; f=$1; n=$2; rm -f f$f/ready f$f/bad; bash kit/make.sh $f >/dev/null 2>&1; ls f$f/ready f$f/bad 2>/dev/null
node kit/cover.js f$f "$3" "$4" $5 $6 $7 "$8"; bash cov.sh f$f/raw.mp4 f$f/cover.png f$f/$f.mp4; bash chkf.sh $f $n; F=d4/$f-$n.mp4
ffmpeg -nostdin -v error -y -i $F -c:v libx264 -b:v 11M -maxrate 16M -bufsize 24M -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart f$f/n.mp4 && mv f$f/n.mp4 $F
find f$f/seg f$f/ov f$f/cl \( -name '*.mp4' -o -name 'p_*' \) -delete; find f$f -maxdepth 1 \( -name 'p[0-3].mp4' -o -name v.mp4 -o -name mix.f32 \) -delete
ls -la $F; ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $F
ffmpeg -nostdin -v error -y -i $F -vf "fps=1/3,scale=150:-1,tile=16x2" -frames:v 1 fb/h/a1.png; echo DONE

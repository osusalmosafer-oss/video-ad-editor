# recov.sh NN name src t l1 l2 z1 z2 top en : غلاف من لحظة أوضح بلا إعادة إخراج
f=$1;F=d4/$f-$2.mp4
ffmpeg -nostdin -v error -y -ss $4 -i $3 -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -frames:v 1 f$f/cv.png
node kit/cover.js f$f "$5" "$6" $7 $8 $9 "${10}"; bash cov.sh f$f/raw.mp4 f$f/cover.png f$f/$f.mp4; bash chkf.sh $f $2
ffmpeg -nostdin -v error -y -i $F -c:v libx264 -b:v 11M -maxrate 16M -bufsize 24M -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart f$f/n.mp4 && mv f$f/n.mp4 $F; echo DONE $f

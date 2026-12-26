# cov.sh film cover out : يركّب الغلاف أول 6 إطارات ويأخّر الصوت 0.1 ثانية
set -e; T=$(mktemp -d); V="-c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -loop 1 -framerate 60 -t 0.1 -i "$2" -vf "scale=out_color_matrix=bt709:out_range=tv" $V $T/c.mp4
ffmpeg -v error -y -i "$1" -map 0:v -c copy $T/v.mp4; printf "file 'c.mp4'\nfile 'v.mp4'\n" > $T/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $T/l.txt -c copy $T/j.mp4
ffmpeg -v error -y -i $T/j.mp4 -itsoffset 0.1 -i "$1" -map 0:v -map 1:a -c copy -movflags +faststart "$3"
ffprobe -v error -count_frames -show_entries stream=codec_name,nb_read_frames,duration -of csv=p=0 "$3"
rm -f $T/c.mp4 $T/j.mp4 $T/l.txt $T/v.mp4; rmdir $T

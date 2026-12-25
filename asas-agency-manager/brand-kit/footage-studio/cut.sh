# src ss dur xfrac name [filter]
W=$(ffprobe -v error -select_streams v -show_entries stream=width,height:stream_side_data=rotation -of csv=p=0 $1 | head -1)
ffmpeg -v error -y -ss $2 -t $3 -i $1 -an -vf "crop='min(iw,ih*9/16)':ih:'(iw-ow)*$4':0,scale=1080:1920:flags=lanczos,fps=60,unsharp=5:5:0.5$6" -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p out/$5.mp4

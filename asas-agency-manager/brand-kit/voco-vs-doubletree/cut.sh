# cut.sh src ss dur speed xfrac out : نصف شاشة 760×1920
timeout 95 ffmpeg -v error -y -ss $2 -t $3 -i $1 -an -vf "crop=iw*.704:ih:iw*$5:0,scale=570:1440:flags=lanczos,hqdn3d=1.5:1.2:3:3,setpts=(PTS-STARTPTS)/$4,minterpolate=fps=60:mi_mode=mci:mc_mode=obmc:me=hexbs,scale=760:1920:flags=lanczos,unsharp=5:5:0.7" -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p cl/$6.mp4

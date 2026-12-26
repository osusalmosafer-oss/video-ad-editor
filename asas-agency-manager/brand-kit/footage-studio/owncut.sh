# owncut.sh start dur name [crop]  : from the owner's video, muted
C=${4:-null}
timeout 110 ffmpeg -v error -y -ss $1 -t $2 -i "$F" -an -vf "$C,hqdn3d=1:1:2:2,minterpolate=fps=60:mi_mode=mci:mc_mode=obmc:me=hexbs,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1" -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p out/$3.mp4 && echo ok $3

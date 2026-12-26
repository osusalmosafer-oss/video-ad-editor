# mk.sh out src ss crop grade : نافذة 1080×900 فوق وكحلي تحت
P(){ ffmpeg -nostdin -v error -y -ss $3 -t 3.2 -i $2 -an -filter_complex "[0:v]$4,scale=1080:900:flags=lanczos,fps=60,unsharp=3:3:0.35,$5,setsar=1,format=gbrp[a];color=0x141A3C:s=1080x1920:r=60:d=3.2,format=gbrp[b];color=black:s=1080x900:r=60:d=3.2,format=gray,geq=lum='if(lt(Y,740),255,255*(900-Y)/160)'[m];[a][m]alphamerge[c];[b][c]overlay=0:0:format=gbrp,format=yuv420p" -t 3.2 -c:v libx264 -crf 12 -preset veryfast im/$1.mp4 && echo ok $1; }
L="crop=1296:1080"; T="crop=1080:900:0"; O="crop=720:600:0"
P h1 real/px/17469503.mp4 6 "$T:620" "eq=gamma=1.1" & P h2 n7/raw/07.mp4 0.5 "$O:250" "null" & P h3 n7/raw/19.mp4 0.5 "$O:120" "null" & P h4 real/px/35019531.mp4 2 "$T:120" "null" & wait
P h5 nc/raw/50.mp4 6 "$T:500" "null" & P n1 rg/198163.mp4 9.5 "$L:330:0" "colorbalance=bs=.12:bm=.06,eq=brightness=-.05" & P n2 rg/112360.mp4 0.2 "$L:300:0" "null" & P n3 rg/198164.mp4 5 "$L:400:0" "null" & wait
P n4 rg/198164.mp4 41 "$L:200:0" "colorbalance=rm=.08:bm=-.05" & P n5 rg/198163.mp4 14.5 "$L:500:0" "colorbalance=bs=.18:bm=.1,eq=brightness=-.14:contrast=1.05" & P t0 nc/raw/50.mp4 11 "$T:500" "null" & wait
touch im/done

# split.sh out topclip ta td botclip ba bd dur [toff] [boff] : نصين بخط أبيض، 60 إطار
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; mkdir -p spl
h(){ ffmpeg -v error -y -ss $2 -t $3 -i $1 -an -threads 2 -vf "setpts=(PTS-STARTPTS)*$4/$3,scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:638:0:$5,minterpolate=fps=60:mi_mode=mci:mc_mode=obmc:me=hexbs,scale=1080:956:flags=lanczos,unsharp=5:5:0.6,setsar=1" -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p spl/$6.mp4 </dev/null; }
h $2 $3 $4 $8 ${9:-330} $1a & h $5 $6 $7 $8 ${10:-330} $1b & wait
ffmpeg -v error -y -i spl/$1a.mp4 -i spl/$1b.mp4 -filter_complex "[0]pad=1080:964:0:0:white[a];[a][1]vstack,scale=1080:1920" -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p spl/$1.mp4; rm -f spl/$1[ab].mp4; echo split $1

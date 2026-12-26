# cut.sh film raw ss dur speed name [xcrop]
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
ffmpeg -v error -y -ss $3 -t $4 -i $2 -an -threads 1 -vf "setpts=(PTS-STARTPTS)/$5,scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,minterpolate=fps=60:mi_mode=mci:mc_mode=obmc:me=hexbs,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1" -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p f$1/cl/$6.mp4 </dev/null && echo ok $1 $6

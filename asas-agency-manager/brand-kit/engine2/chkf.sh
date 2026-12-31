# chkf.sh NN name : ينسخ الفيلم الجاهز إلى d4 ويفحص المدة والصوت والإطارات السوداء
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; mkdir -p d4; cp f$1/$1.mp4 d4/$1-$2.mp4
ffmpeg -nostdin -hide_banner -nostats -i d4/$1-$2.mp4 -vf "scale=180:-1,blackdetect=d=0.05" -af ebur128=peak=true -f null - 2>&1 | grep -aE "I:|Peak:|black_start|Duration" | tail -5

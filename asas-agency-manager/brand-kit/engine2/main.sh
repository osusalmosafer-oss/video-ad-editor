# main.sh : طابور واحد؛ يقرأ kit/list.txt سطراً سطراً (رقم فيلم) ويُخرجه
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
while true; do f=$(head -1 kit/list.txt); [ -z "$f" ] && { sleep 3; continue; }; sed -i 1d kit/list.txt; [ $f = 79 ] && xargs -P 2 -L 1 bash kit/split.sh < kit/sp79.txt > kit/splG.log 2>&1
bash kit/make.sh $f > f$f/make.log 2>&1; rm -f f$f/p?.mp4 f$f/mix.f32 f$f/seg/*; done
